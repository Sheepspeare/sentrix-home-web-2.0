"""Start the installed local Q3 model once and check its benchmark protocol."""

import json
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path("/home/asus/xy/experiments/strata-retest-20261129")
CLI = "/home/asus/.local/bin/strata"
PROFILE = "/home/asus/ai/strata/xdg/strata/install/strata-iq3_xxs.json"
HOST = "192.168.1.119"
PORT = 8081


def save(name, value):
    (ROOT / (name + ".json")).write_text(json.dumps(value, ensure_ascii=False, indent=2))


def call(path, body=None):
    req = urllib.request.Request(
        f"http://{HOST}:{PORT}" + path,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=240) as r:
        return json.load(r)


def main():
    ROOT.mkdir(exist_ok=True)
    assert not (ROOT / "launch.json").exists(), "Attach to existing startup; never duplicate model loads"
    with socket.socket() as s:
        assert s.connect_ex((HOST, PORT)) != 0, "Existing listener requires identification"
    plan = subprocess.run(
        [
            CLI,
            "serve",
            "--profile",
            PROFILE,
            "--host",
            HOST,
            "--port",
            str(PORT),
            "--parallel",
            "1",
            "--plan",
            "--json",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    parsed = json.loads(plan.stdout)
    assert parsed["ok"] and parsed["plan"]["model_name"] == "qwen3.8-flash-next-iq3_xxs"
    save("plan", parsed)
    log = (ROOT / "serve.log").open("x")
    proc = subprocess.Popen(
        [
            CLI,
            "serve",
            "--profile",
            PROFILE,
            "--host",
            HOST,
            "--port",
            str(PORT),
            "--parallel",
            "1",
            "--ready-file",
            str(ROOT / "ready.json"),
        ],
        stdout=log,
        stderr=log,
        start_new_session=True,
    )
    save("launch", {"pid": proc.pid, "at": time.time(), "profile": PROFILE, "plan": "plan.json"})
    for _ in range(120):
        if proc.poll() is not None:
            raise RuntimeError("Strata startup exited: " + str(proc.returncode))
        try:
            models = call("/v1/models")
            break
        except OSError:
            time.sleep(5)
    else:
        raise TimeoutError("Strata not ready within 600 seconds")
    save("models", models)
    model = models["data"][0]["id"]
    base = {
        "model": model,
        "temperature": 0,
        "stream": False,
        "max_tokens": 256,
        "chat_template_kwargs": {"enable_thinking": False},
    }
    result = call(
        "/v1/chat/completions", dict(base, messages=[{"role": "user", "content": "Reply exactly OK."}])
    )
    save("text-probe", result)
    msg = result["choices"][0]["message"]
    assert msg.get("content") and not msg.get("reasoning_content"), "Nonthinking text not verified"
    tools = [
        {
            "type": "function",
            "function": {
                "name": "report",
                "description": "Report a test value",
                "parameters": {
                    "type": "object",
                    "properties": {"value": {"type": "string"}},
                    "required": ["value"],
                },
            },
        }
    ]
    result = call(
        "/v1/chat/completions",
        dict(
            base,
            messages=[{"role": "user", "content": "Call report with value OK. Do not answer in text."}],
            tools=tools,
        ),
    )
    save("tool-probe", result)
    assert result["choices"][0]["message"].get("tool_calls"), "Native tool calls not verified"
    save(
        "terminal",
        {
            "status": "completed",
            "at": time.time(),
            "model": model,
            "text_and_native_tools": True,
            "vision": "pending_actual_image_probe",
            "next": "Verify actual image input before representative QA",
        },
    )


if __name__ == "__main__":
    if "--status" in sys.argv:
        result = {"status": "starting", "at": time.time()}
        for key in ("launch", "terminal", "failure"):
            path = ROOT / (key + ".json")
            if path.exists():
                result[key] = json.loads(path.read_text())
                result["status"] = {"launch": "running", "terminal": "completed", "failure": "needs_review"}[
                    key
                ]
        print(json.dumps(result))
        raise SystemExit(0)
    try:
        main()
    except Exception as error:
        ROOT.mkdir(exist_ok=True)
        save("failure", {"type": type(error).__name__, "error": str(error), "at": time.time()})
        raise
