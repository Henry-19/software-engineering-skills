# Distributed Assessment & PostgreSQL RLS Architect

An Elite Edition AI Agent Skill synthesized via **`meta-skill-synthesizer`** to govern high-concurrency assessment engines, strict multi-role PostgreSQL Row-Level Security (RLS), compare-and-swap (CAS) autosave ledgers, and transactional outbox reconciliation.

---

## 1. Overview & Directory Structure

```text
distributed-assessment-rls-architect/
├── SKILL.md                                     # Core invariants, 4-phase stage-gate, RLS & CAS laws
├── README.md                                    # Synthesis provenance matrix and usage guide
├── references/
│   └── rls-cas-outbox-patterns.md               # SQL/TypeScript recipes for RLS, CAS autosave, & outbox
└── checklists/
    └── assessment-rls-audit.md                  # 12-point pre-ship audit checklist
```

---

## 2. Synthesis Provenance Matrix

| Source Skill / Standard | Core Strengths Extracted | Inherent Limitations Identified | Systematic Mitigation in This Skill |
| :--- | :--- | :--- | :--- |
| `educraft-exam-integrity` & `educraft-postgres-security` | Per-attempt serialization, immutable revisions, separated DB roles (`app`, `auth`, `worker`, `readonly`), private answer-key schema. | Project-coupled terse bullets; lacks reusable SQL/TS templates for `pg.Pool` error resilience and in-process load reconciliation. | Generalized into reusable SQL/TypeScript blueprints with mandatory `pool.on('error')` resilience and lightweight concurrency probes. |
| `database-schema-architect` | 3NF schema normalization, FK index discipline, zero-PII idempotent seeds, N+1 batching (`ANY($1::uuid[])`). | Focuses on static DDL; does not cover transaction-local `set_config` RLS context or `SECURITY DEFINER` search-path pinning. | Added Phase 1 & Phase 4 gates enforcing `ENABLE/FORCE ROW LEVEL SECURITY` and non-superuser runtime role verification. |
| `backend-contract-engineer` & `qa-test-automation-governor` | Strict DTO schemas, standardized error envelopes, 6-layer verification pyramid, zero-flake E2E laws. | Standard CRUD API probes do not test concurrent lock ordering (save vs. submit vs. timeout sweep) or outbox receipt hashes. | Added deterministic race-barrier patterns and post-run SQL reconciliation (`attempts === receipts === outbox_events`). |

---

## 3. Usage Guide

Activate this skill whenever designing, auditing, or load-testing:
1. Multi-tenant or multi-role PostgreSQL schemas requiring `ENABLE/FORCE ROW LEVEL SECURITY`.
2. Online exam, quiz, or form engines with server-authoritative deadlines and offline-resilient autosave.
3. Transactional outbox dispatchers and idempotent background workers (BullMQ / Redis / PostgreSQL).
