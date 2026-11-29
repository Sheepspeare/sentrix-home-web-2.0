"""Observe compact remote state; never launch or restart the measured work."""

import argparse
import json
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = "/home/realmagic/xy/benchmarks/atm-bench/experiments/model-code-retest-20261129"


def main():
    p = argparse.ArgumentParser()
    p.add_argument(
        "kind",
        choices=[
            "cloud",
            "cloud-recovery",
            "strata",
            "local",
            "expanded-cloud",
            "expanded-local",
            "planner-fixed",
        ],
    )
    p.add_argument("output", type=Path)
    p.add_argument("--hours", type=int, default=24)
    a = p.parse_args()
    a.output.mkdir(parents=True, exist_ok=True)
    failures = 0
    deadline = time.time() + a.hours * 3600
    while time.time() < deadline:
        command = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10"]
        if a.kind == "planner-fixed":
            command += [
                "192.168.0.100",
                "/home/realmagic/xy/releases/psh-b2030e1-100-20261117/.venv/bin/python "
                "/home/realmagic/xy/benchmarks/atm-bench/experiments/planner-contract-retest-20261129/"
                "planner_fix_retest.py status",
            ]
        elif a.kind.startswith("expanded-"):
            kind = a.kind.removeprefix("expanded-")
            command += [
                "192.168.0.100",
                "/home/realmagic/xy/releases/psh-b2030e1-100-20261117/.venv/bin/python "
                f"/var/tmp/sentrix-model-code-retest-expanded-20261129/expand.py status {kind}",
            ]
        elif a.kind in {"cloud", "cloud-recovery", "local"}:
            script = {"cloud": "controller", "cloud-recovery": "resume_cloud", "local": "local_q3"}[a.kind]
            command += [
                "192.168.0.100",
                f"{'/home/realmagic/xy/releases/psh-b2030e1-100-20261117/.venv/bin/python'} "
                f"{B}/{script}.py --status",
            ]
        else:
            command += [
                "-J",
                "192.168.0.100",
                "asus@192.168.1.119",
                "python3 /home/asus/xy/experiments/strata-retest-20261129/strata_start.py --status",
            ]
        r = subprocess.run(command, capture_output=True, text=True, timeout=60)
        if r.returncode:
            failures += 1
            (a.output / "observer-error.json").write_text(
                json.dumps({"at": time.time(), "consecutive": failures, "stderr": r.stderr[-1000:]})
            )
            if failures >= 3:
                return 1
        else:
            failures = 0
            data = json.loads(r.stdout)
            (a.output / "latest.json").write_text(json.dumps(data, ensure_ascii=False, indent=2))
            if data["status"] in {"completed", "needs_review"}:
                (a.output / "terminal.json").write_text(json.dumps(data, ensure_ascii=False, indent=2))
                return 0 if data["status"] == "completed" else 1
        time.sleep(30)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
