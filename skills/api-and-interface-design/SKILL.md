---
name: api-and-interface-design
description: >-
  Designs durable APIs and module interfaces using Hyrum's Law, the One-Version Rule,
  explicit error semantics, and boundary validation. Use when designing public REST/RPC
  APIs, SDK interfaces, or shared module boundaries.
license: MIT
---

# API & Interface Design

## Overview
Creates clean, predictable, backward-compatible APIs and library boundaries that minimize breaking changes and client guesswork.

## When to Use
- **Use when:** Designing a new REST/GraphQL/RPC API, library/SDK surface, or refactoring shared module interfaces.
- **NOT for:** Emitting project-specific `.specs/04_API_CONTRACTS.ts` boilerplate alone (use `backend-contract-engineer`).

## Core Process
1. **Respect Hyrum's Law:** Any observable behavior of an API (field order, error codes, pagination defaults) will be depended on by callers—keep surfaces minimal and explicit (see `references/eval-cases.md`).
2. **Validate at the Boundary:** Parse and validate all external inputs (`Zod`/`Pydantic`/`Serde`) at the edge; reject unknown fields cleanly (`400`/`422`).
3. **Consistent Error Semantics:** Return structured `{ error: { code, message, details? } }` with accurate HTTP status codes (`400/401/403/404/409/422/429/5xx`).
4. **One-Version & Additive Evolution:** Prefer additive non-breaking changes (optional fields, new endpoints) over maintaining fragmented v1/v2 forks unless strictly required.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Expose internal DB columns directly; clients can ignore extras." | Hyrum's Law guarantees clients will couple to internal fields, blocking future refactors. |
| "Return `200 OK` with `{ ok: false }` for errors." | Breaking HTTP semantics confuses caches, monitoring, and client retry logic. |

## Red Flags

- Unbounded list endpoints missing `limit`/cursor pagination.
- Breaking field renames or silent type changes on live endpoints.

## Verification

- [ ] Interface contract covers validation, pagination, additive evolution, and explicit error codes (`references/eval-cases.md`).
