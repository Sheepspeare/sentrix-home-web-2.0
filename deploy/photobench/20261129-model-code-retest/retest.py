"""Prepare isolated reuse-album code/model tests; first stage stops at sixteen QA."""

from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import os
import shutil
import socket
import sqlite3
import subprocess
import sys
import threading
import time
from pathlib import Path

B = Path("/home/realmagic/xy/benchmarks/atm-bench/experiments")
ROOT = B / "model-code-retest-20261129"
PYTHON = "/home/realmagic/xy/releases/psh-b2030e1-100-20261117/.venv/bin/python"
FROZEN = B / "qwen38-flash-20261124/snapshots/atm-flash-no-thinking-final-20261126-v1"
ORIGINAL_DATA = "/var/tmp/sentrix-qwen38-flash-20261124/product-data"
SCOPE = "PhotoBench-20261124-221506-2026.11.17-atm-sources-addresses-qwen3.8-flash"
EVAL = B / "flash-dual-baseline-20261126/release/apps/photobench/src"
UNIT_PREFIX = "sentrix-retest-20261129-"
QA_CONCURRENCY = 2
CHAT_TIMEOUT = 120
HTTP_TIMEOUT = 180
SNAPSHOT_FILE = "snapshot16.json"
MIN_FREE_GIB = 10
MODELS = {
    "doubao": ("doubao-seed-2.1-lite", "http://127.0.0.1:18107/v1", "doubao"),
    "plus": ("qwen3.7-plus", "http://127.0.0.1:18108/v1", "qwen"),
}
CODES = {
    "last-week": (8305, 8310, B / "flash-doubao-code-flash-memory-direct-20261126/release"),
    "this-week-original": (8297, 8311, B / "flash-dual-baseline-20261126/release"),
}


def save(path, value):
    path = Path(path)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2))
    tmp.replace(path)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def support():
    sys.path.insert(0, str(B / "planner-account8-retry-20261127"))
    import representative_qa

    return representative_qa


def active(data):
    with sqlite3.connect((data / "sentrix.db").as_uri() + "?mode=ro", uri=True) as db:
        return db.execute(
            "select count(*) from agent_turns where status in ('pending','running')"
        ).fetchone()[0]


def prepare(frozen_snapshot=None):
    assert not (ROOT / "intent.json").exists(), "Inspect existing preparation; never replay"
    assert (B / "flash-sealed-20261129/receipt.json").exists()
    assert shutil.disk_usage(ROOT).free > MIN_FREE_GIB * 1024**3
    op = support()
    baseline = json.loads((B / "representative83-priority-20261127/intent.json").read_text())
    old = baseline["groups"][0]
    snapshot = json.loads(Path(old["previous_states"][0]["path"]).read_text())["qa_snapshot"]
    excluded = {
        "atm-230bf920-cc9f-46c9-a77a-f0ce976e5bb7",
        "atm-8f1df1d0-aae9-447d-a18d-b12ad401d7d5",
    }
    ids = [q for q in baseline["representative_ids"] if q not in excluded][:16]
    rows = {r["qa_id"]: r for r in snapshot["rows"]}
    snapshot = copy.deepcopy(snapshot)
    snapshot["rows"] = [rows[q] for q in ids]
    if frozen_snapshot is not None:
        snapshot = copy.deepcopy(frozen_snapshot)
        ids = [row["qa_id"] for row in snapshot["rows"]]
    assert len(ids) == len(set(ids)) == 16
    from photobench.domain.datasets.qa_taxonomy import qa_fingerprint

    snapshot["definition_sha256"] = qa_fingerprint(snapshot["rows"])
    snapshot["count"] = len(ids)
    save(ROOT / "snapshot16.json", snapshot)
    plan = {
        "at": time.time(),
        "stage": "first16",
        "scope_id": SCOPE,
        "ids": ids,
        "context_tokens": 131072,
        "budget": {"model": 100, "tool": 600},
        "qa_concurrency": QA_CONCURRENCY,
        "chat_timeout_s": CHAT_TIMEOUT,
        "model_http_timeout_s": HTTP_TIMEOUT,
        "judge_concurrency": 2,
        "album": str(FROZEN),
        "album_db_sha256": sha(FROZEN / "sentrix.db"),
        "models": MODELS,
        "code_groups": {},
        "cloud_flash_reuse_only": True,
        "automatic_expand83": False,
        "excluded_known_over128k_ids": sorted(excluded),
    }
    for name, (reference, port, release) in CODES.items():
        with socket.socket() as s:
            assert s.connect_ex(("127.0.0.1", port)) != 0
        pid, words, env = op.process_environment(reference)
        api_source = release / "apps/api/src"
        plan["code_groups"][name] = {
            "reference_port": reference,
            "reference_pid": pid,
            "port": port,
            "release": str(release),
            "source": str(api_source),
            "revision": json.loads((release / "build-info.json").read_text())["revision"],
            "source_sha256": {
                str(p.relative_to(api_source)): sha(p) for p in sorted(api_source.rglob("*.py"))
            },
        }
    save(ROOT / "intent.json", plan)
    # A frozen SQLite backup for each code; media files stay shared. No import or embedding.
    clone_op = load("retest_clone", ROOT / "prepare_album.py")
    clone_op.SCOPE = SCOPE
    for name in CODES:
        folder = ROOT / name
        folder.mkdir()
        data = folder / "data"
        data.mkdir()
        for sub in ("media", "previews", "video-jobs", "geo"):
            if (FROZEN / sub).exists():
                (data / sub).symlink_to(FROZEN / sub, target_is_directory=True)
        with sqlite3.connect((FROZEN / "sentrix.db").as_uri() + "?mode=ro", uri=True) as original:
            expected = clone_op.fingerprints(original)
            with sqlite3.connect(data / "sentrix.db") as target:
                original.backup(target)
                assert clone_op.fingerprints(target) == expected
                target.execute(
                    "update assets set path=? || substr(path,?)", (str(data), len(ORIGINAL_DATA) + 1)
                )
                target.commit()
                assert all(Path(r[0]).is_file() for r in target.execute("select path from assets"))
                assert target.execute("pragma quick_check").fetchone()[0] == "ok"
        assert active(data) == 0
        # Same saved vectors; rebuild only the local search index without calling a model.
        clone_op.build_cache(data)
        save(
            folder / "album-receipt.json",
            {
                "memory_before_path_mapping": expected,
                "source_db_sha256": plan["album_db_sha256"],
                "new_embeddings": 0,
                "new_imports": 0,
                "shared_media": str(FROZEN),
                "data": str(data),
            },
        )
    save(ROOT / "prepared.json", {"status": "completed", "at": time.time(), "groups": list(CODES)})


def configure(name, model_key, attempt=None):
    op = support()
    plan = json.loads((ROOT / "intent.json").read_text())
    group = plan["code_groups"][name]
    folder = ROOT / name
    data = folder / "data"
    assert active(data) == 0
    model, url, provider = MODELS[model_key]
    _, _, env = op.process_environment(group["reference_port"])
    for k in list(env):
        if k.startswith("FLASH_") or k in {"SENTRIX_LLM_CONFIG", "QWEN_API_KEY"}:
            env.pop(k, None)
    env.update(
        PYTHONPATH=str(ROOT / "transport"),
        SENTRIX_LLM_PROFILE="local",
        SENTRIX_DATA_DIR=str(data),
        SENTRIX_API_PORT=str(group["port"]),
        SENTRIX_VLM_BASE_URL=url,
        SENTRIX_VLM_MODEL=model,
        SENTRIX_VLM_CONTEXT_TOKENS="131072",
        SENTRIX_VLM_REASONING_CONTEXT_TOKENS="131072",
        SENTRIX_AGENT_TURN_MAX_WORKERS=str(QA_CONCURRENCY),
        SENTRIX_CHAT_TIMEOUT_S=str(CHAT_TIMEOUT),
        SENTRIX_VLM_TIMEOUT_S=str(HTTP_TIMEOUT),
        SENTRIX_REASONING_MAX_MODEL_CALLS="100",
        SENTRIX_REASONING_MAX_TOOL_CALLS="600",
        SENTRIX_REASONING_MAX_SEARCH_CALLS="100",
        SENTRIX_REASONING_MAX_OTHER_TOOL_CALLS="500",
        RETEST_MODEL_URL=url,
        RETEST_PROVIDER=provider,
        RETEST_HTTP_DIR=str(folder / (attempt or model_key) / "agent-http/raw"),
    )
    for key in ("RETEST_TEMPERATURE", "RETEST_TOP_P"):
        if key in os.environ:
            env[key] = os.environ[key]
    envfile = folder / "api.env"
    envfile.write_text("".join(k + "=" + json.dumps(str(v)) + "\n" for k, v in sorted(env.items())))
    envfile.chmod(0o600)
    unit_name = UNIT_PREFIX + name + ".service"
    unit = Path.home() / ".config/systemd/user" / unit_name
    unit.write_text(
        f"[Unit]\nDescription=Isolated code/model retest {name}\n[Service]\n"
        f"WorkingDirectory={group['release']}\nEnvironmentFile={envfile}\n"
        f"ExecStart={PYTHON} -m uvicorn --factory sentrix.main:create_app --host 127.0.0.1 "
        f"--port {group['port']} --app-dir {group['source']}\nRestart=no\n"
        f"StandardOutput=append:{folder}/api.log\nStandardError=append:{folder}/api.log\n"
    )
    unit.chmod(0o600)
    subprocess.run(["systemctl", "--user", "daemon-reload"], check=True)
    subprocess.run(["systemctl", "--user", "restart", unit_name], check=True)
    for _ in range(90):
        try:
            d = op.get(group["port"], "diagnostics")["runtime_configuration"]
            assert d["vlm_context_tokens"] == 131072 and d["agent_turn_workers"] == QA_CONCURRENCY
            assert d["reasoning_max_model_calls"] == 100 and d["reasoning_max_tool_calls"] == 600
            assert d["vlm_base_url"].rstrip("/") == url
            save(
                folder / (attempt or model_key) / "effective.json",
                {
                    "at": time.time(),
                    "runtime": {
                        k: d[k]
                        for k in (
                            "vlm_context_tokens",
                            "vlm_reasoning_context_tokens",
                            "vlm_base_url",
                            "agent_turn_workers",
                            "reasoning_max_model_calls",
                            "reasoning_max_tool_calls",
                        )
                    },
                    "model": model,
                    "code_revision": group["revision"],
                    "unit": unit_name,
                },
            )
            return group, unit_name
        except (OSError, KeyError, AssertionError):
            time.sleep(2)
    raise RuntimeError("Isolated product startup/effective configuration not verified")


def run_group(name, model_key, attempt=None):
    from photobench.application.run_execution.service import RunRequest
    from photobench.bootstrap.container import Container
    from photobench.config import Settings
    from photobench.domain.runtime.ports import RunRuntimeSnapshot

    op = support()
    folder = ROOT / name / (attempt or model_key)
    folder.mkdir()
    group, unit = configure(name, model_key, attempt)
    # Run only the frozen missing definitions; the album is already prepared.
    snapshot = json.loads((ROOT / SNAPSHOT_FILE).read_text())
    cfg = folder / "config"
    shutil.copytree(B / "flash-dual-baseline-20261126/large/config", cfg)
    model, url, provider = MODELS[model_key]
    runtime = json.loads((cfg / "runtime_connection.json").read_text())
    runtime.update(
        sentrix_url=f"http://127.0.0.1:{group['port']}",
        model_base_url=url,
        endpoint_model=model,
        product_build_revision=group["revision"],
    )
    runtime["product_settings"].update(
        vlm_context_tokens=131072,
        vlm_reasoning_context_tokens=131072,
        agent_turn_workers=QA_CONCURRENCY,
        chat_timeout_s=CHAT_TIMEOUT,
        vlm_timeout_s=HTTP_TIMEOUT,
        reasoning_max_model_calls=100,
        reasoning_max_tool_calls=600,
    )
    # Both versions enforce the shared model-call budget. The older product has
    # no reasoning_max_steps setting; this field came from the newer evaluator.
    actual = op.get(group["port"], "diagnostics")["runtime_configuration"]
    assert actual["reasoning_max_model_calls"] == 100
    if "reasoning_max_steps" not in actual:
        runtime["product_settings"].pop("reasoning_max_steps", None)
    save(cfg / "runtime_connection.json", runtime)
    _, _, eval_env = op.process_environment(8877)
    settings = Settings(
        config_root=cfg,
        results_root=folder / "results",
        data_root=Path(eval_env["PHOTOBENCH_DATA_ROOT"]),
        sentrix_repo_root=Path(group["release"]),
        sentrix_api_url=runtime["sentrix_url"],
        qa_concurrency=QA_CONCURRENCY,
        sentrix_service_unit=unit,
        sentrix_start_command="systemctl --user start " + unit,
        sentrix_pid_file=folder / "api.pid.json",
    )
    container = Container.build(settings)
    run = "code-model-" + name + "-" + model_key + "-" + str(int(time.time()))
    reference = op.get(
        8877, "runs/20261126-025319-2026.11.17-atm-sources-addresses-big_model-f6ebb1?include_history=false"
    )
    request = RunRequest(
        album_id=reference["album_id"],
        qa_set=reference["qa_set"],
        model_profile=reference["model_profile"],
        endpoint_model=model,
        sentrix_url=runtime["sentrix_url"],
        model_base_url=url,
        run_id=run,
        mode="reuse",
        scope_id=SCOPE,
        frozen_qa_snapshot=snapshot,
        qa_concurrency=QA_CONCURRENCY,
        reasoning=True,
        graph_enabled=True,
        defer_scoring=True,
        turn_timeout=3660,
        runtime_snapshot=RunRuntimeSnapshot(json.dumps(runtime), container.build_revision),
    )
    save(
        folder / "started.json",
        {
            "run_id": run,
            "at": time.time(),
            "count": len(snapshot["rows"]),
            "qa_ids": [r["qa_id"] for r in snapshot["rows"]],
        },
    )
    execution = container.run_execution(request)
    diagnostics = execution.client.diagnostics
    execution.client.diagnostics = lambda **kw: diagnostics(timeout=60)
    result = execution.execute(request)
    state = container.run_store.load_state(run)
    save(
        folder / "qa-terminal.json",
        {
            "status": result["status"],
            "count": len(state["items"]),
            "fatal_error": result.get("fatal_error"),
            "at": time.time(),
        },
    )
    assert result["status"] in {"completed", "completed_with_errors"}, result.get("fatal_error")
    score(name, model_key, state, attempt)


def score(name, model_key, state, attempt=None):
    from photobench.application.run_execution.judge import JudgeRunner
    from photobench.infrastructure.http.client import HttpxJsonClient

    output = ROOT / name / (attempt or model_key) / "judge"
    output.mkdir()
    previous = json.loads((B / "representative83-priority-20261127/intent.json").read_text())
    protocol = json.loads((B / "representative83-priority-20261127/protocol.json").read_text())
    protocol.update(
        url=MODELS["doubao"][1],
        model=MODELS["doubao"][0],
        provider_id="doubao-retest-native-v2",
        comparison_label="Doubao same-judge recheck; retained separately from Flash scores",
    )
    save(output / "protocol.json", protocol)
    source = {
        "run_id": state["run_id"],
        "qa_snapshot": state["qa_snapshot"],
        "items": [v for v in state["items"] if v.get("execution_status") == "completed"],
    }
    save(output / "input.json", source)
    # Separate scoring process capture, because it always uses Doubao even for Plus answers.
    os.environ.update(
        RETEST_MODEL_URL=MODELS["doubao"][1],
        RETEST_PROVIDER="doubao",
        RETEST_HTTP_DIR=str(output / "http/raw"),
    )
    load("judge_capture", ROOT / "transport/capture_transport.py").install()
    scorer = load("retest_scorer", previous["scorer"])
    runner = JudgeRunner(
        http=HttpxJsonClient(),
        judge_url=protocol["url"],
        judge_model=protocol["model"],
        judge_api_key="",
        cancel=threading.Event(),
        evaluation_options=protocol["evaluation_options"],
    )
    result = scorer.score_saved(source, protocol, output, runner, concurrency=2)
    save(
        ROOT / name / (attempt or model_key) / "terminal.json",
        {
            "status": result["status"],
            "qa_count": len(state["items"]),
            "answered": len(source["items"]),
            "scoring": result,
            "at": time.time(),
        },
    )


def launch(name, model_key, attempt=None):
    folder = ROOT / name
    key = attempt or model_key
    record = folder / (key + "-launch.json")
    assert not record.exists(), "Existing launch; inspect instead of replay"
    env = os.environ.copy()
    env.pop("PHOTOBENCH_SPLIT_RESULTS", None)
    env["PYTHONPATH"] = str(EVAL)
    log = (folder / (key + "-worker.log")).open("x")
    command = [PYTHON, __file__, "worker", name, model_key]
    if attempt:
        command += ["--attempt", attempt]
    child = subprocess.Popen(command, env=env, stdout=log, stderr=log, start_new_session=True)
    save(record, {"pid": child.pid, "at": time.time()})
    return child


def main():
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=["prepare", "worker", "launch"])
    p.add_argument("group", nargs="?")
    p.add_argument("model", nargs="?", choices=list(MODELS))
    p.add_argument("--attempt")
    a = p.parse_args()
    if a.action == "prepare":
        prepare()
    elif a.action == "worker":
        try:
            run_group(a.group, a.model, a.attempt)
        except Exception as error:
            folder = ROOT / a.group / (a.attempt or a.model)
            folder.mkdir(exist_ok=True)
            save(
                folder / "failure.json",
                {"type": type(error).__name__, "error": str(error), "at": time.time()},
            )
            raise
    else:
        child = launch(a.group, a.model, a.attempt)
        print(json.dumps({"pid": child.pid}))


if __name__ == "__main__":
    main()
