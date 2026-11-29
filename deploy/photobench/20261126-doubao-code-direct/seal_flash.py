"""Record a paused Flash experiment without changing products or source evidence."""

from __future__ import annotations

import hashlib
import json
import sqlite3
import sys
import time
from pathlib import Path

BASE = Path("/home/realmagic/xy/benchmarks/atm-bench/experiments")
GROUPS = {
    "baseline-large": (3029275, 8306),
    "improved-large": (3029276, 8303),
    "improved-limited": (3029277, 8304),
    "planner-large": (3029278, 8297),
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    sys.path.insert(0, str(BASE / "planner-account8-retry-20261127"))
    from representative_qa import process_environment

    root = BASE / "flash-sealed-20261129"
    root.mkdir(exist_ok=True)
    receipt = root / "receipt.json"
    if receipt.exists():
        print(receipt.read_text())
        return
    groups = {}
    for name, (pid, port) in GROUPS.items():
        stat = Path(f"/proc/{pid}/stat").read_text().split()
        assert stat[2] == "T", (name, stat[2])
        product_pid, words, env = process_environment(port)
        data = Path(env["SENTRIX_DATA_DIR"])
        with sqlite3.connect((data / "sentrix.db").as_uri() + "?mode=ro", uri=True) as db:
            db.row_factory = sqlite3.Row
            columns = [v[1] for v in db.execute("pragma table_info(agent_turns)")]
            allowed = [
                c
                for c in columns
                if c
                in {
                    "id",
                    "turn_id",
                    "conversation_id",
                    "scope_id",
                    "status",
                    "created_at",
                    "updated_at",
                    "started_at",
                    "finished_at",
                    "completed_at",
                    "error_code",
                }
            ]
            active = [
                dict(r)
                for r in db.execute(
                    "select " + ",".join(allowed) + " from agent_turns where status in ('pending','running')"
                )
            ]
        source = BASE / "full-disk-recovery-20261127/prepared" / name
        manifests = []
        # Hash durable evaluator state, not model payloads or the active database.
        for path in sorted(source.rglob("*.json")):
            if any(p in {"http", "raw", "judge-http"} for p in path.relative_to(source).parts):
                continue
            manifests.append({"path": str(path), "bytes": path.stat().st_size, "sha256": digest(path)})
        source_code = Path(words[words.index("--app-dir") + 1])
        code_sha = {str(p.relative_to(source_code)): digest(p) for p in sorted(source_code.rglob("*.py"))}
        group = {
            "dispatcher_pid": pid,
            "dispatcher_start_ticks": stat[21],
            "dispatcher_state": stat[2],
            "product_pid": product_pid,
            "product_port": port,
            "data": str(data),
            "source": str(source_code),
            "source_sha256": code_sha,
            "state_files": manifests,
            "unsettled_turns": active,
            "unsettled_count": len(active),
            "runtime": {
                k: v
                for k, v in env.items()
                if k
                in {
                    "SENTRIX_VLM_MODEL",
                    "SENTRIX_VLM_BASE_URL",
                    "SENTRIX_VLM_CONTEXT_TOKENS",
                    "SENTRIX_VLM_REASONING_CONTEXT_TOKENS",
                    "SENTRIX_REASONING_MAX_MODEL_CALLS",
                    "SENTRIX_REASONING_MAX_TOOL_CALLS",
                    "SENTRIX_AGENT_TURN_MAX_WORKERS",
                }
            },
            "evidence_retained_in_place": str(source),
        }
        (root / f"{name}.json").write_text(json.dumps(group, ensure_ascii=False, indent=2))
        groups[name] = {
            "saved_state_files": len(manifests),
            "unsettled_count": len(active),
            "dispatcher_state": stat[2],
            "product_pid": product_pid,
            "manifest_sha256": digest(root / f"{name}.json"),
        }
    result = {
        "status": "sealed_paused",
        "at": time.time(),
        "groups": groups,
        "new_qa": 0,
        "new_judge": 0,
        "products_restarted": 0,
        "notes": (
            "State manifests frozen; original evidence retained. "
            "Unsettled DB rows are not accepted answers. No cancellation or retry."
        ),
    }
    receipt.write_text(json.dumps(result, ensure_ascii=False, indent=2))
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
