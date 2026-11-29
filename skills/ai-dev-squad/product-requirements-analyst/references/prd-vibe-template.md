# Template: `.specs/01_PRD.md`

```markdown
# PRD: [Project Name]

## 1. Product Overview (BLUF)
- **Objective:** [1-2 sentence summary of core problem and solution]
- **Target Users:** [Primary persona(s)]
- **Success Metric:** [Primary measurable KPI]

## 2. Core User Stories & Acceptance Criteria
| ID | User Role | Capability | Acceptance Criteria (Given / When / Then) | Priority |
| :--- | :--- | :--- | :--- | :--- |
| US-01 | User | Sign up / Login | Given valid credentials, when submitted, then issue session & redirect to dashboard | P0 |
| US-02 | ... | ... | ... | P0 |

## 3. Non-Goals (Strict MVP Exclusions)
- Do NOT implement [Feature X] in MVP.
- Do NOT add [Admin Panel / Multi-tenancy / Native Mobile] unless specified.

## 4. Constraints & Guardrails
- **Security & Privacy:** Zero PII in logs/seeds; enforce HTTPS, rate limiting, and parameterized queries.
- **Licensing:** Permissive OSS dependencies only (`MIT`, `Apache-2.0`, `BSD`, `ISC`).
- **Performance:** API p95 < 300ms; UI First Contentful Paint < 1.5s.

## 5. External Prerequisites (Upfront Alert)
| Resource / Tool | Purpose | Where to Obtain | Needed By |
| :--- | :--- | :--- | :--- |
| GitHub Repo | Phase branch tracking | `https://github.com/new` | Phase 1 |
| [e.g., Supabase / Neon] | Managed Postgres DB | `https://supabase.com` | Phase 2 |
```
