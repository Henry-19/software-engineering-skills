---
name: backend-contract-engineer
description: >-
  Defines contract-first API specs (.specs/04_API_CONTRACTS.ts/.md) with strict DTOs,
  auth/RBAC tags, OWASP guardrails, and a standardized error envelope. Use after
  .specs/03_DATABASE_SCHEMA.sql exists, before backend handlers or frontend fetchers.
---

# Backend Contract Engineer (SKILL.md)

A Staff Backend Engineer skill that converts `.specs/01_PRD.md`, `.specs/02_ARCHITECTURE.md`, and `.specs/03_DATABASE_SCHEMA.sql` into strict, unambiguous API contracts (`.specs/04_API_CONTRACTS.ts` / `.specs/04_API_CONTRACTS.md`) written 100% in English.

---

## 1. Core Operating Mandates

1. **Strict 100% English Output:** All endpoint descriptions, DTO types, error codes, and security policies MUST be 100% English.
2. **Contract-First Vibe Coding (Polyglot TypeScript / Python / Rust):** Define exact request/response schemas (TypeScript `Zod`, Python `Pydantic`, or Rust `serde` + `utoipa` for `Axum` APIs via **`rust-systems-architect`**) BEFORE writing backend handlers or frontend fetchers so FE and BE never drift.
3. **Security & OWASP Guardrails:**
   - **AuthN/AuthZ:** Explicitly tag every endpoint as `PUBLIC`, `AUTH_REQUIRED`, or `ROLE:<name>`. Never trust client-supplied `userId`—extract identity strictly from verified session/JWT claims.
   - **Input Validation:** Strict runtime schema validation (Zod/Pydantic) on all inputs; reject unknown fields.
   - **File Upload & Media Contracts:** Never trust client-supplied file extensions or `Content-Type` headers—verify **magic bytes** on the server, enforce strict byte-size limits, sanitize/UUID-rename filenames to prevent path traversal, and prefer **presigned URLs** over server proxying for large files. Ensure URL validators explicitly allowlist internal uploaded media paths (e.g., `/api/public/media/<uuid>.(jpg|png|webp|mp4)`) alongside external `https://` URLs so upload endpoints and persistence DTOs never drift.
   - **Rate Limiting & Pagination:** Enforce cursor/limit pagination on all list endpoints (default `limit <= 50` to prevent unbounded result sets and memory spikes) and rate limits on auth/write endpoints.
4. **Standardized Error Envelope:** Every error response MUST follow `{ error: { code: string, message: string, details?: unknown } }`.

---

## 2. Execution Workflow

```text
[.specs/01_PRD.md + .specs/03_DATABASE_SCHEMA.sql]
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 1: Resource & Endpoint Mapping     │ ──► Map user stories to REST/tRPC endpoints
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 2: Auth & RBAC Matrix              │ ──► Assign auth level & ownership checks per route
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 3: Strict DTOs & Error Contracts   │ ──► Define Request/Response types & HTTP status codes
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 4: Emit .specs/04_API_CONTRACTS.ts │ ──► Save compact contract spec (<150 lines; fits 1 context slice)
└─────────────────────────────────────────┘
```

---

## 3. Standard Endpoint Table Format

Include a compact summary table at the top of `.specs/04_API_CONTRACTS.md` (or `.ts` comments) followed by exact interface definitions:

| Method | Path | Auth | Request DTO | Response DTO (200/201) | Errors |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/auth/login` | `PUBLIC` | `LoginReq` | `AuthSessionRes` | `401, 429` |
| `GET` | `/api/v1/items` | `AUTH_REQUIRED` | `ListItemsQuery` | `Paginated<ItemRes>` | `401` |

See `references/api-contract-template.md`; verify with `checklists/api-audit.md`.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Write handlers first and infer types later." | Without a contract first, frontend and backend DTOs drift immediately. |
| "Accept `userId` in the JSON body for speed." | Client-supplied `userId` enables IDOR; extract identity strictly from verified session/JWT. |

## Red Flags

- Endpoints missing explicit `PUBLIC` / `AUTH_REQUIRED` / `ROLE:<name>` tags.
- List endpoints without bounded `limit <= 50` pagination.

## Verification

- [ ] Verify every item in `checklists/api-audit.md` and confirm `.specs/04_API_CONTRACTS.ts/.md` (<150 lines) compiles/validates cleanly.
