"""Send a synthetic image to the actual local endpoint; retain full evidence on 100."""

import base64
import hashlib
import json
import struct
import time
import urllib.request
import zlib
from pathlib import Path

ROOT = Path("/home/realmagic/xy/benchmarks/atm-bench/experiments/model-code-retest-20261129")


def chunk(kind, value):
    return struct.pack(">I", len(value)) + kind + value + struct.pack(">I", zlib.crc32(kind + value))


def main():
    folder = ROOT / "local-vision-probe"
    folder.mkdir()
    width = height = 224
    pixels = (b"\x00" + b"\xff\x00\x00" * 112 + b"\x00\x00\xff" * 112) * height
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(pixels))
        + chunk(b"IEND", b"")
    )
    (folder / "input.png").write_bytes(png)
    body = {
        "model": "qwen3.8-flash-next-iq3_xxs",
        "temperature": 0,
        "max_tokens": 128,
        "stream": False,
        "chat_template_kwargs": {"enable_thinking": False},
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            "Name the color of the LEFT half and RIGHT half of this image. "
                            "Reply LEFT=color RIGHT=color."
                        ),
                    },
                    {
                        "type": "image_url",
                        "image_url": {"url": "data:image/png;base64," + base64.b64encode(png).decode()},
                    },
                ],
            }
        ],
    }
    (folder / "request.json").write_text(json.dumps(body))
    start = time.time()
    request = urllib.request.Request(
        "http://192.168.1.119:8081/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=600) as response:
        raw = response.read()
        (folder / "response.json").write_bytes(raw)
        result = json.loads(raw)
    message = result["choices"][0]["message"]
    content = message.get("content", "").lower()
    assert "red" in content and "blue" in content and content.index("red") < content.index("blue")
    assert not message.get("reasoning_content")
    terminal = {
        "status": "completed",
        "at": time.time(),
        "elapsed_s": time.time() - start,
        "image_sha256": hashlib.sha256(png).hexdigest(),
        "response_sha256": hashlib.sha256(raw).hexdigest(),
        "response_id": result.get("id"),
        "usage": result.get("usage"),
        "actual_image_input": True,
        "left_red_right_blue": True,
        "thinking": False,
    }
    (folder / "terminal.json").write_text(json.dumps(terminal, indent=2))
    print(json.dumps(terminal))


if __name__ == "__main__":
    main()
