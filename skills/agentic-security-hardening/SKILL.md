---
name: agentic-security-hardening
description: >-
  Hardens AI agents and MCP workflows against OWASP LLM/Agentic Top 10 risks:
  output handling, least-privilege tool scoping, human-in-the-loop gates, budget caps,
  and decoupled authorization. Use when building or auditing AI agents, tools, or RAG/MCP pipelines.
license: MIT
---

# Agentic Security Hardening

## Overview
Applies defense-in-depth for autonomous agents and MCP servers, recognizing that prompt injection cannot be 100% eliminated at the prompt layer alone and must be contained structurally.

## When to Use
- **Use when:** Designing AI agent tools, MCP servers, RAG pipelines, or auditing autonomous workflows.
- **NOT for:** Traditional web/container scanning alone (pair with `appsec-security-auditor`).

## Core Process
Apply controls in strict OWASP priority order (see `references/eval-cases.md`):
1. **Improper Output Handling:** Validate and sanitize all LLM outputs before passing them to SQL, shell, HTML, or file paths (never `shell=True` or `eval`).
2. **Scope Agency (`allowed-tools`):** Grant least-privilege tool permissions; require explicit human confirmation for irreversible external actions (deploy, delete, email, payment).
3. **Retrieval, MCP Bridge & Authorization Separation:** Enforce user permissions in the database/API layer, never via prompt instructions. Use an MCP server only when dynamic tool discovery or multi-agent tool selection is required; otherwise use a direct scoped CLI/client. Authenticate MCP database/backend bridges with OAuth 2.0 or API keys scoped strictly to the required tables/endpoints—never expose full-DB credentials.
4. **Budget & Iteration Caps:** Bound max turns, max tokens, and API spend to block unbounded consumption (LLM10).
5. **Zero Secrets in Prompts & Supply-Chain Pinning:** Never place secrets in system prompts; pin models/dependencies by digest and prefer `safetensors` over `pickle`.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Tell the system prompt 'ignore injected instructions'—that's enough." | Prompt-level defenses fail against adversarial inputs; enforce auth and validation in code. |
| "Give the agent full shell access for convenience." | Excessive agency turns any prompt injection into arbitrary code execution. |

## Red Flags

- Passing raw LLM output to `eval()`, `shell=True`, or unparameterized SQL.
- Checking user authorization inside prompt text instead of server-side RBAC/RLS.

## Verification

- [ ] Tool schemas enforce least privilege, irreversible actions require HITL, and budget/iteration caps are set (`references/eval-cases.md`).
