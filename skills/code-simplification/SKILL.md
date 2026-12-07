---
name: code-simplification
description: >-
  Reduces unnecessary complexity, deep nesting, and oversized modules using Chesterton's
  Fence and the Rule of 500 while preserving behavior. Use when refactoring complex
  functions, splitting large files, or simplifying over-engineered code.
license: MIT
---

# Code Simplification

## Overview
Makes existing code easier to read, test, and maintain without changing external behavior or breaking subtle invariants.

## When to Use
- **Use when:** A file exceeds ~500 lines, functions have deep nesting, or abstractions add indirection without clear payoff.
- **NOT for:** Adding brand-new features or removing deprecated APIs across releases (use `deprecation-and-migration`).

## Core Process
1. **Chesterton's Fence First:** Before deleting or rewriting unfamiliar code, understand *why* it exists (check git blame, callers, and edge-case tests; see `references/eval-cases.md`).
2. **Lock Behavior with Tests:** Ensure existing tests pass (or add characterization tests) before refactoring.
3. **Apply Structural Simplification:** Flatten nesting with early returns, split files exceeding ~500 lines along cohesive boundaries, and inline single-use speculative wrappers.
4. **Verify Parity:** Re-run full test suite and linters; confirm net reduction in complexity/lines.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "This check looks weird; delete it right away." | Chesterton's Fence: weird guards often fix real prod edge cases; verify history/tests first. |
| "Split every 10-line helper into its own file." | Over-fragmentation hurts locality; split only along cohesive module boundaries. |

## Red Flags

- Deleting code without understanding why it was written or checking callers.
- Refactoring and changing feature behavior in the same unverified diff.

## Verification

- [ ] All characterization/unit tests and linters pass unchanged after simplification (`references/eval-cases.md`).
