---
name: documentation-and-adrs
description: >-
  Authors Architecture Decision Records (ADRs), API references, READMEs, and
  changelogs focused on explaining the WHY behind decisions. Use when recording
  architectural tradeoffs, updating READMEs, or writing changelogs.
license: MIT
---

# Documentation & ADRs

## Overview
Captures the reasoning ("why"), rejected alternatives, and operational runbooks behind technical decisions without duplicating self-evident code.

## When to Use
- **Use when:** Making a non-trivial architecture/stack decision, shipping a breaking change, or updating project README/CHANGELOG.
- **NOT for:** Office Word/PDF/Excel formatting (use `office-stem-orchestrator`).

## Core Process
1. **Write ADRs (`docs/adr/NNN-title.md`):** Record `Context`, `Decision`, `Alternatives Considered`, and `Consequences` (see `references/eval-cases.md`).
2. **Document the WHY:** Keep READMEs focused on setup, architecture map, and real runnable commands; omit line-by-line narration of code.
3. **Keep Changelogs Scannable:** Group changes under `Added`, `Changed`, `Fixed`, and `Breaking`.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Skip the ADR; we'll remember why we chose SQLite." | Six months later, nobody remembers constraints; write a 20-line ADR now. |
| "Copy function signatures into prose docs." | Duplicated prose drifts from code; link to the contract and explain the why. |

## Red Flags

- ADRs missing `Alternatives Considered` or `Consequences`.
- README setup commands that were never tested.

## Verification

- [ ] ADR contains Context, Decision, Alternatives, and Consequences; README commands verified (`references/eval-cases.md`).
