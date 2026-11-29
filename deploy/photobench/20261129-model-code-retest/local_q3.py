"""Pair the local deployment with saved 128K Flash answers on frozen definitions."""

import copy
import hashlib
import json
import os
import subprocess
import sys
import time

import retest

CLOUD = retest.ROOT
ROOT = retest.B / "local-q3-cloudflash-retest-20261129"
PYTHON = retest.PYTHON


def configure_local():
    retest.ROOT = ROOT
    retest.CODES = {"last-week": (8305, 8312, retest.CODES["last-week"][2])}
    retest.MODELS["strata"] = ("qwen3.8-flash-next-iq3_xxs", "http://192.168.1.119:8081/v1", "strata")
    retest.UNIT_PREFIX = "sentrix-local-q3-retest-20261129-"
    retest.QA_CONCURRENCY = 1
    # Keep the 3660-second question limit. Allow local CPU/GPU prefill to finish.
    retest.CHAT_TIMEOUT = 1800
    retest.HTTP_TIMEOUT = 1800


def select_saved():
    from photobench.domain.datasets.qa_taxonomy import qa_fingerprint
    from photobench.infrastructure.results.store import FileRunStore

    source = retest.B / "representative83-missing-qa-20261127-v7/large"
    started = json.loads((source / "started.json").read_text())
    assert started["context_tokens"] == 131072
    state = FileRunStore(source / "results").load_state(started["run_id"])
    runtime = state["runtime_snapshot"]
    cloud_plan = json.loads((CLOUD / "intent.json").read_text())
    assert runtime["product_build_revision"] == cloud_plan["code_groups"]["last-week"]["revision"]
    settings = runtime["product_settings"]
    assert settings["vlm_context_tokens"] == settings["vlm_reasoning_context_tokens"] == 131072
    assert settings["reasoning_max_model_calls"] == 100 and settings["reasoning_max_tool_calls"] == 600
    assert state["scope_id"] == retest.SCOPE
    full = json.loads((CLOUD / "snapshot16.json").read_text())
    original = json.loads((retest.B / "representative83-priority-20261127/intent.json").read_text())
    candidates = {item["qa_id"]: item for item in state["items"]}
    definitions = {row["qa_id"]: row for row in state["qa_snapshot"]["rows"]}
    source_rows = {row["qa_id"]: row for row in full["rows"]}
    excluded = {}
    for qa_id, item in candidates.items():
        reasons = []
        for call in item.get("model_call_metrics") or []:
            diag = call.get("diagnostics") or {}
            if call.get("error_type") == "ModelServiceError" or (diag.get("http_status") or 0) >= 400:
                reasons.append(
                    {
                        "call_id": call.get("call_id"),
                        "type": call.get("error_type"),
                        "http_status": diag.get("http_status"),
                    }
                )
            window = diag.get("context_window_tokens")
            assert window in (None, 131072), (qa_id, window)
        if reasons:
            excluded[qa_id] = reasons
    # Order is frozen before this run. Do not select by correctness or score;
    # ordinary budget/context/wall-clock failures remain eligible.
    order = list(dict.fromkeys([row["qa_id"] for row in full["rows"]] + original["representative_ids"]))
    ids = [qa for qa in order if qa in candidates and qa not in excluded][:16]
    assert len(ids) == 16
    for qa_id in set(ids) & set(source_rows):
        assert qa_fingerprint([source_rows[qa_id]]) == qa_fingerprint([definitions[qa_id]])
    snapshot = copy.deepcopy(state["qa_snapshot"])
    snapshot["rows"] = [definitions[qa] for qa in ids]
    snapshot["count"] = 16
    snapshot["definition_sha256"] = qa_fingerprint(snapshot["rows"])
    selected = [candidates[qa] for qa in ids]
    # Materialize lazily stored evidence only on 100, never on the client.
    evidence = {"run_id": state["run_id"], "qa_snapshot": snapshot, "items": selected}
    retest.save(ROOT / "cloud-flash-selected.json", evidence)
    retest.save(
        ROOT / "selection.json",
        {
            "at": time.time(),
            "source_run": state["run_id"],
            "source": str(source),
            "source_context_tokens": 131072,
            "ids": ids,
            "excluded_service_calls": excluded,
            "selected_execution_statuses": {qa: candidates[qa].get("execution_status") for qa in ids},
            "selected_termination_reasons": {qa: candidates[qa].get("termination_reason") for qa in ids},
            "definitions_sha256": snapshot["definition_sha256"],
            "selected_evidence_sha256": retest.sha(ROOT / "cloud-flash-selected.json"),
            "cloud_snapshot16_overlap": len(set(ids) & set(source_rows)),
            "selection": "Original frozen order, 128K saved answers; exclude explicit service failures only",
            "answer_sha256": {
                qa: hashlib.sha256(str(candidates[qa].get("answer", "")).encode()).hexdigest() for qa in ids
            },
        },
    )
    return snapshot


def child(action):
    record = ROOT / (action + "-launch.json")
    assert not record.exists()
    env = os.environ.copy()
    env["PYTHONPATH"] = str(retest.EVAL)
    env.pop("PHOTOBENCH_SPLIT_RESULTS", None)
    with (ROOT / (action + ".log")).open("x") as log:
        proc = subprocess.Popen(
            [PYTHON, __file__, action], env=env, stdout=log, stderr=log, start_new_session=True
        )
    retest.save(record, {"pid": proc.pid, "at": time.time()})
    return proc


def status():
    result = {"status": "running", "at": time.time(), "stages": {}}
    for key in (
        "intent",
        "prepared",
        "controller-launch",
        "worker-launch",
        "score-cloud-launch",
        "terminal",
        "failure",
    ):
        path = ROOT / (key + ".json")
        if path.exists():
            value = json.loads(path.read_text())
            result["stages"][key] = {
                k: v for k, v in value.items() if k in {"status", "at", "pid", "error", "qa_concurrency"}
            }
    for key in ("strata", "cloud-flash-reused"):
        folder = ROOT / "last-week" / key
        item = {}
        for stage in ("started", "qa-terminal", "terminal", "failure"):
            path = folder / (stage + ".json")
            if path.exists():
                value = json.loads(path.read_text())
                item[stage] = {k: v for k, v in value.items() if k != "qa_ids"}
        result["stages"][key] = item
    if (ROOT / "terminal.json").exists():
        result["status"] = "completed"
    elif (ROOT / "failure.json").exists():
        result["status"] = "needs_review"
    return result


def main():
    assert json.loads((CLOUD / "local-vision-probe/terminal.json").read_text())["actual_image_input"]
    for path in ("prepare_album.py", "transport"):
        (ROOT / path).symlink_to(CLOUD / path, target_is_directory=path == "transport")
    snapshot = select_saved()
    retest.prepare(snapshot)
    a = child("worker")
    b = child("score-cloud")
    while a.poll() is None or b.poll() is None:
        retest.save(ROOT / "progress.json", status())
        time.sleep(30)
    assert a.returncode == b.returncode == 0, (a.returncode, b.returncode)
    retest.save(ROOT / "terminal.json", {"status": "completed", "at": time.time(), "qa_count": 16})


if __name__ == "__main__":
    configure_local()
    if "--status" in sys.argv:
        print(json.dumps(status()))
    elif "--launch" in sys.argv:
        ROOT.mkdir()
        print(json.dumps({"pid": child("controller").pid}))
    else:
        action = sys.argv[1]
        try:
            if action == "worker":
                retest.run_group("last-week", "strata")
            elif action == "score-cloud":
                (ROOT / "last-week/cloud-flash-reused").mkdir()
                retest.score(
                    "last-week",
                    "doubao",
                    json.loads((ROOT / "cloud-flash-selected.json").read_text()),
                    "cloud-flash-reused",
                )
            else:
                assert action == "controller"
                main()
        except Exception as error:
            retest.save(
                ROOT / ("failure.json" if action == "controller" else action + "-failure.json"),
                {"error": str(error), "at": time.time()},
            )
            raise
