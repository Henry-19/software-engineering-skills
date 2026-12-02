# Pre-Ship Security Audit Checklist

- [ ] **Phase 1 (Recon):** Entrypoints, trust boundaries, auth mechanism, and scanner availability documented.
- [ ] **Phase 2 (Automated Scans):** Secret scan, SAST (`semgrep` or `rg` sinks), and dependency audit executed; missing tools noted with fallback used.
- [ ] **Phase 3 (OWASP Coverage):** Checked AuthZ/IDOR, SQL/Command/Path injection, crypto/hashing, file upload magic bytes, SSRF, CORS/cookies, and AI/MCP supply chain.
- [ ] **Phase 4 (Verifier Isolation):** Every reported finding verified as reachable, unmitigated, impactful, and mapped to CWE + severity.
- [ ] **Phase 5 (Safe Reporting):** All discovered secrets redacted; `Critical`/`High` findings include concrete code patches and regression test recommendations.
- [ ] **Workspace Hygiene:** Temporary scanner JSON/log artifacts deleted before completion.
