---
name: brainstorming
description: >-
  Clarifies ambiguous product ideas through one-question-at-a-time interviewing,
  reflects understanding back for confirmation, and locks a concise spec before coding.
  Use when requirements are vague or before writing a PRD or implementation plan.
license: MIT
---

# Brainstorming

## Overview
Prevents wasted implementation by uncovering real user intent, constraints, and non-goals before writing specs or code.

## When to Use
- **Use when:** A user shares an open-ended idea, ambiguous feature request, or says "help me design X".
- **NOT for:** Already-specified bug fixes or explicit single-file edits.

## Core Process
1. **Ask One Question at a Time:** Ask the single highest-leverage clarifying question (prefer multiple-choice when options are clear) rather than dumping a 10-question form.
2. **Reflect Back:** Summarize understood goal, target user, constraints, and explicit Non-Goals in 3–5 bullets (~95% confidence before proceeding; see `references/eval-cases.md`).
3. **Lock Short Spec:** Once confirmed, hand off to `product-requirements-analyst` (or write the concise spec).

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Assume the missing auth/billing model and start coding." | Wrong assumptions cause full rewrites; 2–3 targeted questions save hours. |
| "Ask all 8 questions at once to be thorough." | Question walls overwhelm users; ask one focused question per turn. |

## Red Flags

- Writing application code while core scope or auth/data rules remain unconfirmed.
- Asking multi-part compound questionnaires in one message.

## Verification

- [ ] Core goal, constraints, and Non-Goals confirmed by user before hand-off (`references/eval-cases.md`).
