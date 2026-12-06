---
name: database-schema-architect
description: >-
  Translates PRD + architecture specs into executable production-grade DDL
  (.specs/03_DATABASE_SCHEMA.sql or schema.prisma) with foreign keys, indexes, and
  zero-PII seeds. Use after .specs/01_PRD.md and .specs/02_ARCHITECTURE.md exist.
---

# Database Schema Architect (SKILL.md)

Translates `.specs/01_PRD.md` and `.specs/02_ARCHITECTURE.md` into a deterministic, production-grade data model (`.specs/03_DATABASE_SCHEMA.sql` or `schema.prisma`) written 100% in English. See `references/db-patterns.md` for the entity template.

---

## 1. Core Operating Mandates

1. **Strict 100% English Output:** All table names, column names, comments, and ERD descriptions MUST be in English (`snake_case` for SQL, `camelCase` fields mapped via `@map` in Prisma).
2. **Code-as-Spec Discipline:** Emit executable DDL (`.specs/03_DATABASE_SCHEMA.sql`) or Prisma schema rather than vague prose descriptions.
3. **Mandatory Schema Invariants:**
   - Primary keys: `UUID` (`gen_random_uuid()`) or `BIGINT` identity; never expose sequential integer IDs in public URLs without reason.
   - Audit timestamps: `created_at` and `updated_at` (`TIMESTAMPTZ`) on every core entity.
   - Foreign keys: Explicit `ON DELETE` policy (`CASCADE`, `RESTRICT`, or `SET NULL`).
   - Indexing: Index every foreign key, unique lookup column, and frequent `WHERE` / `ORDER BY` predicate.
4. **Zero-PII Seed Data:** Mock/seed scripts MUST use synthetic data (`alice@example.com`, never real emails, phone numbers, or national IDs).

---

## 2. Execution Workflow

```text
[.specs/01_PRD.md + .specs/02_ARCHITECTURE.md]
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 1: Entity & Cardinality Mapping    │ ──► Identify 1:1, 1:N, M:N relationships
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 2: Normalization & Constraints     │ ──► Apply 3NF, NOT NULL, CHECK, UNIQUE, FK rules
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 3: Index & Query Optimization      │ ──► Add composite/partial indexes for hot paths
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 4: Emit .specs/03_DATABASE_SCHEMA  │ ──► Save SQL DDL / Prisma + Zero-PII seed block
└─────────────────────────────────────────┘
```

---

## 3. Anti-Patterns Strictly Prohibited

- **No Unindexed Foreign Keys:** Causes table locks and slow joins.
- **No `SELECT *` in Hot Paths:** Design schemas so API DTOs project only required columns.
- **No Destructive Migrations Without Guard:** Dropping columns or tables requires an explicit migration note.
- **No Plaintext Secrets:** Password hashes (`argon2`/`bcrypt`) and API tokens (`sha256` hashed) only.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "I'll add indexes on foreign keys later." | Unindexed FKs cause full table scans and lock contention from day one. |
| "Use one real test email in seed data." | Real PII in seeds violates privacy rules; use synthetic `@example.com` fixtures only. |

## Red Flags

- Foreign keys without explicit `ON DELETE` policy or matching index.
- Seed scripts that fail when run twice consecutively.

## Verification

- [ ] Verify against `checklists/db-audit.md`: schema applies cleanly, seeds are idempotent and PII-free.
