"""Run the authorized first-sixteen matrix and stop for review before expansion."""

import json
import os
import subprocess
import sys
import time

import retest

ROOT = retest.ROOT


def status():
    data = {"at": time.time(), "groups": {}, "status": "running"}
    for name in retest.CODES:
        for model in retest.MODELS:
            folder = ROOT / name / model
            item = {}
            for key in ("started", "qa-terminal", "terminal", "failure"):
                p = folder / (key + ".json")
                if p.exists():
                    value = json.loads(p.read_text())
                    item[key] = {
                        k: v
                        for k, v in value.items()
                        if k in {"run_id", "count", "status", "qa_count", "answered", "type", "error", "at"}
                    }
            data["groups"][name + "/" + model] = item
    for key in ("controller-terminal", "controller-failure"):
        p = ROOT / (key + ".json")
        if p.exists():
            data[key] = json.loads(p.read_text())
            data["status"] = "completed" if key == "controller-terminal" else "needs_review"
    return data


def main():
    assert not (ROOT / "controller-intent.json").exists(), "Attach to existing controller"
    retest.save(
        ROOT / "controller-intent.json",
        {
            "at": time.time(),
            "stage": "first16-only",
            "order": ["doubao", "plus"],
            "code_groups": list(retest.CODES),
            "auto_expand83": False,
        },
    )
    retest.prepare()
    for model in retest.MODELS:
        children = {name: retest.launch(name, model) for name in retest.CODES}
        while any(child.poll() is None for child in children.values()):
            retest.save(ROOT / "progress.json", status())
            time.sleep(15)
        for name, child in children.items():
            assert child.returncode == 0, (name, model, child.returncode)
            terminal = json.loads((ROOT / name / model / "terminal.json").read_text())
            assert terminal["status"] == "completed", (name, model, terminal["status"])
    retest.save(
        ROOT / "controller-terminal.json",
        {
            "status": "completed",
            "at": time.time(),
            "qa_count_per_group": 16,
            "groups": 4,
            "auto_expand83": False,
        },
    )


if __name__ == "__main__":
    if "--status" in sys.argv:
        print(json.dumps(status(), ensure_ascii=False))
    elif "--launch" in sys.argv:
        assert not (ROOT / "controller-launch.json").exists()
        env = os.environ.copy()
        env["PYTHONPATH"] = str(retest.EVAL)
        env.pop("PHOTOBENCH_SPLIT_RESULTS", None)
        with (ROOT / "controller.log").open("x") as log:
            child = subprocess.Popen(
                [retest.PYTHON, __file__],
                env=env,
                stdout=log,
                stderr=log,
                start_new_session=True,
            )
        retest.save(ROOT / "controller-launch.json", {"pid": child.pid, "at": time.time()})
        print(json.dumps({"pid": child.pid}))
    else:
        try:
            main()
        except Exception as error:
            retest.save(
                ROOT / "controller-failure.json",
                {"type": type(error).__name__, "error": str(error), "at": time.time()},
            )
            raise
