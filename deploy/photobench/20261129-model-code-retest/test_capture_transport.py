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
