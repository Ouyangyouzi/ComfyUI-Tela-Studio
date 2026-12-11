"""Persistent Tela ABI worker.

The process keeps the H3 engine loaded between jobs. The parent sends one JSON
line per request and waits for a response file, so progress polling and
timeouts stay in the parent.
"""

from __future__ import annotations

import json
import os
import sys
import traceback
from pathlib import Path

import abi_worker as core

_engine = None
_engine_bin = None


def _close_engine() -> None:
    global _engine, _engine_bin
    if _engine is not None:
        try:
            _engine.close()
        finally:
            _engine = None
            _engine_bin = None


def _respond(request: dict, ok: bool, error: str = "") -> None:
    target = Path(request["response"])
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(target.suffix + ".tmp")
    temporary.write_text(
        json.dumps({"ok": ok, "error": error}, ensure_ascii=False),
        encoding="utf-8",
    )
    os.replace(temporary, target)


def _ensure_engine(config: dict) -> str:
    global _engine, _engine_bin
    bin_dir = str(config["bin"])
    if _engine is None or _engine_bin != bin_dir:
        _close_engine()
        _engine = core.Engine(bin_dir)
        _engine.check_sizes()
        _engine_bin = bin_dir
    return _engine.configure(
        config["options"],
        config.get("progress"),
        int(config.get("steps") or 0),
    )


def _render(request: dict) -> None:
    config = json.loads(Path(request["config"]).read_text(encoding="utf-8"))
    out_dir = Path(config["out"])
    out_dir.mkdir(parents=True, exist_ok=True)
    report = {"ok": False, "error": "", "engine": "", "worker_pid": os.getpid()}
    try:
        report["engine"] = _ensure_engine(config)
        print(
            f"[tela-studio] engine={report['engine']} "
            f"size={config['width']}x{config['height']} frames={config['frames']}",
            flush=True,
        )
        keep: list = []
        inputs = core.build_inputs(_engine, config, keep)
        outputs = _engine.render(inputs)
        spec = _engine.spec()
        report.update(core._write_outputs(outputs, spec, str(out_dir)))
        report["timings"] = {
            "encode_ms": outputs.encode_ms,
            "pack_ms": outputs.pack_ms,
            "sample_ms": outputs.sample_ms,
            "decode_ms": outputs.decode_ms,
            "restore_ms": outputs.restore_ms,
            "steps": int(outputs.steps),
            "peak_bytes": int(outputs.peak_bytes),
            "cache_hit": bool(outputs.is_cache_hit),
        }
        report["ok"] = True
    except BaseException as error:
        report["error"] = "".join(
            traceback.format_exception_only(type(error), error)
        ).strip()
        traceback.print_exc()
        _close_engine()
    finally:
        (out_dir / "report.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        _respond(request, bool(report["ok"]), report.get("error") or "")


def main() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            request = json.loads(line)
        except ValueError:
            continue
        operation = request.get("op")
        if operation == "render":
            _render(request)
        elif operation == "free":
            if _engine is not None:
                _engine.free_vram()
            _respond(request, True)
        elif operation == "ping":
            _respond(request, True)
        elif operation == "close":
            _close_engine()
            _respond(request, True)
            return 0
    _close_engine()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
