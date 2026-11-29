"""Resume only saved-cloud scoring; observe the already launched local forty QA."""

import argparse
import json
import os
import subprocess
import time
from pathlib import Path

import expand
import retest

ROOT = expand.LOCAL
RECOVERY = ROOT / "pair-recovery1"


def read(path):
    return json.loads(path.read_text())


def alive(pid):
    path = Path(f"/proc/{pid}/stat")
    return path.exists() and path.read_text().rsplit(")", 1)[1].split()[0] != "Z"


def score():
    expand.setup("local", "last-week", "cloud-flash-reused")
    folder = ROOT / "last-week/cloud-flash-reused"
    folder.mkdir(exist_ok=True)
    assert not (folder / "judge").exists(), "Inspect existing scoring before any recovery"
    state = read(ROOT / "cloud-flash-selected.json")
    assert len(state["items"]) == 40
    retest.score("last-week", "doubao", state, "cloud-flash-reused")


def launch():
    RECOVERY.mkdir(exist_ok=True)
    record = RECOVERY / "launch.json"
    assert not record.exists(), "Attach to existing recovery"
    old = read(ROOT / "last-week-cloud-flash-reused-score-cloud-launch.json")
    assert not alive(old["pid"]), "Original scoring still active"
    assert not (ROOT / "last-week/cloud-flash-reused/judge").exists()
    with (RECOVERY / "score.log").open("x") as log:
        process = subprocess.Popen(
            [retest.PYTHON, __file__, "score"],
            env=os.environ.copy(),
            stdout=log,
            stderr=log,
            start_new_session=True,
        )
    retest.save(record, {"pid": process.pid, "at": time.time(), "new_qa_requests": 0})
    print(json.dumps({"status": "launched", "pid": process.pid, "new_qa_requests": 0}))


def observe():
    RECOVERY.mkdir(exist_ok=True)
    deadline = time.time() + 7 * 86400
    while time.time() < deadline:
        result = {"status": "running", "at": time.time(), "groups": {}}
        for name, launch in (
            ("strata", ROOT / "last-week-strata-worker-launch.json"),
            ("cloud-flash-reused", RECOVERY / "launch.json"),
        ):
            folder = ROOT / "last-week" / name
            terminal = folder / "terminal.json"
            if terminal.exists():
                value = read(terminal)
                result["groups"][name] = {k: value.get(k) for k in ("status", "qa_count", "answered")}
                if value["status"] != "completed":
                    raise RuntimeError(f"{name}: saved terminal requires review")
            elif launch.exists():
                assert alive(read(launch)["pid"]), (
                    f"{name}: process exited before terminal; inspect saved evidence"
                )
            elif time.time() - read(RECOVERY / "intent.json")["at"] > 300:
                raise RuntimeError("Scoring recovery not launched")
        retest.save(RECOVERY / "progress.json", result)
        if len(result["groups"]) == 2:
            result["status"] = "completed"
            retest.save(RECOVERY / "terminal.json", result)
            print(json.dumps(result))
            return
        time.sleep(30)
    raise TimeoutError("Pair observation deadline reached")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("score", "launch", "observe"))
    action = parser.parse_args().action
    try:
        globals()[action]()
    except Exception as error:
        RECOVERY.mkdir(exist_ok=True)
        retest.save(
            RECOVERY / (action + "-failure.json"),
            {
                "status": "needs_review",
                "action": action,
                "type": type(error).__name__,
                "error": str(error),
                "at": time.time(),
            },
        )
        raise


if __name__ == "__main__":
    main()
