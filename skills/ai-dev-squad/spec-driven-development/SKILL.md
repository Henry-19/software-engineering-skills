---
name: spec-driven-development
description: >-
  Drives implementation from locked specifications (PRD, CONSTRAINTS.md, task graphs,
  and verification gates) with approve-once autonomous execution. Use when executing a
  multi-task feature or project from formal specs and constraint files.
license: MIT
---

# Spec-Driven Development

## Overview
Prevents scope drift and mid-flight rewrites by locking requirements (`PRD.md`), non-negotiable quality bars (`CONSTRAINTS.md`), and verifiable task gates before coding.

## When to Use
- **Use when:** Executing a multi-step feature or build governed by `.specs/`, `CONSTRAINTS.md`, or acceptance criteria.
- **NOT for:** Quick exploratory prototypes or 1-line bug fixes.

## Core Process
1. **Lock Spec & Constraints:** Verify `PRD.md` (scope + Non-Goals) and `CONSTRAINTS.md` (security, latency, license, test gates) exist and are approved (see `references/eval-cases.md`).
2. **Decompose into Verifiable Tasks:** Break the spec into atomic tasks where each task names exact target files and an automated verification command.
3. **Approve Plan Once, Execute Sequentially:** Execute tasks in order; never expand scope beyond the spec without explicit user sign-off.
4. **Verify Against Acceptance Criteria:** Run every task's test/build command and confirm `CONSTRAINTS.md` invariants before closing.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Add this extra helper feature; the user will like it." | Unrequested features violate Non-Goals and inflate surface area; stick to the spec. |
| "Skip writing `CONSTRAINTS.md`; I'll keep quality in mind." | Unwritten constraints get forgotten under time pressure; write them down upfront. |

## Red Flags

- Writing code while `PRD` acceptance criteria or `CONSTRAINTS.md` remain unapproved.
- Implementing features explicitly listed in `Non-Goals`.

## Verification

- [ ] Every spec task maps to passing tests/builds and `CONSTRAINTS.md` checks pass (`references/eval-cases.md`).
