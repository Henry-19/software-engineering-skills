---
name: pr-code-review-governor
description: >-
  Hybrid deterministic + LLM code review governor for Pull Requests and local git diffs.
  Enforces line-level defect hunting (null-safety, race conditions, security sinks,
  contract drift, N+1 queries), severity-ranked actionable feedback, and evidence-backed
  PR readiness checks without nitpicking noise.
---

# PR & Code Review Governor (SKILL.md)

A high-signal, hybrid code review framework combining deterministic static checks with structured line-level reasoning. Catches real production bugs, security flaws, and architectural drift while suppressing style nitpicks.

---

## 1. Core Operating Philosophy (5 Laws of High-Signal Code Review)

1. **Deterministic Tools First:** Run linters, typecheckers, tests, and secret/SAST checks before human/LLM review so reviewers spend zero tokens on formatting or syntax errors.
2. **Diff-Anchored Evidence Only:** Every comment MUST cite an exact `file:line`, explain the concrete failure scenario, and propose a minimal drop-in fix.
3. **Severity-Ranked Signal (Zero Nitpick Spam):** Classify findings strictly as `Blocker (P0)`, `High (P1)`, `Medium (P2)`, or `Suggestion (P3)`. Never block a PR over subjective naming or formatting preferences.
4. **Blast-Radius & Contract Awareness:** Verify whether changed signatures, DB columns, API DTOs, or env vars break callers, migrations, or backward compatibility.
5. **Proof-Carrying PR Standard:** A PR is merge-ready only when it carries verifiable evidence (passing tests, migration safety, UI/API check, and clean diff with zero stray files).

---

## 2. Four-Stage Review Pipeline

```text
[Git Diff / Pull Request]
           │
           ▼
┌────────────────────────────────────────────────────────┐
│ Stage 1: Automated Deterministic Gate                  │ ── Typecheck, lint, test, secret scan, diff scope check
└────────────────────────────────────────────────────────┘
           │
           ▼
┌────────────────────────────────────────────────────────┐
│ Stage 2: Line-Level Correctness & Concurrency Audit    │ ── Null/edge cases, races, error handling, resource leaks
└────────────────────────────────────────────────────────┘
           │
           ▼
┌────────────────────────────────────────────────────────┐
│ Stage 3: Security, Performance & Contract Drift Audit  │ ── AuthZ/IDOR, injection, N+1 queries, breaking schemas
└────────────────────────────────────────────────────────┘
           │
           ▼
┌────────────────────────────────────────────────────────┐
│ Stage 4: Severity-Ranked Verdict & Patch Summary       │ ── APPROVE / REQUEST CHANGES + exact file:line patches
└────────────────────────────────────────────────────────┘
```

---

## 3. High-Yield Review Matrix

| Axis | What to Catch |
| :--- | :--- |
| **Correctness & Edge Cases** | Null/undefined dereferences (NPE), off-by-one bounds, empty collections, timezone/UTC bugs, unhandled rejected promises or ignored `Result`/`error` returns. |
| **Concurrency & State** | Race conditions, missing DB transaction/CAS locks, stale closures, non-idempotent retries, unclosed streams/connections. |
| **Security (OWASP)** | Missing auth/ownership check (IDOR), unparameterized SQL, `shell=True`, path traversal, leaked secrets, unvalidated uploads. |
| **Performance** | N+1 queries inside loops, unbounded `SELECT *` / missing pagination, blocking CPU/sync I/O on async event loops, redundant re-renders. |
| **Maintainability & YAGNI** | Dead code, speculative abstractions with 1 caller, hidden side effects, missing rollback/migration notes. |

---

## 4. Structured Review Output Format

1. **Verdict (BLUF):** `APPROVE`, `APPROVE WITH SUGGESTIONS`, or `REQUEST CHANGES` + 1-sentence rationale.
2. **Findings Table:** `Severity | File:Line | Category | Concrete Risk | Minimal Fix`.
3. **Missing Verification:** Explicitly flag missing unit/regression tests or unverified migration/edge cases.

---

## 5. Constraints & Guardrails

- **No Hallucinated Code:** Never comment on lines you did not actually read from the diff or file.
- **No Style Bikeshedding:** Leave formatting to `ruff`/`eslint`/`rustfmt`.
- **Sole Author Git Attribution:** Any follow-up fix commits must use strictly one author (`git config user.name` & `user.email`), zero `Co-authored-by:` trailers, and standalone `git push`.

See `checklists/pr-review-gate.md` before signing off.
