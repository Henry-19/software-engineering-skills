---
name: ai-dev-squad-orchestrator
description: >-
  Orchestrates a specialist squad to turn a raw idea into spec files (.specs/) then
  drive phase-by-phase implementation with GitHub branch rules and localhost preview
  gates. Use when starting (bắt đầu dự án / start project) or resuming
  (tiếp tục dự án / resume project) a full-stack build.
---

# AI Dev Squad Orchestrator (SKILL.md)

The master conductor uniting all specialist skills into a single deterministic, token-optimized software engineering pipeline.

---

## 1. Trigger Commands

| User Command | Mode | Action |
| :--- | :--- | :--- |
| **`"bắt đầu dự án"` / `"start project"`** | **Initialize & Execute** | If `.specs/` is missing, run Stage A (Spec Generation). If `.specs/` exists, initialize `.agent/state.md`, emit Upfront Prerequisite Alert, and start Phase 1. |
| **`"tiếp tục dự án"` / `"resume project"`** | **Seamless Resume** | Read `.agent/state.md` first, locate the active `IN_PROGRESS` or next `- [ ]` task, load ONLY that phase's `.specs/` slice, and resume immediately. |

---

## 2. Two-Stage Pipeline Architecture

### Stage A: Spec Pack Generation (100% English `.specs/`)
Run sequentially using specialist skills before writing application code:
1. **`product-requirements-analyst`** → emits `.specs/01_PRD.md` (Scope, Non-Goals, User Stories, Constraints).
2. **`system-architect-finops`** → emits `.specs/02_ARCHITECTURE.md` (Tech Stack, FinOps Budget, Risk-Tagged Phases, Git Branches, Prerequisite Schedule).
3. **`database-schema-architect`** → emits `.specs/03_DATABASE_SCHEMA.sql` (Tables, Indexes, Zero-PII Seeds).
4. **`backend-contract-engineer`** → emits `.specs/04_API_CONTRACTS.ts` (Endpoints, Auth/RBAC, Strict DTOs).
5. **`ui-ux-design-engineer`** → emits `.specs/05_UI_UX_SPEC.md` (Design Tokens, Component Hierarchy, 5 Screen States).

### Stage B: Phase-by-Phase Vibe Coding Execution
Companion skills (if installed; if any companion skill is missing, degrade gracefully using core rules): `phase-state-governor`, `autonomous-hyper-velocity-governor`, `rust-systems-architect`, `llm-token-optimizer`, and `qa-test-automation-governor`.
1. **Zero-Prompt & Parallel Tool Batching:** Execute all file reads, file writes, code edits, and test commands directly without asking conversational permission. Batch independent tool calls into single turns and use Rust-powered CLIs (`rg`, `fd`, `uv`, `typst`, `cargo`).
2. **Prerequisite Gate:** Before starting any phase, check `.specs/02_ARCHITECTURE.md` Prerequisite Schedule. If a tool, CLI, or API key is missing, alert the user with: *What is needed, Where to get it (URL/CLI), `.env` key, and Why now*.
3. **Lazy Context Slicing:** Load only the active phase's `.specs/` file(s) to minimize token cost.
4. **Verify & Clean:** Run unit/contract tests and purge temporary scratch files.
5. **GitHub Branching & Smart Skip:**
   - If `risk: standard | critical`: Commit per `references/shared/git-policy.md`, then run `git push -u origin phase/XX-<slug>` as a clean standalone command so auto-approvals persist.
   - If `risk: trivial`: Skip separate remote branch; batch into the next milestone while marking `[x]` in `.agent/state.md`.
6. **Mandatory Localhost Preview Gate:** Before any deployment phase, boot `http://localhost:<PORT>`, verify HTTP 200 with zero fatal errors, and wait for user sign-off.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Skip `.specs/` and start coding right away." | Unspecced builds drift across DB, API, and UI. Run Stage A first. |
| "Load all 5 spec files at once on resume." | Read `.agent/state.md` first and load only the active phase slice. |
| "Deploy directly; localhost check is redundant." | Production deploys without a verified localhost preview hide runtime errors. |

## Red Flags

- Starting Stage B code before `.specs/01..05` exist.
- Missing Prerequisite Alert when entering a phase requiring new keys or CLIs.
- Chaining `git commit && git push` or adding co-author trailers.

## Verification

- [ ] Run `checklists/orchestrator-audit.md` and confirm all 5 items pass with file/URL evidence.
