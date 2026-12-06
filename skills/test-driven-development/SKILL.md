---
name: test-driven-development
description: >-
  Enforces strict RED-GREEN-REFACTOR test-first development, test pyramid balance
  (70/20/10), DAMP readability, and Beyonce-rule regression locks. Use when writing
  new features, fixing bugs, or refactoring logic.
license: MIT
---

# Test-Driven Development

## Overview
Prevents unverified code and regression drift by requiring a failing automated test before writing production implementation.

## When to Use
- **Use when:** Implementing any new feature, business rule, parser, API handler, or bug fix.
- **NOT for:** Pure static documentation edits or throwaway exploratory prototypes (delete prototypes before committing).

## Core Process
1. **RED (Write Failing Test):** Write one focused test (Arrange-Act-Assert) for the next behavior. Run it and confirm it fails for the expected reason.
2. **GREEN (Minimal Implementation):** Write the smallest code needed to make the test pass (see `references/eval-cases.md`).
3. **REFACTOR:** Clean up duplication while keeping tests green; prefer **DAMP** (Descriptive and Meaningful Phrases) in tests over clever DRY abstractions.
4. **Beyonce Rule:** If you care about a behavior staying intact, put a test on it; ban `sleep()` / `waitForTimeout()` and unlinked `test.skip()`.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Too simple to test; I'll add tests after." | Simple code breaks on edge cases (`null`, `0`, empty, Unicode); test-after becomes test-never. |
| "Delete X hours of untested code is wasteful." | Sunk-cost fallacy; unverified code is a liability. Write the failing test or revert. |

## Red Flags

- Writing production logic before running a failing test.
- Using `sleep()` / `waitForTimeout()` or `test.skip()` to hide flakiness.

## Verification

- [ ] Failing RED test observed before implementation, followed by 100% green test suite after refactor.
- [ ] Zero skipped tests and zero hardcoded sleeps; eval cases in `references/eval-cases.md` pass.
