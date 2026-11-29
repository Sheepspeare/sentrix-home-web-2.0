"""Replay frozen planner validators on saved responses; never issue model requests."""

import collections
import gzip
import hashlib
import inspect
import json
import sys
import time
from pathlib import Path

ROOT = Path("/var/tmp/sentrix-model-code-retest-expanded-20261129")
FOLDER = ROOT / "this-week-improved/doubao"
SOURCE = Path(
    "/home/realmagic/xy/benchmarks/atm-bench/experiments/flash-condition-fusion-20261126/release-bc736153/apps/api/src"
)


def load(path):
    return json.loads(Path(path).read_text())


def main():
    sys.path.insert(0, str(SOURCE))
    from sentrix.domain.assistant import intent

    assert Path(inspect.getfile(intent)).is_relative_to(SOURCE)
    target = FOLDER / "planner-diagnosis.json"
    assert not target.exists(), "Read the existing diagnosis receipt"
    started = load(FOLDER / "started.json")
    items = {}
    for line in (FOLDER / "results" / started["run_id"] / "results.jsonl").open():
        row = json.loads(line)
        items[row["qa_id"]] = row
    blocked = {q: r for q, r in items.items() if r.get("termination_reason") == "planner_blocked"}
    assert len(blocked) == 56
    expected = collections.Counter(
        c.get("output_format_error")
        for r in blocked.values()
        for c in r.get("model_call_metrics", [])
        if c.get("call_type") == "planner"
    )
    details = []
    seen_responses = set()
    for path in sorted((FOLDER / "agent-http/raw").glob("*.json.gz")):
        with gzip.open(path, "rt") as stream:
            raw = json.load(stream)
        body = raw["request"]
        if (
            body.get("max_tokens") == 1
            or body.get("response_format", {}).get("json_schema", {}).get("name") != "planner_declaration"
        ):
            continue
        text = "\n".join(m["content"] for m in body["messages"] if isinstance(m.get("content"), str))
        matches = [q for q, r in blocked.items() if r["question"] in text]
        if not matches:
            continue
        assert len(matches) == 1
        qa = matches[0]
        response = raw["response"]
        assert raw["http_status"] == 200 and response["id"] not in seen_responses
        seen_responses.add(response["id"])
        encoded = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode()
        assert hashlib.sha256(encoded).hexdigest() == raw["request_sha256"]
        content = response["choices"][0]["message"]["content"]
        observed = {}

        def trace(frame, event, arg, observed=observed):
            if frame.f_code is intent.parse_declaration.__code__ and event == "return":
                observed["return_line"] = frame.f_lineno
                observed["return_reason"] = arg[1]
                item = frame.f_locals.get("item") or {}
                observed["requirement"] = dict(item)
            if frame.f_code is intent.parse_conditions.__code__ and event == "exception":
                observed["condition_error"] = str(arg[1])
            return trace

        sys.settrace(trace)
        try:
            _, reason = intent.parse_declaration(
                content, scope_id=items[qa]["scope_id"], question=items[qa]["question"]
            )
        finally:
            sys.settrace(None)
        assert reason in ("invalid_requirement", "condition_source_not_in_question")
        item = observed.get("requirement") or {}
        line = observed["return_line"]
        branch = {
            537: "missing_description_or_predicate_or_placeholder",
            541: "invalid_value_type",
            543: "required_not_boolean",
            547: "scope_not_object",
            552: "unknown_scope_key",
            571: "conditions_rejected",
            573: "source_text_not_verbatim_question",
        }.get(line)
        assert branch is not None, line
        details.append(
            {
                "qa_id": qa,
                "raw": str(path),
                "response_id": response["id"],
                "request_sha256": raw["request_sha256"],
                "reason": reason,
                "branch": branch,
                "condition_error": observed.get("condition_error"),
                "line": line,
                "requirement": item,
                "retry_feedback": intent.correction_hint(reason),
                "json_valid": isinstance(json.loads(content), dict),
            }
        )
    actual = collections.Counter(d["reason"] for d in details)
    assert actual == expected and len(details) == 168
    per_qa = collections.Counter(d["qa_id"] for d in details)
    assert len(per_qa) == 56 and set(per_qa.values()) == {3}
    state = load(FOLDER / "judge/scoring-state.json")
    # Scorer result status varies across versions; use the native validator.
    from photobench.domain.evaluation.profiles import valid_result

    scores = {
        v["qa_id"]: v["score"] / v["max_score"] for v in state["scoring_results"].values() if valid_result(v)
    }
    assert len(scores) == 81
    errors = collections.Counter(d.get("condition_error") or "" for d in details)
    summary = {
        "at": time.time(),
        "status": "completed",
        "new_model_requests": 0,
        "qa_total": 81,
        "blocked_questions": 56,
        "blocked_http200": len(details),
        "three_attempts_each": True,
        "reproduced_reasons": dict(actual),
        "branches": dict(collections.Counter(d["branch"] for d in details)),
        "condition_errors": dict(errors),
        "blocked_points": sum(scores[q] for q in blocked),
        "other_questions": 25,
        "other_points": sum(scores[q] for q in scores if q not in blocked),
        "json_valid": sum(d["json_valid"] for d in details),
        "source_sha256": hashlib.sha256(Path(inspect.getfile(intent)).read_bytes()).hexdigest(),
    }
    target.write_text(json.dumps({"summary": summary, "details": details}, ensure_ascii=False, indent=2))
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
