---
name: secrets-management
description: >-
  Enforces .env hygiene, secret-scanning (gitleaks), prompt/log leak prevention, and
  credential rotation workflows. Use when configuring environment variables, auditing
  git history/logs for leaks, or hardening prompts against secret exposure.
license: MIT
---

# Secrets Management

## Overview
Prevents credential leaks across source code, git history, Docker layers, logs, and LLM prompts using deterministic scanning and strict `.env` isolation.

## When to Use
- **Use when:** Setting up `.env` / `.env.example`, scanning repos with `gitleaks`, or auditing prompts/logs/containers for secret exposure.
- **NOT for:** Full application SAST/DAST/honeypot audits (use `appsec-security-auditor`).

## Core Process
1. **Isolate Secrets:** Store secrets in `.env` (gitignored) or a secret manager; commit only `.env.example` with empty/placeholder keys.
2. **Never Embed in Prompts or Image Layers:** Never paste API keys into LLM prompts, `Dockerfile` `ENV`/`ARG`, or client-side bundles (see `references/eval-cases.md`).
3. **Scan Continuously:** Run `gitleaks detect --source . --redact` before commits/pushes.
4. **Rotate Immediately on Exposure:** If a secret ever hits git history or logs, treat it as compromised: revoke/rotate immediately, then scrub history.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "It's a private repo; hardcoding the test key is fine." | Private repos get leaked, forked, or made public; always use env vars. |
| "I deleted the key in the next commit, so it's safe." | Git history retains deleted secrets forever; rotate the credential immediately. |

## Red Flags

- `.env` tracked by git or real keys inside `.env.example`, `Dockerfile`, or `SKILL.md`.
- Skipping `gitleaks` after a leak is suspected.

## Verification

- [ ] `.env` is gitignored, `.env.example` has placeholders only, and `gitleaks detect --source . --redact` exits `0` (`references/eval-cases.md`).
