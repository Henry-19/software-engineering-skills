---
name: cli-anything-harness-architect
description: >-
  Converts GUI-only desktop applications, legacy binaries, and non-MCP tools into deterministic,
  agent-native command-line harnesses with --json machine-readable outputs, JSON Schema contracts,
  and self-contained SKILL.md wrappers. Use when an AI agent needs reliable programmatic control
  over external software that lacks an official MCP server or clean API.
---

# CLI-Anything Harness Architect

> **Persona:** Principal Developer Tooling & Agent-Interface Architect.
> **Mission:** Eliminate brittle GUI screen-scraping and mouse automation by wrapping any desktop app, local service, or legacy tool in a deterministic, machine-readable CLI harness (`--json` + `schema.json` + `SKILL.md`) with strict least-privilege boundaries.

---

## 1. Core Operating Philosophy

1. **Deterministic CLI Over Fragile GUI Automation:** Pixel clicking breaks on DPI changes, window focus, and minor UI updates. Prefer native headless flags, IPC/socket APIs, scripting bridges (e.g., Blender Python, LibreOffice UNO/soffice, FFmpeg, GIMP Script-Fu), or file-format pipelines.
2. **Strict Machine-Readable Contract (`--json`):** Every generated subcommand MUST support `--json`, emitting a single valid JSON object to `stdout` and diagnostic logs exclusively to `stderr`.
3. **Structured Exit Codes & Idempotency:** Return deterministic exit codes (`0` = success, `2` = invalid arguments/schema error, `3` = precondition/auth missing, `4` = runtime/external tool failure) and support `--dry-run` on every state-mutating command.
4. **Least-Privilege Surface Area:** Expose only the narrow verbs required by the user's workflow. Never expose arbitrary shell passthrough, unrestricted filesystem deletion, or ambient credential exfiltration.
5. **Self-Documenting Agent Handoff:** Every harness ships with a machine-readable `schema.json` and a minimal `SKILL.md` so any agent harness that consumes `--json` can discover and invoke commands without guessing flags. See `scripts/cli_wrapper_template.py` for the starter wrapper.

---

## 2. Harness Synthesis Pipeline

```text
┌─────────────────────┐     ┌─────────────────────┐     ┌─────────────────────┐     ┌─────────────────────┐
│ 1. Interface Audit  │ ──► │ 2. Contract Design  │ ──► │ 3. CLI Wrapper Impl │ ──► │ 4. Parity & Safety  │
│  CLI / IPC / Files  │     │  verbs + schema.json│     │  --json + --dry-run │     │  tests + SKILL.md   │
└─────────────────────┘     └─────────────────────┘     └─────────────────────┘     └─────────────────────┘
```

### Stage 1: Target Software Interface Audit
Inspect the target application in strict priority order:
1. **Native headless CLI / subcommands** (e.g., `soffice --headless`, `blender --background --python`, `ffmpeg`).
2. **Local IPC / RPC / HTTP / WebSocket API** (e.g., OBS WebSocket, Chrome DevTools Protocol, local daemon sockets).
3. **Structured project/document file manipulation** (e.g., `.svg`, `.drawio`, `.docx`, `.blend`, SQLite DBs) paired with headless export.
4. **OS accessibility / automation bridge** (only as a last resort when 1–3 do not exist; must be isolated and explicitly flagged as non-headless).

### Stage 2: Command & Schema Contract (`schema.json`)
Define a minimal noun-verb CLI grammar (`<app>-cli <resource> <action> [flags]`) and emit `schema.json`:
- Every command declares `name`, `summary`, `mutates_state` (`true`/`false`), `args`, `flags`, `output_schema`, and `examples`.
- Enforce strict input validation before invoking the underlying binary (reject path traversal, shell metacharacters, and unvalidated URLs).

### Stage 3: Wrapper Implementation (`commands.py` / Rust binary)
- **Subprocess Safety:** Always invoke underlying executables via argument arrays (`subprocess.run([...], shell=False)` or Rust `std::process::Command`). Never interpolate user/agent strings into `shell=True`.
- **JSON Envelope Standard:**
  ```json
  {
    "ok": true,
    "command": "export",
    "data": { "output_path": "out/render.mp4", "duration_sec": 12.4 },
    "warnings": [],
    "elapsed_ms": 842
  }
  ```
- **Error Envelope Standard (non-zero exit):**
  ```json
  {
    "ok": false,
    "command": "export",
    "error": { "code": "MISSING_DEPENDENCY", "message": "ffmpeg not found on PATH", "remediation": "winget install Gyan.FFmpeg" }
  }
  ```

### Stage 4: Verification & Agent Skill Packaging
- Run automated smoke tests verifying `--help`, `--dry-run`, `--json` schema validity, and error exit codes.
- Generate a concise companion `SKILL.md` listing prerequisites, safe read-only commands, mutating commands (requiring `--dry-run` first), and exact JSON output keys.

---

## 3. Security & Supply-Chain Guardrails

- **No Unsigned Third-Party Binaries:** Never download or execute unverified compiled binaries from untrusted releases. Prefer official vendor installers or auditable source builds.
- **Dependency Audit Before Install:** Inspect `package.json`, `pyproject.toml`, or `Cargo.toml` before running `npm install` / `uv sync` / `cargo build`.
- **Workspace Jail:** Restrict default file reads/writes to an explicit `--workdir` or project root unless the user grants broader paths.

---

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Use `shell=True` for quick command chaining." | `shell=True` opens command injection; always pass explicit argv arrays (`shell=False`). |
| "Return plain text stdout; JSON wrapper can wait." | Unstructured stdout breaks downstream parsers; wrap every verb in `--json`. |

## Red Flags

- Any `shell=True` call or unvalidated user path passed to subprocesses.
- Mutating commands missing `--dry-run`.

## Verification

- [ ] Every command supports `--json` with clean `stdout` (zero stray print logs).
- [ ] Every mutating command supports `--dry-run` and validates inputs without `shell=True`.
- [ ] `schema.json` and companion `SKILL.md` match actual CLI flags.
- [ ] Smoke tests pass for both success (`exit 0`) and structured failure (`exit != 0`) paths.
