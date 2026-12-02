# AppSec & DevSecOps Security Auditor

Defensive Application Security (AppSec), DevSecOps, and AI Supply-Chain auditing skill for coding agents. Combines multi-phase threat-surface mapping, automated SAST/SCA/Secret scanning (`semgrep`, `gitleaks`, `trivy`, `osv-scanner`, `rg` fallback), OWASP Web/API/Agentic Top 10 verification, and verifier-isolated false-positive pruning.

## Installation

```bash
npx skills add Henry-19/appsec-security-auditor -g
```

## Directory Structure

```text
appsec-security-auditor/
├── SKILL.md                                 # 5-phase defensive audit engine
├── README.md                                # Documentation & synthesis provenance
├── references/
│   └── security-scan-recipes.md             # Zero-install uvx/CLI & rg scan commands
└── checklists/
    └── pre-ship-security-audit.md           # Exit-gate verification checklist
```

## Synthesis Provenance ($\ge 20$ Evaluated Sources)

Synthesized from best-in-class patterns across 20+ open-source security repositories, agent skills, and industry standards:

| Cluster | Evaluated Repositories & Standards | Key Patterns Adopted | Limitations Mitigated |
| :--- | :--- | :--- | :--- |
| **Agent Security Skills** | `trailofbits/skills`, `cloudflare/security-audit-skill`, `dabit3/skill-audit`, `trailofbits/building-secure-contracts`, `semgrep/semgrep-rules` | Multi-phase structured audit, verifier isolation, `SKILL.md` prompt-injection & exfiltration scanning. | Eliminated single-pass generic reviews and false-positive noise. |
| **SAST & Taint Analysis** | `semgrep/semgrep`, `github/codeql`, `PyCQA/bandit`, `rust-lang/rust-clippy`, `eslint-plugin-security` | Language-aware sink/source taint auditing and SARIF/JSON output parsing. | Added zero-install `uvx` & `rg` fallbacks when heavy scanners are absent. |
| **Secret & Supply-Chain** | `gitleaks/gitleaks`, `trufflesecurity/trufflehog`, `aquasecurity/trivy`, `google/osv-scanner`, `rustsec/audit-db`, `anchore/syft`, `anchore/grype` | Lockfile CVE auditing, secret prefix/entropy detection, container/FS scanning. | Enforced mandatory secret redaction in audit reports and logs. |
| **Standards & IaC** | `OWASP/Top10`, `OWASP/API-Security`, `OWASP/www-project-top-10-for-large-language-model-applications`, `OWASP/ASVS`, `bridgecrewio/checkov` | Standardized CWE/CVSS v3.1 classification across Web, API, Cloud/IaC, and Agentic AI. | Unified fragmented checklists into one concise 5-phase workflow. |
