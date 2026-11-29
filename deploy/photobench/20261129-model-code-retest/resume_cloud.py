"""Continue the QA-zero configuration failure; preserve the other running group."""

import json
import os
import subprocess
import sys
import time

import retest

ROOT = retest.ROOT
RECOVERY = ROOT / "cloud-recovery1"
GROUPS = [
    ("last-week", "doubao-recovery1"),
    ("this-week-original", "doubao"),
    ("last-week", "plus"),
    ("this-week-original", "plus"),
]


def status():
    result = {"at": time.time(), "status": "running", "groups": {}}
    for name, key in GROUPS:
        folder = ROOT / name / key
        item = {}
        for stage in ("started", "qa-terminal", "terminal", "failure"):
            path = folder / (stage + ".json")
            if path.exists():
                value = json.loads(path.read_text())
                item[stage] = {k: v for k, v in value.items() if k != "qa_ids"}
        result["groups"][name + "/" + key] = item
    for stage in ("terminal", "failure"):
        path = RECOVERY / (stage + ".json")
        if path.exists():
            result[stage] = json.loads(path.read_text())
            result["status"] = "completed" if stage == "terminal" else "needs_review"
    return result


def wait_for(name, key):
    folder = ROOT / name / key
    while True:
        if (folder / "failure.json").exists():
            raise RuntimeError(f"Inspect {name}/{key}/failure.json before further requests")
        terminal = folder / "terminal.json"
        if terminal.exists():
            assert json.loads(terminal.read_text())["status"] == "completed"
            return
        retest.save(RECOVERY / "progress.json", status())
        time.sleep(30)


def main():
    RECOVERY.mkdir()
    old = json.loads((ROOT / "last-week/doubao/qa-terminal.json").read_text())
    assert old["count"] == 0 and old["fatal_error"].endswith("reasoning_max_steps")
    assert retest.active(ROOT / "last-week/data") == 0
    assert not (ROOT / "last-week/plus-launch.json").exists()
    retest.save(RECOVERY / "intent.json", {"at": time.time(), "preserved_failed_stage": old})
    retest.launch("last-week", "doubao", "doubao-recovery1")
    for name, key in GROUPS[:2]:
        wait_for(name, key)
    # The original controller stops on its recorded QA-zero child failure.
    for name in retest.CODES:
        assert not (ROOT / name / "plus-launch.json").exists()
        retest.launch(name, "plus")
    for name, key in GROUPS[2:]:
        wait_for(name, key)
    retest.save(RECOVERY / "terminal.json", {"status": "completed", "at": time.time()})


if __name__ == "__main__":
    if "--status" in sys.argv:
        print(json.dumps(status(), ensure_ascii=False))
    elif "--launch" in sys.argv:
        assert not RECOVERY.exists(), "Attach to the existing recovery"
        env = os.environ.copy()
        env["PYTHONPATH"] = str(retest.EVAL)
        env.pop("PHOTOBENCH_SPLIT_RESULTS", None)
        with (ROOT / "cloud-recovery1.log").open("x") as log:
            child = subprocess.Popen(
                [retest.PYTHON, __file__], env=env, stdout=log, stderr=log, start_new_session=True
            )
        retest.save(ROOT / "cloud-recovery1-launch.json", {"pid": child.pid, "at": time.time()})
        print(json.dumps({"pid": child.pid}))
    else:
        try:
            main()
        except Exception as error:
            RECOVERY.mkdir(exist_ok=True)
            retest.save(RECOVERY / "failure.json", {"error": str(error), "at": time.time()})
            raise
