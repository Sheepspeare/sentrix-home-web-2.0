"""Compare saved Flash/Doubao planning and replay the frozen contract offline."""

import collections
import copy
import gzip
import hashlib
import json
import sqlite3
import sys
from pathlib import Path

B = Path("/home/realmagic/xy/benchmarks/atm-bench/experiments")
ROOT = Path("/var/tmp/sentrix-model-code-retest-expanded-20261129")
SOURCE = B / "flash-condition-fusion-20261126/release-bc736153/apps/api/src"


def read(path):
    return json.loads(Path(path).read_text())


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def wire_sample():
    """Check saved Flash wire payloads without rescanning completed trace work."""
    folder = ROOT / "this-week-improved/doubao"
    target = folder / "planner-wire-sample.json"
    assert not target.exists()
    report = read(folder / "planner-contract-comparison.json")
    expected = {
        call["messages"][1]["content"]: call for row in report["details"] for call in row["doubao_calls"][:1]
    }
    samples = []
    raw_folder = B / "flash-condition-fusion-20261126/direct-cloud16/qa/http/raw"
    for path in sorted(raw_folder.glob("*.json.gz")):
        with gzip.open(path, "rt") as stream:
            raw = json.load(stream)
        body = raw["request"]
        if body.get("response_format", {}).get("json_schema", {}).get("name") != "planner_declaration":
            continue
        matches = [
            m["content"]
            for m in body["messages"]
            if m.get("role") == "user" and isinstance(m.get("content"), str) and m["content"] in expected
        ]
        if not matches:
            continue
        prior = expected[matches[0]]
        samples.append(
            {
                "raw": str(path),
                "response_id": (raw.get("response") or {}).get("id"),
                "http_status": raw["metadata"].get("http_status"),
                "system_exact": digest(body["messages"][0]) == prior["system_sha"],
                "schema_exact": digest(body["response_format"]) == prior["schema_sha"],
                "enable_thinking": body.get("enable_thinking"),
                "temperature": body.get("temperature"),
                "doubao_thinking": read_raw_thinking(prior["raw"]),
            }
        )
        if len(samples) == 3:
            break
    assert len(samples) == 3
    target.write_text(json.dumps(samples, ensure_ascii=False, indent=2))
    print(json.dumps({"new_model_requests": 0, "flash_saved_wire_samples": samples}, ensure_ascii=False))


def read_raw_thinking(path):
    with gzip.open(path, "rt") as stream:
        request = json.load(stream)["request"]
    return {"thinking": request.get("thinking"), "temperature": request.get("temperature")}


def main():
    sys.path.insert(0, str(SOURCE))
    sys.path.insert(0, str(B / "planner-account8-retry-20261127"))
    from representative_qa import process_environment

    from sentrix.domain.assistant import intent
    from sentrix.domain.retrieval.query_conditions import ROLES

    target = ROOT / "this-week-improved/doubao/planner-contract-comparison.json"
    assert not target.exists(), "Read the saved comparison; do not overwrite evidence"
    plan = read(ROOT / "intent.json")
    group = plan["code_groups"]["this-week-improved"]
    source_hashes = {}
    for name in (
        "sentrix/domain/assistant/intent.py",
        "sentrix/domain/retrieval/query_conditions.py",
        "sentrix/application/assistant/goal_planner.py",
        "sentrix/infrastructure/assistant/chat_client.py",
    ):
        actual = hashlib.sha256((SOURCE / name).read_bytes()).hexdigest()
        assert actual == group["source_sha256"][name]
        source_hashes[name] = actual
    processes = {}
    for port in (8303, 8313):
        pid, words, env = process_environment(port)
        assert str(SOURCE) in words
        processes[port] = {"pid": pid, "source": str(SOURCE)}
        if port == 8303:
            flash_data = Path(env["SENTRIX_DATA_DIR"])

    folder = ROOT / "this-week-improved/doubao"
    started = read(folder / "started.json")
    rows = {}
    for line in (folder / "results" / started["run_id"] / "results.jsonl").open():
        row = json.loads(line)
        rows[row["qa_id"]] = row
    assert len(rows) == 81
    questions = {r["question"]: q for q, r in rows.items()}
    assert len(questions) == 81
    raw_by_qa = collections.defaultdict(list)
    expected_format = intent.planner_response_format(has_source_text=True)
    all_roles = set(ROLES)
    schema_pair_allowed = collections.Counter()
    for path in sorted((folder / "agent-http/raw").glob("*.json.gz")):
        with gzip.open(path, "rt") as stream:
            raw = json.load(stream)
        body = raw["request"]
        if (
            body.get("max_tokens") == 1
            or body.get("response_format", {}).get("json_schema", {}).get("name") != "planner_declaration"
        ):
            continue
        question = next(
            (
                m["content"]
                for m in body["messages"]
                if m.get("role") == "user" and m.get("content") in questions
            ),
            None,
        )
        assert question is not None
        q = questions[question]
        assert raw["http_status"] == 200
        assert body["response_format"] == expected_format
        content = raw["response"]["choices"][0]["message"]["content"]
        payload = intent.parse_json(content)
        invalid = []
        conditions_schema = body["response_format"]["json_schema"]["schema"]["properties"]["declaration"][
            "properties"
        ]["requirements"]["items"]["properties"]["conditions"]["items"]["properties"]
        role_enum = conditions_schema["role"]["enum"]
        for requirement in payload.get("declaration", {}).get("requirements", []):
            for condition in requirement.get("conditions", []):
                d, role = condition.get("dimension"), condition.get("role")
                if d not in all_roles or role not in ROLES[d]:
                    invalid.append(condition)
                    schema_pair_allowed[str(d in all_roles and role in role_enum)] += 1
        parsed, reason = intent.parse_declaration(content, scope_id=rows[q]["scope_id"], question=question)
        raw_by_qa[q].append(
            {
                "raw": str(path),
                "response_id": raw["response"]["id"],
                "request_sha": raw["request_sha256"],
                "messages": body["messages"],
                "system_sha": digest(body["messages"][0]),
                "schema_sha": digest(body["response_format"]),
                "valid": parsed is not None,
                "reason": reason,
                "invalid_conditions": invalid,
                "payload": payload,
            }
        )

    turns = read(B / "representative83-priority-20261127/view83-four-groups-final.json")["fusion_large"][
        "turns"
    ]
    details = []
    flash_reasons = collections.Counter()
    flash_pairs = collections.Counter()
    initial_prompts = collections.Counter()
    with sqlite3.connect((flash_data / "sentrix.db").as_uri() + "?mode=ro", uri=True) as db:
        for q, row in rows.items():
            stored = db.execute(
                "select question,termination_reason,trace_json from agent_turns where id=?", (turns[q],)
            ).fetchone()
            assert stored is not None and stored[0] == row["question"]
            trace = json.loads(stored[2])
            calls = [c for c in trace.get("debug_calls", []) if c.get("call_type") == "planner"]
            flash = []
            for call in calls:
                content = (call.get("response") or {}).get("content")
                if not content:
                    flash.append({"error_type": call.get("error_type"), "status": call.get("status")})
                    continue
                parsed, reason = intent.parse_declaration(
                    content, scope_id=row["scope_id"], question=row["question"]
                )
                flash_reasons[str(reason)] += 1
                payload = intent.parse_json(content)
                for requirement in payload.get("declaration", {}).get("requirements", []):
                    for condition in requirement.get("conditions", []):
                        flash_pairs[str((condition.get("dimension"), condition.get("role")))] += 1
                flash.append({"valid": parsed is not None, "reason": reason, "payload": payload})
            doubao = sorted(raw_by_qa[q], key=lambda r: len(r["messages"]))
            if calls and doubao:
                same = digest(calls[0]["messages"][0]) == doubao[0]["system_sha"]
                initial_prompts[str(same)] += 1
            else:
                same = None
                initial_prompts["missing"] += 1
            details.append(
                {
                    "qa_id": q,
                    "flash_turn": turns[q],
                    "flash_termination": stored[1],
                    "flash_calls": flash,
                    "doubao_termination": row.get("termination_reason"),
                    "doubao_calls": doubao,
                    "first_system_exact": same,
                }
            )
    blocked = [d for d in details if d["doubao_termination"] == "planner_blocked"]
    # A minimal contract example: pair is accepted by both enums but rejected by parser.
    example = copy.deepcopy(next(r for rs in raw_by_qa.values() for r in rs if r["invalid_conditions"]))
    q = next(q for q, rs in raw_by_qa.items() if any(r["response_id"] == example["response_id"] for r in rs))
    payload = example["payload"]
    req = payload["declaration"]["requirements"][0]
    req["conditions"] = [
        {
            "dimension": "event",
            "role": "event",
            "value": "test",
            "required": True,
            "anchor": "",
            "relation": "is",
            "source_text": "",
        }
    ]
    payload["declaration"]["requirements"] = [req]
    _, rejected = intent.parse_declaration(
        json.dumps(payload), scope_id=rows[q]["scope_id"], question=rows[q]["question"]
    )
    req["conditions"][0]["role"] = "anchor"
    accepted, accepted_reason = intent.parse_declaration(
        json.dumps(payload), scope_id=rows[q]["scope_id"], question=rows[q]["question"]
    )
    assert rejected == "invalid_requirement" and accepted is not None
    summary = {
        "new_model_requests": 0,
        "same_frozen_source_sha_verified": source_hashes,
        "processes": processes,
        "paired_questions": len(details),
        "first_system_exact": dict(initial_prompts),
        "doubao_planner_http": sum(map(len, raw_by_qa.values())),
        "doubao_schema_matches_frozen_code": True,
        "invalid_pairs_also_allowed_by_schema_independent_enums": dict(schema_pair_allowed),
        "flash_replayed_reasons": dict(flash_reasons),
        "flash_condition_pairs": dict(flash_pairs),
        "flash_final_terminations": dict(collections.Counter(d["flash_termination"] for d in details)),
        "doubao_blocked": len(blocked),
        "same56_flash_has_accepted_plan": sum(any(c.get("valid") for c in d["flash_calls"]) for d in blocked),
        "same56_flash_planner_blocked": sum(d["flash_termination"] == "planner_blocked" for d in blocked),
        "deterministic_contract_test": {"event_event": rejected, "event_anchor": accepted_reason},
    }
    target.write_text(json.dumps({"summary": summary, "details": details}, ensure_ascii=False, indent=2))
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    if "--wire-sample" in sys.argv:
        wire_sample()
    else:
        main()
