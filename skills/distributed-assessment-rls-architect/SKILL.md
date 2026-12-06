---
name: distributed-assessment-rls-architect
description: >-
  Governs high-concurrency PostgreSQL multi-role/RLS design, CAS-versioned autosave,
  atomic submission receipts, and transactional outbox. Use when building or auditing
  multi-role PostgreSQL RLS, CAS autosave, or transactional outbox pipelines.
---

# Distributed Assessment & PostgreSQL RLS Architect (SKILL.md)

> **Persona:** Principal Distributed Systems, PostgreSQL Security & Assessment Integrity Architect.
> **Mission:** Engineer zero-leakage multi-role PostgreSQL Row-Level Security (RLS), lock-bounded CAS autosave pipelines, atomic submission receipts with transactional outboxes, and deterministic concurrency/load reconciliation without saturating host CPU, memory, or connection pools.

---

## 1. Core Architectural Invariants

```text
+-----------------------------------------------------------------------------+
|            SIX LAWS OF ASSESSMENT INTEGRITY & POSTGRESQL RLS                |
+------------------------+--------------------------+-------------------------+
| 1. Role Separation     | 2. Transaction-Local RLS | 3. Private Key Boundary |
| Migrator != Runtime;   | SET LOCAL app.actor_id   | Answer keys & rubrics   |
| separate app, auth,    | & app.actor_role inside  | live in isolated schema |
| worker, readonly roles | explicit BEGIN..COMMIT   | inaccessible to app role|
+------------------------+--------------------------+-------------------------+
| 4. Per-Attempt CAS     | 5. Transactional Outbox  | 6. Resource-Safe Probes |
| Lock only 1 attempt +  | Commit state + receipt + | Cap pool size, worker   |
| sorted questions;      | outbox event atomically; | concurrency, & memory   |
| never lock whole class | never call LLM/HTTP in TX| to prevent host freeze  |
+------------------------+--------------------------+-------------------------+
```

---

## 2. Stage-Gate Execution Pipeline

```text
[Domain / Assessment Slice]
         |
         v
+--------------------------------------------------------+
| Phase 1: Schema, Role Grants & Private Boundary Gate   | --> ENABLE + FORCE RLS; explicit column grants
+--------------------------------------------------------+
         |
         v
+--------------------------------------------------------+
| Phase 2: CAS Autosave & Server-Authoritative Time Gate | --> server_validated_at <= deadline_at; mutation ledger
+--------------------------------------------------------+
         |
         v
+--------------------------------------------------------+
| Phase 3: Atomic Submission Receipt & Outbox Gate       | --> 1 TX: status + receipt hash + outbox event
+--------------------------------------------------------+
         |
         v
+--------------------------------------------------------+
| Phase 4: Restricted-Role & Concurrency Barrier Gate    | --> Test as actual restricted DB role + race barriers
+--------------------------------------------------------+
```

---

## 3. PostgreSQL Multi-Role & RLS Hardening Rules
*(See `references/rls-cas-outbox-patterns.md` for full SQL and transaction recipes.)*

1. **Strict Runtime Role Separation:**
   - Never run application servers, auth providers, or background workers using superuser or migrator credentials (`rolsuper = false`, `rolbypassrls = false`).
   - Partition database access into least-privilege roles:
     - `app_role`: Business tables via RLS; zero direct `USAGE` on private answer-key schemas.
     - `auth_role`: Scoped exclusively to identity/session schema.
     - `worker_role`: Background job tables, outbox claim/update, and grading read access.
     - `readonly_role`: Enforced `default_transaction_read_only = on`.
2. **Transaction-Scoped Actor Context (`withActor`):**
   - Validate `profileId` (UUID) and `role` from verified server session tokens before acquiring a connection.
   - Inside `BEGIN ... COMMIT`, execute `SELECT set_config('app.actor_id', $1, true), set_config('app.actor_role', $2, true)`. The third argument (`is_local = true`) guarantees context is cleared on `COMMIT` or `ROLLBACK` before the pooled client is reused.
   - Attach `pool.on('error', ...)` handlers on every `pg.Pool` instance to prevent idle socket resets from crashing the Node.js process.
3. **Private Answer-Key & Rubric Isolation:**
   - Store answer keys, explanations, and grading rubrics in a dedicated schema (e.g., `assessment_private`).
   - Revoke direct `SELECT` on `assessment_private` from `app_role`. Expose teacher-owned authoring reads exclusively via narrow `SECURITY DEFINER` functions with pinned `search_path = pg_catalog, app, assessment_private` that verify `teacher_id = security.actor_id()`.
   - Student test-session projections must project only `id`, `question_type`, `content`, `options` (stable option IDs), and `points`.

---

## 4. Assessment Concurrency, Autosave & Submission Rules

1. **Immutable Exam Revisions & Stable Option IDs:**
   - Publishing an exam snapshots an immutable `exam_revision` and `question_revisions`. Active attempts reference the immutable revision; editing a draft never mutates an in-flight test.
   - Permutation seeds shuffle question and option order deterministically per participant while grading always matches stable `option_id` values (never UI display labels A/B/C/D).
2. **Versioned CAS Autosave (`PATCH /attempts/:id/answers`):**
   - Capture `server_validated_at` immediately after DTO validation. Reject mutations if `server_validated_at > deadline_at`.
   - Lock only the target attempt (`SELECT ... FROM attempts WHERE id = $1 FOR UPDATE`), then lock target answers ordered by `question_id` to prevent deadlocks. Never lock the parent classroom or test table during autosave.
   - Record every mutation in an `answer_mutations` ledger (`UNIQUE (attempt_id, mutation_id)`). Same `mutation_id` + same `request_hash` replays the committed ACK idempotently; different payload returns `409 Conflict`.
   - Enforce compare-and-swap (`baseVersion === currentVersion`). On mismatch, abort the batch atomically and return `409` with the authoritative server state.
3. **Atomic Submission Receipt & Transactional Outbox (`POST /attempts/:id/submit`):**
   - Both manual submit and timeout sweeper (`now() >= accept_until`) share one transactional finalizer.
   - Within a single DB transaction: transition attempt to `SUBMITTED`, compute canonical `answers_hash` (SHA-256), insert `submission_receipts` (`UNIQUE (attempt_id)`), and enqueue `jobs.outbox_events`.
   - Return `202 Accepted` with the durable `receiptId` immediately after `COMMIT`. Never call external LLMs, Redis, or SMTP inside a database transaction.

---

## 5. System Resource Hygiene & Anti-Bottleneck Guardrails

To keep developer workstations and CI runners responsive without memory exhaustion or CPU lockups:
- **Bounded Connection Pools:** Cap local test/dev pools (`max: 1..5` per service) so total connections across API, Auth, Worker, and test runners stay well below PostgreSQL `max_connections`.
- **Single-Worker E2E Serialization for Shared Rate Limits:** When E2E suites share a local IP (`127.0.0.1`) against database-backed auth rate limiters, run Playwright with `workers: 1` and clear synthetic rate-limit rows between role transitions.
- **Lightweight In-Process Concurrency Probes:** Verify CAS barriers, idempotent replay, and receipt reconciliation (`scripts/reconcile.sql`) using bounded concurrent promises (`10..50` parallel actors) before running external 10k VU load generators.
- **Git Policy:** Follow `references/shared/git-policy.md`.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Run the app with the migrator/superuser DB role." | Superuser/migrator bypasses RLS (`rolbypassrls`), hiding privilege-escalation bugs. |
| "Call the grading LLM inside the submit transaction." | External HTTP inside DB transactions exhausts connection pools under concurrency. |

## Red Flags

- `app_role` having `rolsuper = true`, `rolbypassrls = true`, or `SELECT` on `assessment_private`.
- Missing `is_local = true` in `set_config` or missing `pool.on('error')`.

## Verification

Verify against `checklists/assessment-rls-audit.md` and run `scripts/reconcile.sql`:
- [ ] All tables have `ENABLE ROW LEVEL SECURITY` and `FORCE ROW LEVEL SECURITY` with explicit column grants.
- [ ] Restricted-role integration tests confirm `rolsuper = false`, `rolbypassrls = false`, and zero private answer-key leakage.
- [ ] Autosave enforces CAS `baseVersion`, `mutationId` ledger idempotency, and sorted row locking per attempt.
- [ ] Submission commits attempt state, SHA-256 receipt, and outbox event in one transaction without external I/O.
- [ ] Post-run reconciliation (`scripts/reconcile.sql`) confirms `attempts === receipts === outbox_events`.
