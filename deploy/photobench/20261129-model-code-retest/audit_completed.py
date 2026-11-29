"""Verify a finished group's saved definitions, code and model HTTP without requests."""

import argparse
import collections
import gzip
import hashlib
import json
import os
import time

import retest


def inspect_http(folder, judge=False):
    rows = []
    for path in sorted(folder.glob("*.json.gz")):
        with gzip.open(path, "rt") as stream:
            record = json.load(stream)
        body = record["request"]
        encoded = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode()
        assert hashlib.sha256(encoded).hexdigest() == record["request_sha256"]
        response = record.get("response") or {}
        if judge:
            assert body["temperature"] == 0 and body["max_tokens"] == 2048
            assert body["thinking"] == {"type": "disabled"}
            assert not any(isinstance(message.get("content"), list) for message in body["messages"])
            assert record["http_status"] == 200
            assert not any(
                choice.get("message", {}).get("reasoning_content") for choice in response.get("choices", [])
            )
        rows.append(
            {
                "id": record["id"],
                "response_id": response.get("id"),
                "http_status": record.get("http_status"),
                "error_type": record.get("error_type"),
                "usage": response.get("usage"),
                "probe": body.get("max_tokens") == 1,
                "explicit_temperature": "temperature" in body,
                "has_image": any(
                    isinstance(message.get("content"), list)
                    and any(part.get("type") == "image_url" for part in message["content"])
                    for message in body.get("messages", [])
                ),
            }
        )
    ids = [row["response_id"] for row in rows if row["response_id"]]
    assert len(ids) == len(set(ids)), "Response identity collision requires inspection"
    return {
        "requests": len(rows),
        "http_statuses": dict(collections.Counter(str(row["http_status"]) for row in rows)),
        "known_tokens": sum((row["usage"] or {}).get("total_tokens", 0) for row in rows),
        "missing_usage": sum(not row["usage"] for row in rows),
        "probe_requests": sum(row["probe"] for row in rows),
        "image_requests": sum(row["has_image"] for row in rows),
        "explicit_temperature_requests": sum(row["explicit_temperature"] for row in rows),
        "request_hashes_verified": True,
        "response_ids_unique": True,
    }


def main():
    from photobench.domain.datasets.qa_taxonomy import qa_fingerprint
    from photobench.infrastructure.results.store import FileRunStore

    parser = argparse.ArgumentParser()
    parser.add_argument("group", choices=list(retest.CODES))
    parser.add_argument("attempt")
    args = parser.parse_args()
    root = retest.ROOT
    folder = root / args.group / args.attempt
    target = folder / "acceptance.json"
    assert not target.exists(), "Reuse the existing receipt"
    os.environ.pop("PHOTOBENCH_SPLIT_RESULTS", None)
    terminal = json.loads((folder / "terminal.json").read_text())
    assert terminal["status"] == "completed"
    started = json.loads((folder / "started.json").read_text())
    state = FileRunStore(folder / "results").load_state(started["run_id"])
    snapshot = json.loads((root / "snapshot16.json").read_text())
    expected = {row["qa_id"] for row in snapshot["rows"]}
    assert len(state["items"]) == len(expected) == 16
    assert {item["qa_id"] for item in state["items"]} == expected
    assert qa_fingerprint(state["qa_snapshot"]["rows"]) == qa_fingerprint(snapshot["rows"])
    plan = json.loads((root / "intent.json").read_text())
    group = plan["code_groups"][args.group]
    from pathlib import Path

    source = Path(group["source"])
    assert all(retest.sha(source / path) == sha for path, sha in group["source_sha256"].items())
    album = json.loads((root / args.group / "album-receipt.json").read_text())
    assert album["new_embeddings"] == album["new_imports"] == 0
    assert album["source_db_sha256"] == plan["album_db_sha256"]
    protocol = json.loads((folder / "judge/protocol.json").read_text())
    agent = inspect_http(folder / "agent-http/raw")
    judge = inspect_http(folder / "judge/http/raw", judge=True)
    score = next(iter(terminal["scoring"]["summaries"].values()))
    assert judge["requests"] == score["judge_responses"]
    assert judge["known_tokens"] == score["judge_tokens"]
    result = {
        "status": "completed",
        "at": time.time(),
        "run_id": started["run_id"],
        "qa_count": 16,
        "scored": score["scored"],
        "qs_mean": score["normalized_mean"],
        "source_files_verified": len(group["source_sha256"]),
        "definitions_sha256": qa_fingerprint(snapshot["rows"]),
        "album_receipt_verified": True,
        "new_embeddings": 0,
        "new_imports": 0,
        "execution_statuses": dict(
            collections.Counter(item.get("execution_status") for item in state["items"])
        ),
        "termination_reasons": dict(
            collections.Counter(str(item.get("termination_reason")) for item in state["items"])
        ),
        "agent_http": agent,
        "judge_http": judge,
        "protocol_sha256": retest.sha(folder / "judge/protocol.json"),
        "gt_options": protocol.get("evaluation_options"),
        "scope": "Saved source/code/definition and HTTP receipts; no new model requests",
    }
    retest.save(target, result)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
