"""Isolated staged retest of the planner contract fix, preserving old experiments."""

import argparse
import gzip
import json
import os
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

import retest

B = retest.B
ROOT = B / "planner-contract-retest-20261129"
OLD = Path("/var/tmp/sentrix-model-code-retest-expanded-20261129")
FROZEN_RELEASE = B / "flash-condition-fusion-20261126/release-bc736153"
RELEASE = ROOT / "release"
SOURCE = RELEASE / "apps/api/src"
NAME = "planner-fixed"
FIX_REVISION = "712ce2b9d3414b33d2b6b79d48fe9f27a6e71dc0"
FILES = (
    "sentrix/domain/retrieval/query_conditions.py",
    "sentrix/domain/assistant/intent.py",
    "sentrix/application/assistant/goal_planner.py",
)


def setup(stage="first16"):
    retest.ROOT = ROOT
    retest.CODES = {NAME: (8303, 8314, RELEASE)}
    retest.SNAPSHOT_FILE = f"snapshot-{stage}.json"
    retest.MIN_FREE_GIB = 5
    retest.UNIT_PREFIX = "sentrix-planner-contract-20261129-"
    os.environ.update(RETEST_TEMPERATURE="0", RETEST_TOP_P="1")


def prepare():
    assert not (ROOT / "intent.json").exists(), "Inspect existing preparation; do not replay"
    assert shutil.disk_usage(ROOT).free > 5 * 1024**3
    with socket.socket() as s:
        assert s.connect_ex(("127.0.0.1", 8314)) != 0
    old = retest.load("planner_old_expand", OLD / "expand.py")
    manifest = json.loads((ROOT / "patch-manifest.json").read_text())
    assert manifest["revision"] == FIX_REVISION
    expected = json.loads((OLD / "intent.json").read_text())["code_groups"]["this-week-improved"]
    for path, sha in expected["source_sha256"].items():
        assert retest.sha(FROZEN_RELEASE / "apps/api/src" / path) == sha
    shutil.copytree(FROZEN_RELEASE, RELEASE)
    for path in FILES:
        source = ROOT / "patch" / path
        assert retest.sha(source) == manifest["files"][path]
        shutil.copy2(source, SOURCE / path)
    info = json.loads((RELEASE / "build-info.json").read_text())
    info.update(revision=FIX_REVISION, parent_revision=expected["revision"])
    retest.save(RELEASE / "build-info.json", info)
    for path in SOURCE.rglob("*.py"):
        name = str(path.relative_to(SOURCE))
        assert retest.sha(path) == manifest["files"].get(name, expected["source_sha256"][name])
    sys.path.insert(0, str(SOURCE))
    full_snapshot = json.loads((OLD / "full-snapshot.json").read_text())
    ids = [r["qa_id"] for r in full_snapshot["rows"]]
    assert len(ids) == len(set(ids)) == 81
    first = old.snapshot(full_snapshot, ids[:16])
    remaining = old.snapshot(full_snapshot, ids[16:])
    retest.save(ROOT / "snapshot-first16.json", first)
    retest.save(ROOT / "snapshot-remaining65.json", remaining)
    retest.save(ROOT / "snapshot-full81.json", full_snapshot)
    shutil.copy2(B / "model-code-retest-20261129/prepare_album.py", ROOT / "prepare_album.py")
    retest.prepare(frozen_snapshot=first)
    retest.save(
        ROOT / "retest-policy.json",
        {
            "at": time.time(),
            "parent_revision": expected["revision"],
            "revision": FIX_REVISION,
            "models": ["doubao", "plus"],
            "first16": first["definition_sha256"],
            "full81": full_snapshot["definition_sha256"],
            "qa_concurrency": 2,
            "judge_concurrency": 2,
            "temperature": 0,
            "top_p": 1,
            "thinking": False,
            "full1013": False,
            "old_results_untouched": True,
            "expand_gate": (
                "Both first16 complete; no planner_blocked or service error; "
                "at least one valid plan per question"
            ),
        },
    )
    print(json.dumps({"status": "prepared", "revision": FIX_REVISION, "first": 16, "total": 81}))


def offline():
    sys.path.insert(0, str(SOURCE))
    from sentrix.domain.assistant.intent import parse_declaration

    target = ROOT / "offline-replay.json"
    assert not target.exists()
    prior = json.loads((OLD / "this-week-improved/doubao/planner-contract-comparison.json").read_text())
    first = json.loads((OLD / "this-week-improved/doubao/started.json").read_text())
    rows = {}
    for line in (OLD / "this-week-improved/doubao/results" / first["run_id"] / "results.jsonl").open():
        r = json.loads(line)
        rows[r["qa_id"]] = r
    passed = invalid = 0
    for row in prior["details"]:
        source = rows[row["qa_id"]]
        for call in row["flash_calls"]:
            if not call.get("valid"):
                continue
            parsed, reason = parse_declaration(
                json.dumps(call["payload"]), scope_id=source["scope_id"], question=source["question"]
            )
            assert parsed is not None and not reason
            passed += 1
        for call in row["doubao_calls"]:
            if call["reason"] != "invalid_requirement":
                continue
            details = []
            parsed, reason = parse_declaration(
                json.dumps(call["payload"]),
                scope_id=source["scope_id"],
                question=source["question"],
                validation_details=details,
            )
            assert parsed is None and reason == "invalid_requirement" and details
            invalid += 1
    assert passed == 81 and invalid >= 167
    result = {
        "status": "completed",
        "new_model_requests": 0,
        "flash_valid_preserved": passed,
        "invalid_role_requests_still_rejected_with_details": invalid,
    }
    retest.save(target, result)
    print(json.dumps(result))


def probe():
    import httpx

    sys.path.insert(0, str(SOURCE))
    from sentrix.domain.assistant.intent import build_prompt, parse_declaration, planner_response_format

    capture = retest.load("fixed_capture_probe", ROOT / "transport/capture_transport.py")
    row = json.loads((ROOT / "snapshot-first16.json").read_text())["rows"][0]
    for model in ("doubao", "plus"):
        target = ROOT / f"probe-{model}.json"
        assert not target.exists(), "Inspect the saved probe before issuing another request"
        name, url, provider = retest.MODELS[model]
        body = capture.native_body(
            {
                "model": name,
                "messages": [
                    {"role": "system", "content": build_prompt(has_source_text=True)},
                    {"role": "user", "content": row["question"]},
                ],
                "response_format": planner_response_format(has_source_text=True),
                "max_tokens": 2048,
            },
            provider,
        )
        started = time.time()
        response = httpx.post(url + "/chat/completions", json=body, timeout=180)
        raw = {
            "request": body,
            "http_status": response.status_code,
            "response": response.json(),
            "started_at": started,
            "finished_at": time.time(),
        }
        with gzip.open(ROOT / f"probe-{model}.json.gz", "wt") as stream:
            json.dump(raw, stream, ensure_ascii=False)
        retest.save(target, {"http_status": response.status_code, "at": time.time(), "qa_id": row["qa_id"]})
        response.raise_for_status()
        details = []
        parsed, reason = parse_declaration(
            raw["response"]["choices"][0]["message"]["content"],
            scope_id=retest.SCOPE,
            question=row["question"],
            validation_details=details,
        )
        assert parsed is not None, (model, reason, details)
        retest.save(
            ROOT / f"probe-{model}-accepted.json",
            {"status": "completed", "http_status": 200, "requirements": len(parsed), "at": time.time()},
        )
    print(json.dumps({"status": "completed", "real_schema_probes": 2, "both_accepted": True}))


def gate(model):
    from photobench.infrastructure.results.store import FileRunStore

    folder = ROOT / NAME / (model + "-first16")
    started = json.loads((folder / "started.json").read_text())
    state = FileRunStore(folder / "results").load_state(started["run_id"])
    bad = []
    for row in state["items"]:
        calls = row.get("model_call_metrics") or []
        if row.get("termination_reason") == "planner_blocked" or not any(
            c.get("call_type") == "planner"
            and c.get("status") == "complete"
            and not c.get("output_format_error")
            for c in calls
        ):
            bad.append({"qa_id": row["qa_id"], "reason": "planner_not_accepted"})
        if any(c.get("error_type") == "ModelServiceError" for c in calls):
            bad.append({"qa_id": row["qa_id"], "reason": "service_error"})
    result = {
        "model": model,
        "count": len(state["items"]),
        "bad": bad,
        "passed": len(state["items"]) == 16 and not bad,
    }
    retest.save(folder / "gate.json", result)
    assert result["passed"], result


def launch_child(model, stage):
    record = ROOT / f"{model}-{stage}-launch.json"
    assert not record.exists(), "Attach to the existing worker"
    with (ROOT / f"{model}-{stage}.log").open("x") as log:
        p = subprocess.Popen(
            [retest.PYTHON, __file__, "worker", "--model", model, "--stage", stage],
            env=os.environ.copy(),
            stdout=log,
            stderr=log,
            start_new_session=True,
        )
    retest.save(record, {"pid": p.pid, "at": time.time()})
    return p


def controller():
    assert all((ROOT / f"probe-{m}-accepted.json").exists() for m in ("doubao", "plus"))
    for stage in ("first16", "remaining65"):
        for model in ("doubao", "plus"):
            assert shutil.disk_usage(ROOT).free > 2 * 1024**3, "Insufficient space to start a new stage"
            child = launch_child(model, stage)
            assert child.wait() == 0, (model, stage, "Inspect saved worker failure; do not replay")
            if stage == "first16":
                gate(model)
        retest.save(ROOT / f"{stage}-terminal.json", {"status": "completed", "at": time.time()})
    retest.save(ROOT / "terminal.json", {"status": "completed", "at": time.time(), "count_per_model": 81})


def status():
    result = {
        "status": "running",
        "at": time.time(),
        "groups": {},
        "disk_free_gib": round(shutil.disk_usage(ROOT).free / 1024**3, 2),
    }
    for stage in ("first16", "remaining65"):
        for model in ("doubao", "plus"):
            folder = ROOT / NAME / f"{model}-{stage}"
            group = {}
            for name in ("started", "qa-terminal", "terminal", "gate", "failure"):
                path = folder / (name + ".json")
                if path.exists():
                    value = json.loads(path.read_text())
                    group[name] = {
                        k: v
                        for k, v in value.items()
                        if k in {"run_id", "status", "count", "qa_count", "answered", "passed", "error"}
                    }
            result["groups"][model + "/" + stage] = group
    if (ROOT / "terminal.json").exists():
        result["status"] = "completed"
    elif (ROOT / "failure.json").exists():
        result["status"] = "needs_review"
        result["failure"] = json.loads((ROOT / "failure.json").read_text())
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "action", choices=["prepare", "offline", "probe", "launch", "controller", "worker", "status"]
    )
    parser.add_argument("--model", choices=["doubao", "plus"])
    parser.add_argument("--stage", choices=["first16", "remaining65"], default="first16")
    args = parser.parse_args()
    setup(args.stage)
    try:
        if args.action in {"prepare", "offline", "probe", "controller"}:
            globals()[args.action]()
        elif args.action == "worker":
            retest.run_group(NAME, args.model, attempt=f"{args.model}-{args.stage}")
        elif args.action == "status":
            print(json.dumps(status(), ensure_ascii=False))
        else:
            record = ROOT / "controller-launch.json"
            assert not record.exists(), "Attach; do not launch twice"
            with (ROOT / "controller.log").open("x") as log:
                proc = subprocess.Popen(
                    [retest.PYTHON, __file__, "controller"],
                    env=os.environ.copy(),
                    stdout=log,
                    stderr=log,
                    start_new_session=True,
                )
            retest.save(record, {"pid": proc.pid, "at": time.time()})
            print(json.dumps({"pid": proc.pid, "status": "launched"}))
    except Exception as error:
        folder = ROOT / NAME / f"{args.model}-{args.stage}" if args.action == "worker" else ROOT
        folder.mkdir(parents=True, exist_ok=True)
        retest.save(
            folder / "failure.json",
            {"action": args.action, "error": str(error), "type": type(error).__name__, "at": time.time()},
        )
        raise


if __name__ == "__main__":
    main()
