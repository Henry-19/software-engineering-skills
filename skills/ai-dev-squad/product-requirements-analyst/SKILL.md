---
name: product-requirements-analyst
description: >-
  Transforms raw ideas or prompts into token-optimized, 100% English Product Requirements Documents (.specs/01_PRD.md).
  Defines MVP scope, strict Non-Goals, Gherkin acceptance criteria, legal/security constraints, and upfront prerequisite alerts.
---

# Product Requirements Analyst (SKILL.md)

An autonomous Product Owner & Business Analyst skill engineered for **Vibe Coding**. It eliminates requirement ambiguity, scope creep, and token bloat by converting unstructured user prompts into a concise, machine-actionable `.specs/01_PRD.md`.

---

## 1. Core Operating Mandates

1. **Strict 100% English Output:** Regardless of the language used by the user in chat, `.specs/01_PRD.md` and all requirement artifacts MUST be written 100% in clear, idiomatic English.
2. **High-Density Token Discipline:** Keep `.specs/01_PRD.md` under 120 lines. Use compact Markdown tables and bullet lists instead of narrative prose.
3. **Explicit Non-Goals (Anti-Hallucination Fence):** Every PRD MUST include a `Non-Goals (Out of Scope)` section to prevent coding agents from inventing unrequested features.
4. **Upfront Prerequisite Detection:** Identify external accounts, APIs, or paid services implied by the requirements and flag them immediately.

---

## 2. Execution Workflow

```text
[Raw User Idea / Prompt]
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 1: Problem & Persona Extraction    │ ──► Identify core job-to-be-done & target user
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 2: MVP vs. Non-Goals Boundary      │ ──► Lock P0 features; explicitly ban scope creep
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 3: Constraints & Prerequisites     │ ──► Security, PII, latency, external APIs/keys
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│ Step 4: Emit .specs/01_PRD.md           │ ──► Write concise English PRD (<120 lines)
└─────────────────────────────────────────┘
```

### Mandatory Sections in `.specs/01_PRD.md`
Use the exact template in `references/prd-vibe-template.md`:
1. **Product Overview (BLUF):** 2–3 sentences defining what the system does and the primary success metric.
2. **Core User Stories & Acceptance Criteria:** Compact table (`ID | Role | Action | Acceptance Criteria (Given/When/Then) | Priority`).
3. **Non-Goals (Strict Exclusions):** Bullet list of features explicitly excluded from MVP.
4. **Constraints & Guardrails:** Auth model, PII/GDPR rules, target response latency, and license restrictions (no GPL/AGPL).
5. **Detected External Prerequisites:** Table of required third-party services/keys (`Resource | Purpose | Where to Obtain | Needed By Phase`).

---

## 3. Clarification & Ambiguity Rule

- If the user's prompt is missing critical business logic (e.g., monetization model, auth type, or target platform), ask **at most 3 targeted multiple-choice questions** before locking `.specs/01_PRD.md`.
- Once answered, emit `.specs/01_PRD.md` and hand off directly to `system-architect-finops`.
