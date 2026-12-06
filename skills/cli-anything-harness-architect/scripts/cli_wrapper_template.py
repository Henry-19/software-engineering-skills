"""Template for safe subprocess CLI wrappers emitting --json envelopes."""

import argparse
import json
import subprocess
import sys
import time


def emit(payload: dict, exit_code: int) -> None:
    print(json.dumps(payload, ensure_ascii=False))
    sys.exit(exit_code)


def run_tool(args: list[str], dry_run: bool = False) -> None:
    started = time.perf_counter()
    if dry_run:
        emit({"ok": True, "command": "run", "data": {"dry_run": True, "argv": args}, "warnings": [], "elapsed_ms": 0}, 0)
    try:
        proc = subprocess.run(args, shell=False, capture_output=True, text=True, check=False)
    except FileNotFoundError as exc:
        emit({"ok": False, "command": "run", "error": {"code": "MISSING_DEPENDENCY", "message": str(exc)}}, 3)
    elapsed = int((time.perf_counter() - started) * 1000)
    if proc.returncode != 0:
        emit({"ok": False, "command": "run", "error": {"code": "RUNTIME_ERROR", "message": proc.stderr.strip()}}, 4)
    emit({"ok": True, "command": "run", "data": {"stdout": proc.stdout.strip()}, "warnings": [], "elapsed_ms": elapsed}, 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("cmd", nargs="+")
    ns = parser.parse_args()
    run_tool(ns.cmd, dry_run=ns.dry_run)
