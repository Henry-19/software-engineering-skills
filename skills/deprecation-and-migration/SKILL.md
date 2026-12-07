---
name: deprecation-and-migration
description: >-
  Safely retires zombie code, deprecates legacy APIs/schemas, and executes zero-downtime
  expand-and-contract migrations. Use when removing dead code, upgrading breaking
  dependencies, or migrating database schemas and APIs.
license: MIT
---

# Deprecation & Migration

## Overview
Treats unused code as an active maintenance liability and executes multi-step migrations without breaking live callers or losing data.

## When to Use
- **Use when:** Removing dead/zombie code, deprecating an endpoint/flag, or running expand-and-contract DB/API migrations.
- **NOT for:** Routine single-function readability cleanups (use `code-simplification`).

## Core Process
1. **Verify Zero Callers:** Trace static and dynamic references (AST/logs/metrics) before deleting code or columns (see `references/eval-cases.md`).
2. **Expand-and-Contract (DB & API):**
   - *Expand:* Add new column/endpoint alongside old; dual-write or backfill.
   - *Migrate:* Switch readers to new path and verify parity.
   - *Contract:* Remove legacy column/endpoint only after zero traffic/callers are confirmed.
3. **Deprecation Signals:** Emit clear deprecation headers/warnings and a removal target before hard deletion.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Rename the DB column directly in one migration." | Direct renames break in-flight app instances during rolling deploys; use expand-and-contract. |
| "Keep the old code commented out just in case." | Commented-out zombie code rots; Git preserves history cleanly if rollback is ever needed. |

## Red Flags

- Dropping or renaming live DB columns in the same deploy as code changes.
- Commented-out dead modules left in source files.

## Verification

- [ ] Zero active callers remain for deleted symbols, and migration supports forward + rollback verification (`references/eval-cases.md`).
