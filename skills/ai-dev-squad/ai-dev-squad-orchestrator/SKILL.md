---
name: ai-dev-squad-orchestrator
description: >-
  Master orchestrator for autonomous end-to-end software projects. Coordinates specialist skills from idea to
  100% English .specs/, enforces start/resume triggers ("bắt đầu dự án" / "tiếp tục dự án"), prerequisite alerts,
  GitHub phase branching with Smart Skip, and mandatory Localhost Preview before deployment.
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
1. **`product-requirements-analyst`** $\rightarrow$ emits `.specs/01_PRD.md` (Scope, Non-Goals, User Stories, Constraints).
2. **`system-architect-finops`** $\rightarrow$ emits `.specs/02_ARCHITECTURE.md` (Tech Stack, FinOps Budget, Risk-Tagged Phases, Git Branches, Prerequisite Schedule).
3. **`database-schema-architect`** $\rightarrow$ emits `.specs/03_DATABASE_SCHEMA.sql` (Tables, Indexes, Zero-PII Seeds).
4. **`backend-contract-engineer`** $\rightarrow$ emits `.specs/04_API_CONTRACTS.ts` (Endpoints, Auth/RBAC, Strict DTOs).
5. **`UI-UX-Design-Engineer`** $\rightarrow$ emits `.specs/05_UI_UX_SPEC.md` (Design Tokens, Component Hierarchy, 5 Screen States).

### Stage B: Phase-by-Phase Vibe Coding Execution
Governed strictly by **`phase-state-governor`**, **`autonomous-hyper-velocity-governor`**, **`rust-systems-architect`**, **`llm-token-optimizer`**, and **`qa-test-automation-governor`**:
1. **Zero-Prompt & Parallel Tool Batching:** Execute all file reads, file writes, code edits, and test commands directly without asking conversational permission. Batch independent tool calls into single turns and use Rust-powered CLIs (`rg`, `fd`, `uv`, `typst`, `cargo`).
2. **Prerequisite Gate:** Before starting any phase, check `.specs/02_ARCHITECTURE.md` Prerequisite Schedule. If a tool, CLI, or API key is missing, alert the user with: *What is needed, Where to get it (URL/CLI), `.env` key, and Why now*.
3. **Lazy Context Slicing:** Load only the active phase's `.specs/` file(s) to minimize token cost.
4. **Verify & Clean:** Run unit/contract tests and purge temporary scratch files.
5. **GitHub Branching & Smart Skip:**
   - If `risk: standard | critical`: Commit (Sole Author, zero `Co-authored-by:`), then run `git push -u origin phase/XX-<slug>` as a clean standalone command (never chained with `&&`/`;` or varying `-C` paths) so "Always Allow" auto-approvals persist.
   - If `risk: trivial`: Skip separate remote branch; batch into the next milestone while marking `[x]` in `.agent/state.md`.
6. **Mandatory Localhost Preview Gate:** Before any deployment phase, boot `http://localhost:<PORT>`, verify HTTP 200 with zero fatal errors, and wait for user sign-off.
