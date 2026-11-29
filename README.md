# Software Engineering Skills (`Henry-19/software-engineering-skills`)

Production-grade AI Agent Skills for full-stack software engineering: a 6-agent engineering squad, Rust systems & FFI optimization, deterministic AST codebase graphs, PostgreSQL RLS, CLI harness architecture, and anti-slop UI/UX engineering.

Compatible with **Google Antigravity**, **Claude Code**, **Cursor**, **Codex**, and any agent supporting [`skills.sh`](https://skills.sh).

[![skills.sh](https://img.shields.io/badge/skills.sh-12_Skills-0a0a0a?style=for-the-badge)](https://skills.sh)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

---

## Quick Install

```bash
# Install all 12 Software Engineering skills
npx skills add Henry-19/software-engineering-skills --all -g

# Or pick interactively
npx skills add Henry-19/software-engineering-skills -g
```

---

## Included Skills (12)

### Full-Stack Engineering Squad (`skills/ai-dev-squad/` — 6 Skills)

| Skill | Role & Deliverable | Path |
| :--- | :--- | :--- |
| **`ai-dev-squad-orchestrator`** | End-to-end 6-agent engineering workflow orchestrator from PRD to verified deployment. | [`skills/ai-dev-squad/ai-dev-squad-orchestrator`](skills/ai-dev-squad/ai-dev-squad-orchestrator) |
| **`product-requirements-analyst`** | Structured PRD authoring (`.specs/01_PRD.md`) with scope boundaries and acceptance criteria. | [`skills/ai-dev-squad/product-requirements-analyst`](skills/ai-dev-squad/product-requirements-analyst) |
| **`system-architect-finops`** | Solutions architecture, tech stack selection, FinOps cost caps, and risk-tagged delivery phases. | [`skills/ai-dev-squad/system-architect-finops`](skills/ai-dev-squad/system-architect-finops) |
| **`database-schema-architect`** | Relational schema modeling, indexing strategy, migrations, and data-integrity invariants. | [`skills/ai-dev-squad/database-schema-architect`](skills/ai-dev-squad/database-schema-architect) |
| **`backend-contract-engineer`** | API contracts, strict DTO validation, auth/RBAC enforcement, and standardized error envelopes. | [`skills/ai-dev-squad/backend-contract-engineer`](skills/ai-dev-squad/backend-contract-engineer) |
| **`qa-test-automation-governor`** | 6-layer full-stack QA, cross-skill pre-test audit, OWASP/IDOR API security checks, and Playwright E2E gates. | [`skills/ai-dev-squad/qa-test-automation-governor`](skills/ai-dev-squad/qa-test-automation-governor) |

### Systems, Backend & UI/UX (6 Skills)

| Skill | Description | Path |
| :--- | :--- | :--- |
| **`rust-systems-architect`** | Rust 2024/2021 systems, Tokio/Axum async services, WASM, PyO3/napi-rs FFI, and zero-copy design. | [`skills/rust-systems-architect`](skills/rust-systems-architect) |
| **`hotspot-rust-ffi-optimizer`** | Profiles interpreted Python/Node/Ruby hotspots and ports critical paths to parity-tested Rust FFI modules. | [`skills/hotspot-rust-ffi-optimizer`](skills/hotspot-rust-ffi-optimizer) |
| **`deterministic-codebase-graph-navigator`** | Deterministic AST call-graphs, SQL-to-code lineage, and Leiden community detection for hallucination-free refactoring. | [`skills/deterministic-codebase-graph-navigator`](skills/deterministic-codebase-graph-navigator) |
| **`distributed-assessment-rls-architect`** | High-concurrency PostgreSQL Row-Level Security (RLS), CAS autosave, and transactional outbox architecture. | [`skills/distributed-assessment-rls-architect`](skills/distributed-assessment-rls-architect) |
| **`cli-anything-harness-architect`** | Converts GUI-only desktop apps and legacy binaries into deterministic `--json` CLIs, JSON Schemas, and `SKILL.md` harnesses. | [`skills/cli-anything-harness-architect`](skills/cli-anything-harness-architect) |
| **`UI-UX-Design-Engineer`** | Anti-AI-Slop bespoke UI/UX with 3-tier design tokens, 5 screen states, motion parity, and WCAG 2.1 AA compliance. | [`skills/UI-UX-Design-Engineer`](skills/UI-UX-Design-Engineer) |

---

## Related Skill Suites by `Henry-19`

- **[`agent-governance-skills`](https://github.com/Henry-19/agent-governance-skills)** — Execution velocity, stage-gates, token optimization & YAGNI (5 skills)
- **[`software-engineering-skills`](https://github.com/Henry-19/software-engineering-skills)** *(this repo)* — 6-agent dev squad, Rust systems/FFI, AST graphs, RLS, CLI harnesses & UI/UX (12 skills)
- **[`office-document-skills`](https://github.com/Henry-19/office-document-skills)** — BLUF document intelligence, STEM Word/Typst/Excel & PPTX/Draw.io decks (6 skills)
- **[`media-content-skills`](https://github.com/Henry-19/media-content-skills)** — 9-stage social video pipeline & 2D character continuity bible (10 skills)

---

## License

MIT — see [LICENSE](LICENSE).
