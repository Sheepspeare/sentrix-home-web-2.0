"""Preserve finished local answers and valid scores; score only missing targets."""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import threading
import time
from pathlib import Path

import retest

BASE = Path("/var/tmp/sentrix-model-code-retest-expanded-20261129/local-q3")
SOURCE = BASE / "last-week/strata/judge"
ROOT = BASE / "local-judge-recovery1"


def read(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def valid_scores(state):
    from photobench.domain.evaluation.profiles import valid_result

    return {key: value for key, value in state.get("scoring_results", {}).items() if valid_result(value)}


def prepare():
    assert not ROOT.exists(), "Reuse existing preparation"
    state = read(SOURCE / "scoring-state.json")
    valid = valid_scores(state)
    ROOT.mkdir()
    shutil.copy2(SOURCE / "scoring-state.json", ROOT / "scoring-state.json")
    shutil.copy2(SOURCE / "protocol.json", ROOT / "protocol.json")
    retest.save(
        ROOT / "intent.json",
        {
            "at": time.time(),
            "input_sha256": sha(SOURCE / "input.json"),
            "original_state_sha256": sha(SOURCE / "scoring-state.json"),
            "protocol_sha256": sha(SOURCE / "protocol.json"),
            "preserved_valid": valid,
            "valid_count": len(valid),
            "agent_requests": 0,
        },
    )
    print(json.dumps({"status": "prepared", "preserved_valid": len(valid), "agent_requests": 0}))


def work():
    from photobench.application.run_execution.judge import JudgeRunner
    from photobench.infrastructure.http.client import HttpxJsonClient

    intent = read(ROOT / "intent.json")
    assert sha(SOURCE / "input.json") == intent["input_sha256"]
    assert sha(ROOT / "protocol.json") == intent["protocol_sha256"]
    protocol = read(ROOT / "protocol.json")
    os.environ.update(
        RETEST_MODEL_URL=protocol["url"],
        RETEST_PROVIDER="doubao",
        RETEST_HTTP_DIR=str(ROOT / "http/raw"),
    )
    retest.load("recovery_capture", Path(__file__).parent / "transport/capture_transport.py").install()
    previous = read(retest.B / "representative83-priority-20261127/intent.json")
    scorer = retest.load("recovery_scorer", previous["scorer"])
    runner = JudgeRunner(
        http=HttpxJsonClient(),
        judge_url=protocol["url"],
        judge_model=protocol["model"],
        judge_api_key="",
        cancel=threading.Event(),
        evaluation_options=protocol["evaluation_options"],
    )
    result = scorer.score_saved(read(SOURCE / "input.json"), protocol, ROOT, runner, concurrency=2)
    current = read(ROOT / "scoring-state.json")
    assert all(current["scoring_results"].get(k) == v for k, v in intent["preserved_valid"].items())
    result.update(preserved_valid=len(intent["preserved_valid"]), agent_requests=0)
    retest.save(ROOT / "terminal.json", result)
    assert result["status"] == "completed", "Inspect only missing scores; retain strict validation"


def launch():
    assert not (ROOT / "launch.json").exists(), "Attach to existing recovery"
    with (ROOT / "worker.log").open("x") as log:
        child = subprocess.Popen(
            [retest.PYTHON, __file__, "work"],
            env=os.environ.copy(),
            stdout=log,
            stderr=log,
            start_new_session=True,
        )
    retest.save(ROOT / "launch.json", {"pid": child.pid, "at": time.time()})
    print(json.dumps({"status": "launched", "pid": child.pid, "agent_requests": 0}))


def observe():
    start = time.time()
    while time.time() - start < 86400:
        if (ROOT / "failure.json").exists():
            raise RuntimeError("Inspect saved recovery failure")
        if (ROOT / "terminal.json").exists():
            result = read(ROOT / "terminal.json")
            assert result["status"] == "completed", "Scoring needs review"
            print(json.dumps({"status": "completed", "agent_requests": 0}))
            return
        if (ROOT / "launch.json").exists():
            pid = read(ROOT / "launch.json")["pid"]
            stat = Path(f"/proc/{pid}/stat")
            assert stat.exists() and stat.read_text().rsplit(")", 1)[1].split()[0] != "Z"
        else:
            assert time.time() - start < 300, "Recovery not launched"
        time.sleep(10)
    raise TimeoutError("Judge recovery deadline reached")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("prepare", "work", "launch", "observe"))
    action = parser.parse_args().action
    try:
        globals()[action]()
    except Exception as error:
        if action == "work":
            retest.save(ROOT / "failure.json", {"type": type(error).__name__, "error": str(error)})
        raise


if __name__ == "__main__":
    main()
