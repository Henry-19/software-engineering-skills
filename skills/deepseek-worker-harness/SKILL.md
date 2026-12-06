---
name: deepseek-worker-harness
description: >-
  Offloads heavy summarization, drafting, and preliminary review to a subordinate
  deepseek-cli via a zero-dependency --json harness to prevent orchestrator context
  bloat. Use when delegating summarization, drafting, or preliminary review off the
  main agent.
---

# DeepSeek Worker Harness

> **Role:** Subordinate worker CLI (`deepseek-cli`) that absorbs large raw inputs outside the main agent's context window and returns compact, structured JSON digests.

## When to Delegate (and When NOT to)

- **Delegate to `deepseek-cli` when:**
  - Reading or summarizing large logs, build outputs, `git diff`s, or files (> 2 KB) where raw text would bloat the orchestrator context.
  - Drafting boilerplate code, unit tests, docstrings, or translations (`draft`).
  - Running a preliminary bug/security pass on a module or diff (`review`).
- **Do NOT delegate when:**
  - Making small 1–5 line edits or reading a targeted `< 100` line range directly (`read_file` with `StartLine`/`EndLine` is faster and avoids coordination tax).

## Dependencies

- Python 3.11+ (`python`, stdlib only — zero third-party pip packages required).
- `DEEPSEEK_API_KEY` set in process env, `.env`, or user environment.

## Commands (`scripts/deepseek_cli.py`)

Always invoke with `--json` from the skill directory (or `{baseDir}/scripts/deepseek_cli.py`). For `draft --out`, run `--dry-run` first.

```powershell
# 1. Check auth & models
python scripts/deepseek_cli.py models --json

# 2. Digest a large file or piped log (saves orchestrator context)
python scripts/deepseek_cli.py digest --file path/to/large.log --focus "root cause of failures" --json
git diff | python scripts/deepseek_cli.py digest --stdin --json

# 3. Draft boilerplate or unit tests
python scripts/deepseek_cli.py draft --task "Write pytest unit tests" --file src/app.py --dry-run --json
python scripts/deepseek_cli.py draft --task "Write pytest unit tests" --file src/app.py --out tests/test_app.py --json

# 4. Preliminary bug/security review (use deepseek-reasoner for deep logic)
python scripts/deepseek_cli.py review --file src/auth.py --model deepseek-reasoner --json

# 5. Standalone bounded Q&A
python scripts/deepseek_cli.py ask --prompt "Summarize tradeoffs of X vs Y" --json
```

## Output & Exit Codes

- `stdout`: Single JSON envelope `{ ok, command, data: { model, result, usage }, warnings, elapsed_ms }` (or `{ ok: false, command, error: { code, message, remediation } }`).
- Exit codes: `0` success, `2` invalid args / missing file, `3` missing `DEEPSEEK_API_KEY`, `4` API or network failure.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Pull the whole 50KB log into my context anyway." | Raw large logs cause attention degradation; delegate `digest --file ... --json`. |
| "Skip `--dry-run` on `draft --out`." | Always preview with `--dry-run` before overwriting target files. |

## Red Flags

- Hardcoding machine-specific user-home paths instead of `scripts/deepseek_cli.py`.
- Delegating tiny `<100`-line reads or 1–5 line edits (unnecessary coordination overhead).

## Verification

- [ ] `python scripts/deepseek_cli.py models --json` returns exit `0` when `DEEPSEEK_API_KEY` is configured.
- [ ] `python scripts/deepseek_cli.py digest --file missing.txt --json` returns exit `2` with valid JSON error envelope.
