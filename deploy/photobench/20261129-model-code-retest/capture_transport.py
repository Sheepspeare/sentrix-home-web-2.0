"""Capture model HTTP at an isolated benchmark boundary, without credentials."""

import gzip
import hashlib
import json
import os
import threading
import time
import uuid
from pathlib import Path
from urllib.parse import urlsplit

import httpx

_LOCK = threading.Lock()


def native_body(body, provider):
    result = dict(body)
    result.pop("id_slot", None)
    result.pop("chat_template_kwargs", None)
    result.pop("thinking", None)
    result.pop("enable_thinking", None)
    if provider == "doubao":
        result["thinking"] = {"type": "disabled"}
    elif provider == "qwen":
        result["enable_thinking"] = False
    else:
        result["chat_template_kwargs"] = {"enable_thinking": False}
    result["stream"] = False
    for field, variable in (("temperature", "RETEST_TEMPERATURE"), ("top_p", "RETEST_TOP_P")):
        if variable in os.environ:
            result[field] = float(os.environ[variable])
    return result


def install():
    endpoint = os.environ.get("RETEST_MODEL_URL")
    if not endpoint:
        return
    target = urlsplit(endpoint)
    provider = os.environ["RETEST_PROVIDER"]
    output = Path(os.environ["RETEST_HTTP_DIR"])
    output.mkdir(parents=True, exist_ok=True)
    original = httpx.Client.send

    def send(client, request, **kwargs):
        url = urlsplit(str(request.url))
        if url.netloc != target.netloc or not url.path.endswith("/chat/completions"):
            return original(client, request, **kwargs)
        body = native_body(json.loads(request.read()), provider)
        content = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode()
        headers = dict(request.headers)
        headers.pop("content-length", None)
        request = httpx.Request(
            request.method, request.url, headers=headers, content=content, extensions=request.extensions
        )
        record = {
            "id": uuid.uuid4().hex,
            "started_at": time.time(),
            "request": body,
            "request_sha256": hashlib.sha256(content).hexdigest(),
            "url": str(request.url),
        }
        try:
            response = original(client, request, **kwargs)
            response.read()
            record.update(
                http_status=response.status_code, response_sha256=hashlib.sha256(response.content).hexdigest()
            )
            try:
                record["response"] = response.json()
            except ValueError:
                record["response_text"] = response.text
            return response
        except Exception as error:
            record.update(error_type=type(error).__name__, error=str(error))
            raise
        finally:
            record["finished_at"] = time.time()
            with gzip.open(output / (record["id"] + ".json.gz"), "wt") as f:
                json.dump(record, f, ensure_ascii=False)
            metadata = {k: v for k, v in record.items() if k not in {"request", "response", "response_text"}}
            response_data = record.get("response", {})
            metadata.update(response_id=response_data.get("id"), usage=response_data.get("usage"))
            with _LOCK, (output.parent / "requests.jsonl").open("a") as f:
                f.write(json.dumps(metadata, ensure_ascii=False) + "\n")

    httpx.Client.send = send
