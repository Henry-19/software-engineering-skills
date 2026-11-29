# AI Dev Squad Skills

[![GitHub Stars](https://img.shields.io/github/stars/Henry-19/ai-dev-squad-skills?style=for-the-badge&logo=github)](https://github.com/Henry-19/ai-dev-squad-skills)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![skills.sh](https://img.shields.io/badge/skills.sh-Compatible-0a0a0a.svg?style=for-the-badge)](https://skills.sh)

A production-grade, token-optimized suite of AI Agent Skills designed to run software projects like a disciplined engineering team—from raw requirements to verified localhost preview and deployment.

## ⚡ Quick Install

```bash
npx skills add Henry-19/ai-dev-squad-skills -g
```

## Included Skills

| Skill | Role | Primary Deliverable |
| :--- | :--- | :--- |
| `ai-dev-squad-orchestrator` | Master Pipeline Conductor | Coordinates `.specs/`, `"start project"` / `"resume project"` triggers, & gates |
| `product-requirements-analyst` | Product Owner / BA | `.specs/01_PRD.md` (Scope, Non-Goals, Gherkin ACs, Upfront Prerequisites) |
| `system-architect-finops` | Solutions Architect & FinOps | `.specs/02_ARCHITECTURE.md` (Tech Stack, Cost Cap, Risk-Tagged Phases, Git Branches) |
| `database-schema-architect` | Principal DBA | `.specs/03_DATABASE_SCHEMA.sql` (3NF Schema, Indexes, Zero-PII Seeds) |
| `backend-contract-engineer` | Staff Backend Engineer | `.specs/04_API_CONTRACTS.ts` (Strict DTOs, Auth/RBAC, Error Envelopes) |
| `qa-test-automation-governor` | Staff SDET / QA Lead | Unit/Contract/Playwright E2E tests & Mandatory Localhost Preview Gate |

## Companion Ecosystem Repositories

Designed to work seamlessly alongside:
- `Henry-19/phase-state-governor` — Stage-gate state tracking (`.agent/state.md`), GitHub phase branching, Smart Skip, and Localhost Pre-Deploy Gate.
- `Henry-19/llm-token-optimizer` — Token compression, prompt caching, and model tier routing.
- `Henry-19/UI-UX-Design-Engineer` — Design system tokens and 5 mandatory screen states.
- `Henry-19/office-doc-intelligence` — Executive document processing.
- `Henry-19/meta-skill-synthesizer` & `Henry-19/Find-Skills` — Skill discovery and evolutionary synthesis.
