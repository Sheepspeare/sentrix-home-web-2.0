"""Extend frozen code/model tests, preserving first-stage answers and scores."""

import argparse
import copy
import json
import os
import shutil
import socket
import sqlite3
import subprocess
import time
from pathlib import Path

import retest

FIRST = retest.B / "model-code-retest-20261129"
LOCAL_FIRST = retest.B / "local-q3-cloudflash-retest-20261129"
ROOT = Path("/var/tmp/sentrix-model-code-retest-expanded-20261129")
LOCAL = ROOT / "local-q3"
EXCLUDED = {
    "atm-230bf920-cc9f-46c9-a77a-f0ce976e5bb7",
    "atm-8f1df1d0-aae9-447d-a18d-b12ad401d7d5",
}
IMPROVED_RELEASE = retest.B / "flash-condition-fusion-20261126/release-bc736153"


def read(path):
    return json.loads(Path(path).read_text())


def snapshot(source, ids):
    from photobench.domain.datasets.qa_taxonomy import qa_fingerprint

    rows = {r["qa_id"]: r for r in source["rows"]}
    assert len(ids) == len(set(ids)) and set(ids) <= set(rows)
    result = copy.deepcopy(source)
    result["rows"] = [rows[q] for q in ids]
    result["count"] = len(ids)
    result["definition_sha256"] = qa_fingerprint(result["rows"])
    return result


def codes():
    result = dict(retest.CODES)
    result["this-week-improved"] = (8303, 8313, IMPROVED_RELEASE)
    return result


def local_candidates():
    from photobench.infrastructure.results.store import FileRunStore

    source = retest.B / "representative83-missing-qa-20261127-v7/large"
    started = read(source / "started.json")
    state = FileRunStore(source / "results").load_state(started["run_id"])
    settings = state["runtime_snapshot"]["product_settings"]
    assert settings["vlm_context_tokens"] == settings["vlm_reasoning_context_tokens"] == 131072
    assert settings["reasoning_max_model_calls"] == 100 and settings["reasoning_max_tool_calls"] == 600
    assert state["scope_id"] == retest.SCOPE
    items = {item["qa_id"]: item for item in state["items"]}
    excluded = {}
    for qa, item in items.items():
        reasons = []
        for call in item.get("model_call_metrics") or []:
            d = call.get("diagnostics") or {}
            assert d.get("context_window_tokens") in (None, 131072)
            if call.get("error_type") == "ModelServiceError" or (d.get("http_status") or 0) >= 400:
                reasons.append(
                    {
                        "call_id": call.get("call_id"),
                        "type": call.get("error_type"),
                        "http_status": d.get("http_status"),
                    }
                )
        if reasons:
            excluded[qa] = reasons
    order = read(retest.B / "representative83-priority-20261127/intent.json")["representative_ids"]
    ids = [q for q in order if q in items and q not in excluded and q not in EXCLUDED]
    return source, state, items, excluded, ids


def inspect():
    op = retest.support()
    original = read(FIRST / "intent.json")
    groups = {}
    for name, (reference, port, release) in codes().items():
        _, words, _ = op.process_environment(reference)
        assert str(release / "apps/api/src") in words, (name, "Actual app source differs")
        if name != "this-week-improved":
            group = original["code_groups"][name]
            assert group["release"] == str(release)
            assert all(retest.sha(Path(group["source"]) / k) == v for k, v in group["source_sha256"].items())
            assert retest.active(FIRST / name / "data") == 0
        else:
            with socket.socket() as s:
                assert s.connect_ex(("127.0.0.1", port)) != 0, "Improved isolated port occupied"
        groups[name] = {
            "reference": reference,
            "isolated_port": port,
            "release": str(release),
            "revision": read(release / "build-info.json")["revision"],
        }
    source, state, _, excluded, ids = local_candidates()
    assert (
        state["runtime_snapshot"]["product_build_revision"]
        == original["code_groups"]["last-week"]["revision"]
    )
    return {
        "groups": groups,
        "disk_free_gib": {p: round(shutil.disk_usage(p).free / 1024**3, 2) for p in ("/home", "/var/tmp")},
        "local_pairable": len(ids),
        "local_source": str(source),
        "local_excluded_service_count": len(excluded),
        "existing_expanded_intent": (ROOT / "intent.json").exists(),
    }


def prepare():
    from photobench.domain.datasets.qa_taxonomy import qa_fingerprint

    assert not (ROOT / "intent.json").exists(), "Inspect existing intent; never replay preparation"
    inventory = inspect()
    assert shutil.disk_usage(ROOT).free > 15 * 1024**3
    old = read(FIRST / "intent.json")
    original = read(retest.B / "representative83-priority-20261127/intent.json")
    full = read(original["groups"][0]["previous_states"][0]["path"])["qa_snapshot"]
    ids = [q for q in original["representative_ids"] if q not in EXCLUDED]
    assert len(ids) == 81
    full = snapshot(full, ids)
    plan = {
        "at": time.time(),
        "stage": "expanded-representative81",
        "full_count": 81,
        "scope_id": retest.SCOPE,
        "context_tokens": 131072,
        "budget": {"model": 100, "tool": 600},
        "qa_concurrency": 2,
        "judge_concurrency": 2,
        "code_groups": {},
        "preserved": {},
        "automatic_full1013": False,
        "flash_new_qa": 0,
        "excluded_over128k": sorted(EXCLUDED),
        "inventory": inventory,
        "definitions_sha256": full["definition_sha256"],
    }
    (ROOT / "snapshots").mkdir()
    (ROOT / "transport").symlink_to(FIRST / "transport", target_is_directory=True)
    retest.save(ROOT / "full-snapshot.json", full)
    for name, (reference, port, release) in codes().items():
        source = release / "apps/api/src"
        group = {
            "reference_port": reference,
            "port": port,
            "release": str(release),
            "source": str(source),
            "revision": read(release / "build-info.json")["revision"],
            "source_sha256": {
                str(p.relative_to(source)): retest.sha(p) for p in sorted(source.rglob("*.py"))
            },
        }
        plan["code_groups"][name] = group
        for model in ("doubao", "plus"):
            reused = []
            if name != "this-week-improved":
                key = "doubao-recovery1" if (name, model) == ("last-week", "doubao") else model
                folder = FIRST / name / key
                receipt = read(folder / "acceptance.json")
                assert receipt["status"] == "completed" and receipt["scored"] == 16
                prior = read(folder / "judge/scoring-state.json")
                reused = [row["qa_id"] for row in prior["qa_snapshot"]["rows"]]
                assert set(reused) <= set(ids)
                assert qa_fingerprint(prior["qa_snapshot"]["rows"]) == qa_fingerprint(
                    snapshot(full, reused)["rows"]
                )
                plan["preserved"][name + "/" + model] = {
                    "path": str(folder),
                    "count": 16,
                    "ids": reused,
                    "state_sha256": retest.sha(folder / "judge/scoring-state.json"),
                    "receipt_sha256": retest.sha(folder / "acceptance.json"),
                }
            missing = [q for q in ids if q not in reused]
            retest.save(ROOT / "snapshots" / (name + "-" + model + ".json"), snapshot(full, missing))
    retest.save(ROOT / "intent.json", plan)
    for name in codes():
        folder = ROOT / name
        folder.mkdir()
        if name != "this-week-improved":
            (folder / "data").symlink_to(FIRST / name / "data", target_is_directory=True)
            (folder / "album-receipt.json").symlink_to(FIRST / name / "album-receipt.json")
            continue
        clone_op = retest.load("expand_clone", FIRST / "prepare_album.py")
        clone_op.SCOPE = retest.SCOPE
        data = folder / "data"
        data.mkdir()
        for sub in ("media", "previews", "video-jobs", "geo"):
            if (retest.FROZEN / sub).exists():
                (data / sub).symlink_to(retest.FROZEN / sub, target_is_directory=True)
        with sqlite3.connect((retest.FROZEN / "sentrix.db").as_uri() + "?mode=ro", uri=True) as db:
            expected = clone_op.fingerprints(db)
            with sqlite3.connect(data / "sentrix.db") as out:
                db.backup(out)
                assert clone_op.fingerprints(out) == expected
                out.execute(
                    "update assets set path=? || substr(path,?)", (str(data), len(retest.ORIGINAL_DATA) + 1)
                )
                out.commit()
                assert all(Path(r[0]).is_file() for r in out.execute("select path from assets"))
                assert out.execute("pragma quick_check").fetchone()[0] == "ok"
        clone_op.build_cache(data)
        retest.save(
            folder / "album-receipt.json",
            {
                "memory_before_path_mapping": expected,
                "source_db_sha256": old["album_db_sha256"],
                "new_embeddings": 0,
                "new_imports": 0,
                "shared_media": str(retest.FROZEN),
                "data": str(data),
            },
        )
    source, state, items, excluded, local_ids = local_candidates()
    already = read(LOCAL_FIRST / "selection.json")["ids"]
    assert set(already) <= set(local_ids)
    missing = [q for q in local_ids if q not in already]
    LOCAL.mkdir()
    (LOCAL / "transport").symlink_to(FIRST / "transport", target_is_directory=True)
    (LOCAL / "last-week").mkdir()
    for target in ("data", "album-receipt.json"):
        (LOCAL / "last-week" / target).symlink_to(
            LOCAL_FIRST / "last-week" / target, target_is_directory=target == "data"
        )
    local_plan = copy.deepcopy(plan)
    local_plan["code_groups"] = {"last-week": copy.deepcopy(plan["code_groups"]["last-week"])}
    local_plan["code_groups"]["last-week"]["port"] = 8312
    local_plan["qa_concurrency"] = 1
    local_plan["full_count"] = len(local_ids)
    local_plan["missing_count"] = len(missing)
    local_plan["waiting_for"] = str(LOCAL_FIRST / "terminal.json")
    local_plan["source"] = str(source)
    local_plan["excluded_service_calls"] = excluded
    local_plan["preserved_ids"] = already
    local_plan["selected_ids"] = local_ids
    local_full = snapshot(state["qa_snapshot"], local_ids)
    delta = snapshot(state["qa_snapshot"], missing)
    retest.save(LOCAL / "intent.json", local_plan)
    retest.save(LOCAL / "full-snapshot.json", local_full)
    retest.save(LOCAL / "snapshot.json", delta)
    retest.save(
        LOCAL / "cloud-flash-selected.json",
        {"run_id": state["run_id"], "qa_snapshot": delta, "items": [items[q] for q in missing]},
    )
    retest.save(
        ROOT / "prepared.json",
        {
            "status": "completed",
            "at": time.time(),
            "cloud_groups": 6,
            "cloud_new_qa": 422,
            "cloud_reused": 64,
            "local_total": len(local_ids),
            "local_missing": len(missing),
            "new_embeddings": 0,
        },
    )
    print(json.dumps(read(ROOT / "prepared.json")))


def setup(kind, name=None, model=None):
    retest.ROOT = ROOT if kind == "cloud" else LOCAL
    retest.CODES = codes()
    retest.SNAPSHOT_FILE = "snapshots/" + name + "-" + model + ".json" if kind == "cloud" else "snapshot.json"
    if kind == "local":
        retest.QA_CONCURRENCY = 1
        retest.CHAT_TIMEOUT = retest.HTTP_TIMEOUT = 1800
        retest.MODELS["strata"] = ("qwen3.8-flash-next-iq3_xxs", "http://192.168.1.119:8081/v1", "strata")
        retest.UNIT_PREFIX = "sentrix-local-q3-retest-20261129-"
    else:
        retest.UNIT_PREFIX = "sentrix-retest-20261129-"


def child(kind, action, name, model):
    root = ROOT if kind == "cloud" else LOCAL
    key = name + "-" + model + "-" + action
    record = root / (key + "-launch.json")
    assert not record.exists(), "Inspect recorded launch, do not replay"
    env = os.environ.copy()
    env["PYTHONPATH"] = str(retest.EVAL)
    env.pop("PHOTOBENCH_SPLIT_RESULTS", None)
    with (root / (key + ".log")).open("x") as log:
        proc = subprocess.Popen(
            [retest.PYTHON, __file__, action, kind, name, model],
            env=env,
            stdout=log,
            stderr=log,
            start_new_session=True,
        )
    retest.save(record, {"pid": proc.pid, "at": time.time()})
    return proc


def compact(root, name, model):
    folder = root / name / model
    result = {}
    for key in ("started", "qa-terminal", "terminal", "failure"):
        path = folder / (key + ".json")
        if path.exists():
            value = read(path)
            result[key] = {
                k: v
                for k, v in value.items()
                if k in {"status", "count", "qa_count", "answered", "at", "error", "type", "run_id"}
            }
            if key == "terminal":
                summaries = list(value.get("scoring", {}).get("summaries", {}).values())
                if summaries:
                    result[key]["scored"] = summaries[0]["scored"]
                    result[key]["qs_mean"] = summaries[0]["normalized_mean"]
    return result


def status(kind):
    root = ROOT if kind == "cloud" else LOCAL
    result = {"at": time.time(), "status": "running", "groups": {}}
    for key in ("prepared", "controller-launch", "waiting", "terminal", "failure"):
        path = root / (key + ".json")
        if path.exists():
            result[key] = read(path)
    if kind == "cloud":
        for name in codes():
            for model in ("doubao", "plus"):
                result["groups"][name + "/" + model] = compact(root, name, model)
    else:
        for model in ("strata", "cloud-flash-reused"):
            result["groups"]["last-week/" + model] = compact(root, "last-week", model)
    if "terminal" in result:
        result["status"] = "completed"
    elif "failure" in result:
        result["status"] = "needs_review"
    return result


def controller(kind):
    root = ROOT if kind == "cloud" else LOCAL
    assert (ROOT / "prepared.json").exists()
    if kind == "local":
        retest.save(root / "waiting.json", {"at": time.time(), "for": str(LOCAL_FIRST / "terminal.json")})
        while not (LOCAL_FIRST / "terminal.json").exists():
            assert not (LOCAL_FIRST / "failure.json").exists(), "First local16 requires review"
            retest.save(root / "progress.json", status(kind))
            time.sleep(60)
        assert read(LOCAL_FIRST / "terminal.json")["status"] == "completed"
        assert retest.active(LOCAL_FIRST / "last-week/data") == 0
        children = [
            child(kind, "worker", "last-week", "strata"),
            child(kind, "score-cloud", "last-week", "cloud-flash-reused"),
        ]
        while any(p.poll() is None for p in children):
            for p in children:
                assert p.poll() in (None, 0), "Inspect local child failure"
            retest.save(root / "progress.json", status(kind))
            time.sleep(30)
    else:
        for model in ("doubao", "plus"):
            children = {name: child(kind, "worker", name, model) for name in codes()}
            while any(p.poll() is None for p in children.values()):
                for name, p in children.items():
                    assert p.poll() in (None, 0), (name, model, "Inspect child failure")
                retest.save(root / "progress.json", status(kind))
                time.sleep(30)
            assert all(
                read(root / name / model / "terminal.json")["status"] == "completed" for name in codes()
            )
    retest.save(
        root / "terminal.json",
        {"status": "completed", "at": time.time(), "kind": kind, "automatic_full1013": False},
    )


def launch(kind):
    root = ROOT if kind == "cloud" else LOCAL
    assert (ROOT / "prepared.json").exists()
    assert not (root / "controller-launch.json").exists(), "Attach to existing controller"
    env = os.environ.copy()
    env["PYTHONPATH"] = str(retest.EVAL)
    env.pop("PHOTOBENCH_SPLIT_RESULTS", None)
    with (root / "controller.log").open("x") as log:
        proc = subprocess.Popen(
            [retest.PYTHON, __file__, "controller", kind],
            env=env,
            stdout=log,
            stderr=log,
            start_new_session=True,
        )
    retest.save(root / "controller-launch.json", {"pid": proc.pid, "at": time.time()})
    print(json.dumps({"pid": proc.pid, "kind": kind}))


def main():
    p = argparse.ArgumentParser()
    p.add_argument(
        "action", choices=["inspect", "prepare", "launch", "controller", "worker", "score-cloud", "status"]
    )
    p.add_argument("kind", nargs="?", choices=["cloud", "local"], default="cloud")
    p.add_argument("name", nargs="?")
    p.add_argument("model", nargs="?")
    a = p.parse_args()
    root = ROOT if a.kind == "cloud" else LOCAL
    if a.action == "inspect":
        print(json.dumps(inspect()))
    elif a.action == "prepare":
        prepare()
    elif a.action == "launch":
        launch(a.kind)
    elif a.action == "status":
        print(json.dumps(status(a.kind)))
    else:
        try:
            if a.action == "controller":
                controller(a.kind)
            else:
                setup(a.kind, a.name, a.model)
                if a.action == "score-cloud":
                    state = read(LOCAL / "cloud-flash-selected.json")
                    retest.score("last-week", "cloud-flash-reused", state)
                else:
                    retest.run_group(a.name, a.model)
        except Exception as e:
            folder = root if a.action == "controller" else root / a.name / a.model
            folder.mkdir(exist_ok=True)
            retest.save(
                folder / "failure.json", {"at": time.time(), "type": type(e).__name__, "error": str(e)}
            )
            raise


if __name__ == "__main__":
    main()
