# Eval Cases — mcp-server-authoring

1. **Scenario:** Python `FastMCP` stdio server prints `"Server starting..."` via `print()`.
   - **RED:** Client fails to parse JSON-RPC handshake on `stdout`.
   - **GREEN:** Logs routed to `sys.stderr`, `tools/list` and `tools/call` return valid JSON-RPC frames with bounded payloads.
