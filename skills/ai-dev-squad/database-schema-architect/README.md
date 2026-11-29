# Database Schema Architect

An elite Database & Data Modeling skill synthesized via `meta-skill-synthesizer`.

## Synthesis Provenance

| Source Skill / Pattern | Strengths Extracted | Flaws Mitigated |
| :--- | :--- | :--- |
| `skills.sh` / Prisma Schema Patterns | Clean `@@map` / `@@index` conventions, UUID PKs | Often omitted explicit `ON DELETE` rules and composite indexes |
| `phase-state-governor` | Zero-PII seed data & compliance checks | Enforced at schema & seed generation time |

## Usage

Consumes `.specs/01_PRD.md` and `.specs/02_ARCHITECTURE.md`, and emits `.specs/03_DATABASE_SCHEMA.sql` (or `schema.prisma`) in **100% English** as the single source of truth for database migrations and ORM generation.
