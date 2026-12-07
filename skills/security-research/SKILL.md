---
name: security-research
description: >-
  Performs deep defensive security research: threat modeling (STRIDE), MITRE ATT&CK
  mapping, vulnerability triage, and binary/code reverse-engineering. Use when threat
  modeling an architecture, triaging a CVE/advisory, or analyzing exploit paths.
license: MIT
---

# Security Research

## Overview
Provides structured, defensive threat modeling, vulnerability triage, and attack-surface analysis beyond automated SAST/SCA scanning.

## When to Use
- **Use when:** Running STRIDE threat modeling, mapping MITRE ATT&CK techniques, triaging CVEs/advisories, or auditing complex auth/crypto/parser code.
- **NOT for:** Routine repository Semgrep/Gitleaks/Trivy runs alone (use `appsec-security-auditor`).

## Core Process
1. **Model Assets & Trust Boundaries:** Diagram data flows, entry points, and privilege boundaries (see `references/eval-cases.md`).
2. **STRIDE & MITRE ATT&CK Mapping:** Enumerate Spoofing, Tampering, Repudiation, Information Disclosure, DoS, and Elevation of Privilege per boundary.
3. **Reachability Triage:** Prove whether a reported CVE or sink is reachable from untrusted input (separate theoretical findings from exploitable paths).
4. **Defensive Remediation:** Deliver prioritized mitigations with regression tests and zero offensive misuse against unauthorized targets.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Trust the scanner's Critical label without checking reachability." | Unreachable CVEs waste engineering time while reachable medium flaws get ignored. |
| "Skip threat modeling; we already run Semgrep." | SAST misses architectural design flaws (IDOR, privilege escalation, replay). |

## Red Flags

- Reporting theoretical vulnerabilities without reachability or trust-boundary analysis.
- Running active exploit probes against unauthorized third-party systems.

## Verification

- [ ] Trust boundaries, STRIDE findings, reachable `file:line` paths, and remediation tests are documented (`references/eval-cases.md`).
