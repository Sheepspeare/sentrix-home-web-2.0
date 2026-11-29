"""条件理解、字段角色及执行边界；不读取基准答案。"""

import json
from datetime import datetime

import pytest

from sentrix.domain.assistant.intent import parse_declaration, planner_response_format
from sentrix.domain.retrieval.query_conditions import QueryCondition, executable_conditions, parse_conditions
from sentrix.domain.retrieval.time_expression import parse_time_expression

NOW = datetime(2026, 11, 26)


@pytest.mark.parametrize(
    "expression,start,end",
    [
        ("2024年2月下旬", "2024-02-21", "2024-03-01"),
        ("2022年3月中旬", "2022-03-11", "2022-03-21"),
        ("2022年3月21日至3月31日", "2022-03-21", "2022-04-01"),
        ("2022-03-21-2022-03-31", "2022-03-21", "2022-04-01"),
        ("2022-03-21/2022-04-01", "2022-03-21", "2022-04-01"),
        ("2022年12月31日至2023年1月2日", "2022-12-31", "2023-01-03"),
    ],
)
def test_calendar_bounds_preserve_the_complete_expression(expression, start, end):
    assert parse_time_expression(expression) == (datetime.fromisoformat(start), datetime.fromisoformat(end))


@pytest.mark.parametrize(
    "expression", ["2023-02-30", "2022年13月", "2022年3月某个周末", "3月21日", "2022-04-03/2022-04-01"]
)
def test_unresolved_or_invalid_time_never_becomes_a_broader_month(expression):
    assert parse_time_expression(expression) is None


def test_unsupported_place_roles_do_not_filter_by_capture_gps():
    for role in ("mentioned", "venue", "origin", "destination"):
        result = executable_conditions([QueryCondition("place", "Marseille", role)], now=NOW, exact=False)
        assert not result.filters
        assert result.pending[0][1] == "place_role_requires_content_evidence"


def test_capture_place_does_not_need_a_person_condition():
    result = executable_conditions([QueryCondition("place", "Porto", "capture")], now=NOW, exact=False)
    assert result.filters == {"place": "Porto"}


def test_pending_event_and_quantity_cannot_be_replaced_by_asset_statistics():
    result = executable_conditions(
        [
            QueryCondition("time", "第三天", "capture", state="pending", anchor="trip"),
            QueryCondition("quantity", "罐", "item"),
        ],
        now=NOW,
        exact=True,
    )
    assert not result.report()["answer_eligible"]
    assert len(result.pending) == 2


def test_photographer_is_preserved_as_a_required_unindexed_role():
    condition = QueryCondition("person", "我", "photographer")
    result = executable_conditions([condition], now=NOW, exact=False)
    assert result.pending == ((condition, "identity_role_not_indexed"),)
    assert not result.report()["answer_eligible"]
    narrator = QueryCondition("person", "我", "narrator", required=False)
    assert executable_conditions([narrator], now=NOW, exact=False).report()["answer_eligible"]


def test_relation_role_is_validated_against_dimension():
    with pytest.raises(ValueError, match="role"):
        parse_conditions([{"dimension": "place", "value": "我", "role": "photographer"}])


@pytest.mark.parametrize(
    "dimension,role,allowed",
    [
        ("event", "anchor", True),
        ("event", "event", False),
        ("time", "event", True),
        ("source", "asset", True),
        ("source", "document", False),
        ("place", "photographer", False),
    ],
)
def test_planner_schema_constrains_dimension_role_pairs(dimension, role, allowed):
    fields = planner_response_format()["json_schema"]["schema"]["properties"]["declaration"]["properties"][
        "requirements"
    ]["items"]["properties"]["conditions"]["items"]["anyOf"]
    matches = [
        s
        for s in fields
        if dimension in s["properties"]["dimension"]["enum"] and role in s["properties"]["role"]["enum"]
    ]
    assert bool(matches) == allowed
    assert all(s["additionalProperties"] is False and "source_text" in s["required"] for s in fields)


def test_planning_prompt_explains_role_pairs_from_shared_registry():
    from sentrix.domain.assistant.intent import build_prompt
    from sentrix.domain.retrieval.query_conditions import ROLES

    prompt = build_prompt()
    for dimension, roles in ROLES.items():
        assert f"- {dimension}: {' / '.join(roles)}" in prompt
    assert "event/anchor" in prompt and "time/event" in prompt


def test_planner_keeps_role_and_relation_without_turning_photographer_into_a_face_filter():
    conditions = [QueryCondition("person", "妈妈", "photographer", anchor="我", relation="母亲")]
    raw = {
        "action": "declare",
        "declaration": {
            "goal": "妈妈拍的照片",
            "requirements": [
                {
                    "id": "p",
                    "evidence_type": "photo_set",
                    "description": "妈妈拍的明明",
                    "predicate": "照片",
                    "value_type": "media_set",
                    "scope": {},
                    "required": True,
                    "conditions": [item.payload() for item in conditions],
                }
            ],
        },
    }
    requirements, error = parse_declaration(json.dumps(raw), scope_id="home", question="妈妈拍的明明")
    assert not error and requirements is not None
    assert requirements[0].conditions == tuple(conditions)
    assert "person" not in dict(requirements[0].scope)
    fields = planner_response_format()["json_schema"]["schema"]["properties"]["declaration"]["properties"][
        "requirements"
    ]["items"]
    assert "conditions" in fields["required"]


def test_time_intersection_keeps_timezone_and_rejects_incompatible_calendars():
    conditions = [
        QueryCondition("time", "2024年3月[Asia/Shanghai]", "capture"),
        QueryCondition("time", "2024年3月下旬[Asia/Shanghai]", "capture"),
    ]
    result = executable_conditions(conditions, now=NOW, exact=True)
    assert result.filters["time"] == "2024-03-21/2024-04-01[Asia/Shanghai]"
    assert not result.pending
    conditions[1] = QueryCondition("time", "2024年3月下旬", "capture")
    result = executable_conditions(conditions, now=NOW, exact=True)
    assert result.pending[0][1] == "incompatible_timezones"
    assert not result.report()["answer_eligible"]


def test_anchor_day_calculation_uses_original_ordinal_and_calendar():
    from sentrix.domain.retrieval.query_conditions import anchored_day

    condition = QueryCondition("time", "third day", "capture", anchor="trip", source_text="third day")
    assert anchored_day(condition, "2024-02-28") == "2024-03-01"
    with pytest.raises(ValueError):
        anchored_day(QueryCondition("time", "third day", "capture"), "2024-02-28")


def test_planner_semantics_do_not_expose_runtime_resolution_state():
    from sentrix.domain.retrieval.query_conditions import condition_schema

    schema = condition_schema()["items"]["properties"]
    assert "state" not in schema and "source_text" in schema
