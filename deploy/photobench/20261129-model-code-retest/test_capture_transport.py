import importlib.util
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("capture", Path(__file__).with_name("capture_transport.py"))
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_native_parameters_preserve_task_content():
    original = {
        "messages": [{"role": "user", "content": "unchanged"}],
        "tools": [{"type": "function"}],
        "max_tokens": 4096,
        "temperature": 0,
        "id_slot": 4,
        "chat_template_kwargs": {"enable_thinking": True},
        "enable_thinking": True,
    }
    for provider in ("doubao", "qwen", "strata"):
        result = MODULE.native_body(original, provider)
        for key in ("messages", "tools", "max_tokens", "temperature"):
            assert result[key] == original[key]
        assert "id_slot" not in result
        assert result["stream"] is False
    assert MODULE.native_body(original, "doubao")["thinking"] == {"type": "disabled"}
    assert MODULE.native_body(original, "qwen")["enable_thinking"] is False
    assert MODULE.native_body(original, "strata")["chat_template_kwargs"] == {"enable_thinking": False}
    assert original["enable_thinking"] is True


def test_explicit_retest_sampling_preserves_schema_and_prompt(monkeypatch):
    monkeypatch.setenv("RETEST_TEMPERATURE", "0")
    monkeypatch.setenv("RETEST_TOP_P", "1")
    original = {
        "messages": [{"role": "user", "content": "same"}],
        "response_format": {"type": "json_schema"},
        "temperature": 0.7,
    }
    actual = MODULE.native_body(original, "doubao")
    assert actual["temperature"] == 0 and actual["top_p"] == 1
    assert (
        actual["messages"] == original["messages"]
        and actual["response_format"] == original["response_format"]
    )
    assert original["temperature"] == 0.7
