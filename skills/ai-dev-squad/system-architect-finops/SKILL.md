---
name: system-architect-finops
description: >-
  Designs cost-optimized system architecture, selects the optimal tech stack, estimates Cloud and LLM token costs,
  splits implementation into risk-tagged phases (with GitHub branching & Smart Skip flags), and maps just-in-time prerequisites.
---

# System Architect & FinOps Governor (SKILL.md)

A Principal Solutions Architect & FinOps skill designed to maximize engineering velocity while minimizing infrastructure and LLM inference costs. Consumes `.specs/01_PRD.md` and produces `.specs/02_ARCHITECTURE.md` in 100% English.

---

## 1. Core Operating Mandates

1. **Strict 100% English Output:** `.specs/02_ARCHITECTURE.md` and all architectural diagrams/tables MUST be 100% English.
2. **FinOps-First & High-Performance Tech Selection:**
   - **Standard Web/SaaS MVP ($0 Tier):** Next.js + Vercel/Cloudflare, Supabase/Neon Postgres, SQLite/Turso, FastAPI (managed via `uv`).
   - **High-Throughput / Low-Latency / Systems Tier:** Rust (`Axum` + `Tokio` + `SQLx`), native CLI accelerators (`Clap`), or Python/Node hotspots accelerated with Rust FFI (`PyO3` / `napi-rs`) via **`rust-systems-architect`** (cuts cloud memory/CPU footprint by 70%–90%).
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
│ Step 5: Emit .specs/02_ARCHITECTURE.md      │ ──► Save concise blueprint (<150 lines)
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
- **Cloudflare Edge Zero-Egress Stack (Default MVP FinOps Option):** Evaluate `Cloudflare Pages` ($0 static hosting), `Workers` (sub-2ms edge compute), `D1` (edge SQLite), and `R2` (zero-egress object storage) against Netlify/Vercel/AWS S3 to cut hosting/egress bills up to ~80%. Explicitly document **vendor lock-in and paid enterprise add-on boundaries** before committing.
- **Zero-SaaS-Tax Open-Source Replacements (Docker-Compose First):** When replacing recurring SaaS subscriptions, prefer vetted MIT/Apache self-hostable tools (`n8n-io/n8n` for Zapier, `PostHog/posthog` for Mixpanel, `calcom/cal.com` for Calendly, `documenso/documenso` for DocuSign, `formbricks/formbricks` for Typeform, `twentyhq/twenty` for Salesforce, `AppFlowy-IO/AppFlowy` for Notion, `opf/openproject` for Asana/Jira, `firecrawl/firecrawl` for web-to-Markdown)—only when self-hosting ops overhead is lower than the SaaS tier.
- **Domain-Native CLI/MCP Offloading:** When an already-available, verified domain-native CLI or MCP (`Blender MCP`, `FFmpeg`, `Python`/`Rust` CLI) can execute deterministic 3D geometry, CAD, or bulk media/data transforms, prefer offloading to it over generating raw geometry or bulk transforms via frontier LLM reasoning tokens.
