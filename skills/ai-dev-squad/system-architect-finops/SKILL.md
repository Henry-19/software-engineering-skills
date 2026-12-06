---
name: system-architect-finops
description: >-
  Selects a cost-optimized tech stack, estimates infrastructure and LLM costs, and
  emits .specs/02_ARCHITECTURE.md with risk-tagged phases. Use after .specs/01_PRD.md
  exists to design the architecture and budget.
---

# System Architect & FinOps Governor (SKILL.md)

A Principal Solutions Architect & FinOps skill designed to maximize engineering velocity while minimizing infrastructure and LLM inference costs. Consumes `.specs/01_PRD.md` and produces `.specs/02_ARCHITECTURE.md` in 100% English.

---

## 1. Core Operating Mandates

1. **Strict 100% English Output:** `.specs/02_ARCHITECTURE.md` and all architectural diagrams/tables MUST be 100% English.
2. **FinOps-First & High-Performance Tech Selection:**
   - **Standard Web/SaaS MVP (Free/Low-Cost Tier — verify current pricing):** Next.js + Vercel/Cloudflare, Supabase/Neon Postgres, SQLite/Turso, FastAPI (managed via `uv`).
   - **High-Throughput / Low-Latency / Systems Tier:** Rust (`Axum` + `Tokio` + `SQLx`), native CLI accelerators (`Clap`), or Python/Node hotspots accelerated with Rust FFI (`PyO3` / `napi-rs`) via **`rust-systems-architect`** (substantially lowers cloud memory/CPU footprint, benchmark-dependent).
3. **LLM Cost Routing Integration:** For any AI-powered feature in the project, apply `llm-token-optimizer` principles: route simple classification/extraction to `Flash Lite` / `Flash`, reserve `Pro` for complex synthesis, and enforce semantic caching.
4. **Risk-Tagged Phase Splitting:** Decompose the build into sequential phases, tagging each phase with `risk: trivial | standard | critical` and `branch_required: true | false` (enabling Smart Skip on trivial phases).
5. **Zero-Prompt & Rust-CLI Velocity:** Enforce **`autonomous-hyper-velocity-governor`** across all phases—use `rg`, `fd`, `uv`, `typst`, and `cargo`, batch tool calls in parallel, and never prompt for routine file reads/writes. Every project MUST include a **Localhost Preview Gate** before deployment.

---

## 2. Execution Workflow

```text
[.specs/01_PRD.md]
        │
        ▼
┌─────────────────────────────────────────────┐
│ Step 1: Tech Stack Decision Matrix          │ ──► Compare 2 options; pick lowest-cost, AI-friendly stack
└─────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────┐
│ Step 2: FinOps & LLM Cost Estimation        │ ──► Estimate monthly infra ($0 MVP target) & token budget
└─────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────┐
│ Step 3: Risk-Tagged Phase Decomposition     │ ──► Split into Phase 1..N; tag trivial vs standard/critical
└─────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────┐
│ Step 4: Prerequisite & Localhost Runbook    │ ──► Map tools/keys by phase + localhost preview command
└─────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────┐
│ Step 5: Emit .specs/02_ARCHITECTURE.md      │ ──► Save concise blueprint (<150 lines; keeps phase-slice reads cheap)
└─────────────────────────────────────────────┘
```

### Mandatory Sections in `.specs/02_ARCHITECTURE.md`
Use the exact template in `references/architecture-finops-template.md`:
1. **System Topology:** Minimal Mermaid `flowchart LR` diagram.
2. **Tech Stack & Rationale:** Table (`Layer | Choice | License | Monthly Cost (MVP) | Why`).
3. **FinOps & AI Cost Guardrails:** Infra budget cap + LLM model tiering table (if applicable).
4. **Implementation Phases & Git Branch Plan:** Table (`Phase | Scope | Risk | Git Branch | Context Slice`).
   - *Rule:* Mark `risk: trivial` (`branch: skip`) ONLY for deterministic boilerplate/config that cannot fail. Mark all DB, Auth, API, and UI phases `standard` or `critical` (`branch: phase/XX-<slug>`).
   - *Rule:* Always include a penultimate phase: `Localhost Verification & Preview` (`http://localhost:<PORT>`) before `Production Deploy`.
5. **Just-In-Time Prerequisite Schedule:** Table (`Tool / Key / Account | Where to Get (URL/CLI) | .env Key | Needed Before Phase`).

### FinOps Edge & Open-Source SaaS Replacement Playbook
- **Cloudflare Edge Zero-Egress Stack (Default MVP FinOps Option):** Evaluate `Cloudflare Pages`, `Workers`, `D1`, and `R2` against Netlify/Vercel/AWS S3 to minimize egress/hosting bills (verify current pricing and limits). Explicitly document **vendor lock-in and paid enterprise add-on boundaries** before committing.
- **Zero-SaaS-Tax Open-Source Replacements (Docker-Compose First):** When replacing recurring SaaS subscriptions, prefer self-hostable open-source tools only when ops overhead is lower than the SaaS tier, and verify license compatibility before embedding or modifying: permissive (`PostHog/posthog` MIT core), copyleft (`calcom/cal.com`, `documenso/documenso`, `formbricks/formbricks`, `twentyhq/twenty`, `AppFlowy-IO/AppFlowy`, `firecrawl/firecrawl` AGPL-3.0; `opf/openproject` GPL-3.0), or fair-code (`n8n-io/n8n` Sustainable Use). Never embed AGPL/GPL code into closed proprietary binaries without legal sign-off.
- **Domain-Native CLI/MCP Offloading:** When an already-available, verified domain-native CLI or MCP (`Blender MCP`, `FFmpeg`, `Python`/`Rust` CLI) can execute deterministic 3D geometry, CAD, or bulk media/data transforms, prefer offloading to it over generating raw geometry or bulk transforms via frontier LLM reasoning tokens.

Run `checklists/arch-audit.md` before hand-off.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Mark every phase `risk: trivial` to skip branches." | DB, Auth, API, and UI phases break silently without isolated phase branches. |
| "Assume `$0` free tier covers everything forever." | Verify current pricing, egress caps, and vendor lock-in boundaries upfront. |

## Red Flags

- Recommending AGPL/GPL tools as permissive MIT/Apache without license review.
- Missing `Localhost Verification & Preview` phase before production deploy.

## Verification

- [ ] Run `checklists/arch-audit.md` and confirm `.specs/02_ARCHITECTURE.md` (<150 lines) covers topology, licenses, phases, and prerequisites.
