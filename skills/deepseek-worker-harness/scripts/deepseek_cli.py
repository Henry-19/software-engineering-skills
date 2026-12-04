#!/usr/bin/env python3
"""Deterministic CLI harness for delegating heavy/mechanical tasks to DeepSeek API.

Follows cli-anything-harness-architect contracts:
- Zero external dependencies (Python 3.11+ stdlib only) for instant startup.
- --json emits a single valid JSON object to stdout; diagnostics go to stderr.
- --dry-run validates inputs, estimates tokens, and exits without network calls.
- Static system prompts sit at index 0 to maximize DeepSeek Context Caching on Disk.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

API_URL = "https://api.deepseek.com/chat/completions"
DEFAULT_MODEL = "deepseek-chat"
SUPPORTED_MODELS = ("deepseek-chat", "deepseek-reasoner")

EXIT_OK = 0
EXIT_INVALID_ARGS = 2
EXIT_MISSING_AUTH = 3
EXIT_RUNTIME_ERROR = 4

# Static system prompts kept strictly constant at index 0 for DeepSeek disk cache hits.
SYSTEM_PROMPTS: dict[str, str] = {
    "digest": (
        "You are a precision technical summarizer. Compress the provided file, log, or diff "
        "into a concise json object with keys: "
        '"summary" (string, <= 5 sentences), '
        '"key_findings" (array of short strings, max 8 items), '
        '"errors_or_risks" (array of short strings, max 8 items), '
        '"action_items" (array of short strings, max 5 items). '
        "Return only valid json. Do not include markdown fences or extra prose."
    ),
    "draft": (
        "You are a senior software engineer drafting clean, minimal code or tests. "
        "Return a valid json object with keys: "
        '"language" (string), '
        '"code" (string, complete runnable snippet), '
        '"notes" (array of short strings, max 5 items). '
        "Return only valid json. Do not include markdown fences outside the json string."
    ),
    "review": (
        "You are a strict code reviewer hunting for bugs, null-safety issues, race conditions, "
        "security sinks, and edge cases. Ignore style nitpicks. "
        "Return a valid json object with keys: "
        '"verdict" ("approve" | "changes_requested"), '
        '"findings" (array of objects with "severity": "high"|"medium"|"low", "location": string, '
        '"issue": string, "fix": string; max 10 items), '
        '"summary" (string, <= 3 sentences). '
        "Return only valid json."
    ),
    "ask": (
        "You are a concise technical assistant. Answer the request directly and accurately. "
        "Return a valid json object with keys: "
        '"answer" (string), '
        '"key_points" (array of short strings, max 6 items), '
        '"caveats" (array of short strings, max 3 items). '
        "Return only valid json."
    ),
}


def resolve_api_key() -> str | None:
    """Resolve DEEPSEEK_API_KEY from env, local .env files, or Windows User registry."""
    key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if key:
        return key

    for env_name in (".env", ".env.local"):
        env_path = Path.cwd() / env_name
        if env_path.is_file():
            try:
                for raw_line in env_path.read_text(encoding="utf-8").splitlines():
                    line = raw_line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    k, v = line.split("=", 1)
                    if k.strip() == "DEEPSEEK_API_KEY":
                        cleaned = v.strip().strip('"').strip("'")
                        if cleaned:
                            return cleaned
            except OSError:
                pass

    if sys.platform == "win32":
        try:
            import winreg  # noqa: PLC0415

            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment") as reg_key:
                val, _ = winreg.QueryValueEx(reg_key, "DEEPSEEK_API_KEY")
                if isinstance(val, str) and val.strip():
                    return val.strip()
        except OSError:
            pass

    return None


def emit_json(payload: dict[str, Any], exit_code: int) -> int:
    """Write single JSON envelope to stdout and return exit code."""
    sys.stdout.write(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    return exit_code


def error_envelope(
    command: str,
    code: str,
    message: str,
    remediation: str,
    elapsed_ms: int = 0,
) -> dict[str, Any]:
    return {
        "ok": False,
        "command": command,
        "error": {
            "code": code,
            "message": message,
            "remediation": remediation,
        },
        "elapsed_ms": elapsed_ms,
    }


def read_input_text(
    file_path: str | None,
    use_stdin: bool,
    max_chars: int,
) -> tuple[str, list[str]]:
    """Read input from --file or --stdin with deterministic truncation."""
    warnings: list[str] = []
    text = ""

    if file_path:
        path = Path(file_path).resolve()
        if not path.is_file():
            raise FileNotFoundError(f"Input file not found: {file_path}")
        text = path.read_text(encoding="utf-8", errors="replace")
    elif use_stdin:
        text = sys.stdin.read()

    if len(text) > max_chars:
        head_len = max_chars // 2
        tail_len = max_chars - head_len
        omitted = len(text) - max_chars
        text = (
            text[:head_len]
            + f"\n\n... [TRUNCATED {omitted} CHARS BY HARNESS] ...\n\n"
            + text[-tail_len:]
        )
        warnings.append(
            f"Input exceeded max_input_chars={max_chars}; truncated {omitted} middle chars."
        )

    return text, warnings


def strip_json_fences(raw: str) -> str:
    """Strip optional markdown code fences if a model wraps JSON."""
    cleaned = raw.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        cleaned = "\n".join(lines).strip()
    return cleaned


def call_deepseek(
    api_key: str,
    model: str,
    system_prompt: str,
    user_prompt: str,
    max_tokens: int,
    timeout: int,
) -> dict[str, Any]:
    """Call DeepSeek Chat Completions API using stdlib urllib."""
    body: dict[str, Any] = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "max_tokens": max_tokens,
    }
    if model == "deepseek-chat":
        body["response_format"] = {"type": "json_object"}
        body["temperature"] = 0.2

    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
    )

    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def build_user_prompt(command: str, args: argparse.Namespace, content: str) -> str:
    """Construct user prompt for each worker subcommand."""
    if command == "digest":
        focus = f"Focus: {args.focus}\n\n" if args.focus else ""
        return f"{focus}Source content:\n{content}"
    if command == "draft":
        ctx = f"\n\nReference context:\n{content}" if content else ""
        return f"Task: {args.task}{ctx}"
    if command == "review":
        focus = f"Focus: {args.focus}\n\n" if args.focus else ""
        return f"{focus}Code/Diff to review:\n{content}"
    if command == "ask":
        ctx = f"\n\nAttached context:\n{content}" if content else ""
        return f"Question: {args.prompt}{ctx}"
    raise ValueError(f"Unsupported command: {command}")


def run_worker_command(command: str, args: argparse.Namespace) -> int:
    start = time.monotonic()

    if args.model not in SUPPORTED_MODELS:
        return emit_json(
            error_envelope(
                command,
                "INVALID_MODEL",
                f"Unsupported model '{args.model}'. Choose from: {', '.join(SUPPORTED_MODELS)}.",
                f"Pass --model {DEFAULT_MODEL}",
                int((time.monotonic() - start) * 1000),
            ),
            EXIT_INVALID_ARGS,
        )

    if command in ("digest", "review") and not args.file and not args.stdin:
        return emit_json(
            error_envelope(
                command,
                "MISSING_INPUT",
                f"Command '{command}' requires --file <path> or --stdin.",
                f"Pass --file path/to/file or pipe input with --stdin",
                int((time.monotonic() - start) * 1000),
            ),
            EXIT_INVALID_ARGS,
        )

    try:
        content, warnings = read_input_text(
            getattr(args, "file", None),
            getattr(args, "stdin", False),
            args.max_input_chars,
        )
    except FileNotFoundError as exc:
        return emit_json(
            error_envelope(
                command,
                "FILE_NOT_FOUND",
                str(exc),
                "Verify the --file path exists.",
                int((time.monotonic() - start) * 1000),
            ),
            EXIT_INVALID_ARGS,
        )

    user_prompt = build_user_prompt(command, args, content)
    system_prompt = SYSTEM_PROMPTS[command]
    est_input_tokens = (len(system_prompt) + len(user_prompt)) // 4
    api_key = resolve_api_key()

    if args.dry_run:
        elapsed = int((time.monotonic() - start) * 1000)
        return emit_json(
            {
                "ok": True,
                "command": command,
                "dry_run": True,
                "data": {
                    "model": args.model,
                    "api_key_present": bool(api_key),
                    "estimated_input_tokens": est_input_tokens,
                    "max_output_tokens": args.max_tokens,
                    "input_chars": len(user_prompt),
                },
                "warnings": warnings,
                "elapsed_ms": elapsed,
            },
            EXIT_OK,
        )

    if not api_key:
        return emit_json(
            error_envelope(
                command,
                "MISSING_API_KEY",
                "DEEPSEEK_API_KEY is not set in environment, .env, or Windows User registry.",
                'Set it via PowerShell: [Environment]::SetEnvironmentVariable("DEEPSEEK_API_KEY", "sk-...", "User")',
                int((time.monotonic() - start) * 1000),
            ),
            EXIT_MISSING_AUTH,
        )

    timeout = args.timeout or (120 if args.model == "deepseek-reasoner" else 60)

    try:
        raw_resp = call_deepseek(
            api_key=api_key,
            model=args.model,
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            max_tokens=args.max_tokens,
            timeout=timeout,
        )
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:400]
        return emit_json(
            error_envelope(
                command,
                f"HTTP_{exc.code}",
                f"DeepSeek API returned HTTP {exc.code}: {detail}",
                "Check DEEPSEEK_API_KEY validity, account balance, or request parameters.",
                int((time.monotonic() - start) * 1000),
            ),
            EXIT_RUNTIME_ERROR,
        )
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return emit_json(
            error_envelope(
                command,
                "NETWORK_ERROR",
                f"Failed to reach DeepSeek API: {exc}",
                "Check network connectivity or increase --timeout.",
                int((time.monotonic() - start) * 1000),
            ),
            EXIT_RUNTIME_ERROR,
        )

    choice = (raw_resp.get("choices") or [{}])[0]
    message = choice.get("message") or {}
    raw_content = message.get("content") or ""
    reasoning_content = message.get("reasoning_content")
    usage = raw_resp.get("usage") or {}

    parsed_result: Any
    cleaned = strip_json_fences(raw_content)
    if not cleaned.strip():
        warnings.append("DeepSeek returned blank content; verify prompt or increase --max-tokens.")
        parsed_result = {"raw": raw_content}
    else:
        try:
            parsed_result = json.loads(cleaned)
        except json.JSONDecodeError:
            warnings.append("Model output was not strict JSON; wrapped under 'raw'.")
            parsed_result = {"raw": raw_content}

    if command == "draft" and getattr(args, "out", None):
        out_path = Path(args.out)
        code_text = parsed_result.get("code") if isinstance(parsed_result, dict) else None
        if isinstance(code_text, str) and code_text.strip():
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(code_text + "\n", encoding="utf-8")
            parsed_result["written_to"] = str(out_path)
        else:
            warnings.append("--out specified, but no 'code' field was produced.")

    data_payload: dict[str, Any] = {
        "model": raw_resp.get("model", args.model),
        "result": parsed_result,
        "usage": {
            "prompt_tokens": usage.get("prompt_tokens", 0),
            "prompt_cache_hit_tokens": usage.get("prompt_cache_hit_tokens", 0),
            "prompt_cache_miss_tokens": usage.get("prompt_cache_miss_tokens", 0),
            "completion_tokens": usage.get("completion_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0),
        },
    }
    if reasoning_content:
        data_payload["reasoning_chars"] = len(reasoning_content)

    return emit_json(
        {
            "ok": True,
            "command": command,
            "data": data_payload,
            "warnings": warnings,
            "elapsed_ms": int((time.monotonic() - start) * 1000),
        },
        EXIT_OK,
    )


def run_models_command() -> int:
    return emit_json(
        {
            "ok": True,
            "command": "models",
            "data": {
                "api_key_present": bool(resolve_api_key()),
                "models": [
                    {
                        "id": "deepseek-chat",
                        "role": "Fast worker for digest, draft, translation, and standard code review",
                        "json_mode": True,
                    },
                    {
                        "id": "deepseek-reasoner",
                        "role": "Deep reasoning worker for complex root-cause analysis and tricky logic review",
                        "json_mode": False,
                    },
                ],
            },
            "warnings": [],
            "elapsed_ms": 0,
        },
        EXIT_OK,
    )


def add_common_flags(parser: argparse.ArgumentParser, default_max_tokens: int) -> None:
    parser.add_argument("--model", default=DEFAULT_MODEL, help="DeepSeek model ID")
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=default_max_tokens,
        help="Maximum completion tokens",
    )
    parser.add_argument(
        "--max-input-chars",
        type=int,
        default=60000,
        help="Maximum input characters before middle truncation",
    )
    parser.add_argument("--timeout", type=int, default=0, help="HTTP timeout in seconds")
    parser.add_argument("--dry-run", action="store_true", help="Validate without calling API")
    parser.add_argument(
        "--json",
        action="store_true",
        default=True,
        help="Emit single JSON envelope to stdout (always enabled)",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="deepseek-cli",
        description="Delegate heavy summarization, drafting, and preliminary review to DeepSeek.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_digest = sub.add_parser("digest", help="Compress a large file, log, or diff into JSON")
    p_digest.add_argument("--file", help="Path to input file")
    p_digest.add_argument("--stdin", action="store_true", help="Read input from stdin")
    p_digest.add_argument("--focus", help="Specific question or aspect to focus on")
    add_common_flags(p_digest, default_max_tokens=1024)

    p_draft = sub.add_parser("draft", help="Draft boilerplate code, tests, or docs")
    p_draft.add_argument("--task", required=True, help="Drafting instruction")
    p_draft.add_argument("--file", help="Optional reference file")
    p_draft.add_argument("--stdin", action="store_true", help="Read reference from stdin")
    p_draft.add_argument("--out", help="Optional output file path to write drafted code")
    add_common_flags(p_draft, default_max_tokens=2048)

    p_review = sub.add_parser("review", help="Preliminary bug and security review")
    p_review.add_argument("--file", help="Path to code or diff file")
    p_review.add_argument("--stdin", action="store_true", help="Read code/diff from stdin")
    p_review.add_argument("--focus", help="Review focus area")
    add_common_flags(p_review, default_max_tokens=1536)

    p_ask = sub.add_parser("ask", help="Standalone bounded Q&A outside main context")
    p_ask.add_argument("--prompt", required=True, help="Question or instruction")
    p_ask.add_argument("--file", help="Optional reference file")
    p_ask.add_argument("--stdin", action="store_true", help="Read reference from stdin")
    add_common_flags(p_ask, default_max_tokens=1024)

    p_models = sub.add_parser("models", help="List supported DeepSeek worker models and auth status")
    p_models.add_argument("--json", action="store_true", default=True, help="JSON output")

    return parser


def main() -> int:
    parser = build_parser()
    try:
        args = parser.parse_args()
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else EXIT_INVALID_ARGS

    if args.command == "models":
        return run_models_command()
    return run_worker_command(args.command, args)


if __name__ == "__main__":
    sys.exit(main())
