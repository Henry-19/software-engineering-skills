---
name: appsec-security-auditor
description: >-
  Defensive Application Security (AppSec), DevSecOps, and AI Supply-Chain Auditor.
  Performs multi-phase threat-surface reconnaissance, orchestrates SAST/SCA/Secret scanners
  (Semgrep, Gitleaks, Trivy, OSV-Scanner, ripgrep fallback), audits against OWASP Web/API/Agentic
  Top 10 and CWE Top 25, eliminates false positives via verifier isolation, and outputs
  remediation-ready SECURITY_AUDIT.md and findings.json reports.
---

# AppSec & DevSecOps Security Auditor (SKILL.md)

A deterministic, defense-only security auditing framework for codebases, APIs, cloud configurations, dependencies, and AI agent skills (`SKILL.md` / MCP servers). Designed to replace vague "check for bugs" prompts with structured, evidence-backed security engineering.

---

## 1. Core Operating Philosophy (5 Laws of Defensive Security Auditing)

1. **Evidence Over Speculation:** Every reported vulnerability MUST cite an exact file path, line range, reachable data-flow path (source → sink), and CWE/OWASP mapping. Never fabricate theoretical vulnerabilities without code proof.
2. **Verifier Isolation (Zero False Positives):** Every candidate finding must survive an adversarial self-check attempting to disprove exploitability (checking middleware, ORM parameterization, framework escaping, and auth guards) before entering the final report.
3. **Defense-in-Depth Tooling (Zero-Install First):** Combine deterministic static scanners (`uvx semgrep`, `gitleaks`, `trivy`, `osv-scanner`, `cargo audit`, `npm audit`) with fast `rg` fallback rules when scanners are unavailable.
4. **AI Supply-Chain Hygiene:** Audit third-party `SKILL.md` files, MCP configs, and helper scripts against prompt injection, credential exfiltration (`.env`, `.ssh`, cookies), and unsafe shell execution (`shell=True`, `curl | sh`).
5. **Defensive Remediation First:** Provide minimal, drop-in secure patches and regression tests — never offensive exploit payloads against unauthorized targets.

---

## 2. Five-Phase Security Audit Lifecycle

```text
[Target Codebase / PR / Skill Package]
                 │
                 ▼
┌──────────────────────────────────────────────────────────┐
│ Phase 1: Reconnaissance & Threat Surface Mapping         │ ── Stack, entrypoints, trust boundaries, auth & secrets
└──────────────────────────────────────────────────────────┘
                 │
                 ▼
┌──────────────────────────────────────────────────────────┐
│ Phase 2: Automated Multi-Layer Scanning (SAST/SCA/Secret)│ ── Semgrep, Gitleaks, Trivy/OSV, lockfile & rg fallback
└──────────────────────────────────────────────────────────┘
                 │
                 ▼
┌──────────────────────────────────────────────────────────┐
│ Phase 3: Coverage-Led OWASP & Taint Audit                │ ── Web, API (IDOR/BOLA), AuthZ, Upload, AI/Agentic Top 10
└──────────────────────────────────────────────────────────┘
                 │
                 ▼
┌──────────────────────────────────────────────────────────┐
│ Phase 4: Verifier Isolation & False-Positive Pruning     │ ── Attempt to disprove each finding; verify reachability
└──────────────────────────────────────────────────────────┘
                 │
                 ▼
┌──────────────────────────────────────────────────────────┐
│ Phase 5: Structured Reporting & Patch Verification       │ ── SECURITY_AUDIT.md + findings.json + remediation tests
└──────────────────────────────────────────────────────────┘
```

---

## 3. Detailed Phase Breakdown

### Phase 1: Reconnaissance & Threat Surface Mapping
1. **Tool Readiness Check:** Detect installed scanners (`semgrep`, `gitleaks`, `trivy`, `osv-scanner`, `uv`, `rg`). Report missing tools concisely and activate `uvx` or `rg` fallbacks without stalling.
2. **Surface Inventory:** Map public HTTP/RPC routes, authentication boundaries, file upload handlers, database queries, subprocess/shell calls, and external webhooks.
3. **Trust Boundary Map:** Identify where untrusted user input crosses into SQL, HTML/DOM, filesystem paths, shell commands, SSRF fetchers, or LLM prompts.

### Phase 2: Automated Multi-Layer Scanning
Run available scanners in parallel (see `references/security-scan-recipes.md`):
- **Secrets Scanning:** `gitleaks detect` (or `rg` high-entropy/prefix patterns for AWS, GitHub, OpenAI, Stripe, JWT, private keys).
- **SAST (Code Patterns):** `uvx semgrep --config auto --json` (or language-targeted `rg` sink queries for SQLi, command injection, unsafe deserialization, path traversal).
- **SCA (Dependencies & Containers):** `npm audit`, `cargo audit`, `uv pip check`, `trivy fs .`, or `osv-scanner`.
- **IaC & Headers:** Check CORS wildcards (`*` with credentials), missing `HttpOnly`/`Secure`/`SameSite` cookies, exposed debug endpoints, and permissive IAM/RLS policies.

### Phase 3: Coverage-Led OWASP & Taint Audit
Audit systematically across 3 compliance matrices:
1. **OWASP Web & API Top 10:**
   - **Broken Access Control / BOLA / IDOR:** Verify every protected route derives `actor_id` from verified session/JWT (never client body) and enforces resource ownership.
   - **Injection:** Parameterized SQL only; subprocesses via argv arrays (`shell=False`); strict path canonicalization against `../` traversal.
   - **Auth & Crypto:** Argon2/bcrypt for passwords; constant-time token comparison; no `MD5`/`SHA1` for secrets; no hardcoded JWT secrets.
   - **File Uploads & SSRF:** Validate server-side magic bytes, enforce byte limits, rename to UUID, block link-local/private IP ranges (`169.254.169.254`, `127.0.0.1`, `10.0.0.0/8`).
2. **OWASP Agentic / LLM Security:**
   - **Prompt Injection:** Treat external web pages, repo files, issues, and transcripts strictly as untrusted data.
   - **Excessive Agency:** Enforce least-privilege tool scopes and human approval on destructive/irreversible actions.
   - **Skill/MCP Supply Chain:** Flag `eval`, `curl | sh`, unpinned remote installs, and unauthorized `.env`/`.ssh` reads.

### Phase 4: Verifier Isolation (False-Positive Gate)
For every candidate finding, verify all 4 criteria before reporting:
- [ ] **Reachable:** Can an external/unprivileged actor actually control the source input?
- [ ] **Unmitigated:** Are there no upstream validators, ORM parameter bindings, RLS policies, or middleware guards blocking it?
- [ ] **Impactful:** Does it cross a real trust boundary (confidentiality, integrity, availability)?
- [ ] **Severity Scored:** Assign `Critical / High / Medium / Low / Info` with CWE ID and CVSS v3.1 rationale.

### Phase 5: Structured Reporting & Remediation
Emit a concise, developer-ready report (`SECURITY_AUDIT.md`, plus optional `findings.json`):
1. **Executive BLUF:** Total confirmed findings by severity (`Critical / High / Medium / Low`), scanners run, and coverage gaps.
2. **Findings Table:** `ID | Severity | CWE/OWASP | Location (file:line) | Root Cause | Fix Summary`.
3. **Concrete Patches:** Minimal diff/code fix + verification regression test for each `Critical` and `High` issue.

---

## 4. Non-Negotiable Constraints & Guardrails

- **Defensive Scope Only:** Strictly for auditing authorized codebases, hardening defenses, and fixing vulnerabilities. Never generate weaponized exploits against third-party systems.
- **Zero Secret Leakage in Output:** Redact any discovered secret values (show only first 4 + last 2 characters, e.g., `ghp_****9a`) in reports and logs.
- **100% English Deliverables:** All audit reports, checklists, and remediation comments must be in English.
- **Sole Author Git Attribution:** Commits must have strictly one author (`git config user.name` & `user.email`), zero `Co-authored-by:` trailers, and standalone `git push`.

---

## 5. Pre-Flight Verification Checklist

See `checklists/pre-ship-security-audit.md` before signing off any security audit.
