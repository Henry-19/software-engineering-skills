---
name: mcp-server-authoring
description: >-
  Builds native Model Context Protocol (MCP) servers with typed tool/resource/prompt
  schemas, stdio/Streamable HTTP transport, and structured error envelopes. Use when
  creating, debugging, or hardening an MCP server.
license: MIT
---

# MCP Server Authoring

## Overview
Creates clean, agent-friendly MCP servers with strict input schemas, minimal token-efficient responses, and safe least-privilege tool boundaries.

## When to Use
- **Use when:** Authoring a new MCP server in TypeScript or Python, defining tool/resource schemas, or debugging MCP transport/errors.
- **NOT for:** Wrapping legacy GUI apps via local CLI flags alone (use `cli-anything-harness-architect`).

## Core Process
1. **Design Lean Tool Surfaces:** Expose fewer, composable tools with crisp JSON Schemas (`description`, required fields, enums) rather than 50 overlapping endpoints (see `references/eval-cases.md`).
2. **Transport Discipline:** For `stdio` servers, write **ONLY** MCP JSON-RPC frames to `stdout`; send all logs/diagnostics to `stderr`. Support Streamable HTTP for remote servers.
3. **Structured Error Envelopes:** Return actionable `isError: true` tool results (what failed + how to fix) instead of crashing the server process.
4. **Least-Privilege & Output Bounds:** Validate paths/URLs against allowlists and cap/paginate large responses to avoid blowing agent context.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Use `console.log()` for debug logs in a stdio MCP server." | Writing non-JSON-RPC text to `stdout` corrupts the MCP stdio stream immediately. |
| "Return the entire 5MB raw API response from the tool." | Unbounded tool payloads saturate the LLM context window; paginate or summarize. |

## Red Flags

- Any `print()` / `console.log()` writing to `stdout` in a `stdio` MCP server.
- Unbounded `shell=True` or arbitrary filesystem write tools without path allowlists.

## Verification

- [ ] MCP Inspector / protocol smoke test succeeds for `tools/list` and `tools/call` (`references/eval-cases.md`).
