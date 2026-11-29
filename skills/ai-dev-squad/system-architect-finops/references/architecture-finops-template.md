# Template: `.specs/02_ARCHITECTURE.md`

```markdown
# Architecture & FinOps: [Project Name]

## 1. System Topology
```mermaid
flowchart LR
    Client["Web Client (Next.js)"] --> API["API Layer"]
    API --> DB["PostgreSQL (Supabase/Neon)"]
```

## 2. Tech Stack & Cost Matrix
| Layer | Technology | License | MVP Cost | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| Frontend | Next.js + Tailwind | MIT | $0 (Vercel Free) | Zero-config SSR, high AI code accuracy |
| Backend | Next.js API / FastAPI | MIT | $0 | Unified TypeScript or async Python |
| Database | PostgreSQL (Neon/Supabase) | PostgreSQL | $0 (Free Tier) | ACID compliance, managed migrations |

## 3. FinOps & LLM Cost Guardrails
- **Monthly Infra Ceiling:** $0–$20/mo during MVP.
- **LLM Routing (if applicable):** Use Flash-Lite for classification, Flash for CRUD/code, Pro only for deep synthesis. Enable prompt caching.

## 4. Implementation Phases & Git Branch Plan
| Phase | Scope | Risk | Git Branch | Context Slice |
| :--- | :--- | :--- | :--- | :--- |
| Phase 1 | Repo & Skeleton Init | `trivial` | `skip` (batch) | `02_ARCHITECTURE.md` |
| Phase 2 | Database Schema & Migrations | `critical` | `phase/02-database` | `03_DATABASE_SCHEMA.sql` |
| Phase 3 | Auth & Core Backend APIs | `critical` | `phase/03-backend-api` | `04_API_CONTRACTS.ts` |
| Phase 4 | Frontend UI & 5 Screen States | `standard` | `phase/04-frontend-ui` | `05_UI_UX_SPEC.md` |
| Phase 5 | QA & Localhost Preview Gate | `critical` | `phase/05-qa-localhost` | All `.specs/*` |
| Phase 6 | Production Deploy | `critical` | `main` (merge) | `02_ARCHITECTURE.md` |

## 5. Just-In-Time Prerequisite Schedule
| Resource / Tool | Where & How to Obtain | `.env` Variable | Needed Before |
| :--- | :--- | :--- | :--- |
| Node.js >= 20 & Git | `https://nodejs.org` / `winget install Git.Git` | N/A | Phase 1 |
| PostgreSQL URL | Create project at `https://neon.tech` or `supabase.com` | `DATABASE_URL` | Phase 2 |
| Auth Secret | Run `openssl rand -base64 32` | `AUTH_SECRET` | Phase 3 |

## 6. Localhost Preview Command
- **Command:** `npm run dev` (or `uvicorn main:app --reload`)
- **Preview URL:** `http://localhost:3000`
```
