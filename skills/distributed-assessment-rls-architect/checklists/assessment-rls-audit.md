# Pre-Ship Audit Checklist: Distributed Assessment & PostgreSQL RLS Architect

## 1. Structural & Linguistic Integrity
- [ ] **1. Canonical Naming:** Directory name matches `name: distributed-assessment-rls-architect` in `SKILL.md`.
- [ ] **2. YAML Frontmatter:** Valid `name` and concise `description` present at top of `SKILL.md`.
- [ ] **3. Mandatory Documentation:** `README.md` contains overview, directory structure, synthesis provenance table, and usage guide.
- [ ] **4. Modular Organization:** SQL/TypeScript templates are separated into `references/rls-cas-outbox-patterns.md` (`SKILL.md` < 250 lines).
- [ ] **5. 100% English Standard:** Zero non-English characters across all skill files.
- [ ] **6. High Information Density:** Zero conversational filler or fluff.

## 2. Governance & Resource Hygiene
- [ ] **7. Sole Author Git Policy:** Strictly one git author (`git config user.name` / `user.email`); zero `Co-authored-by:` trailers.
- [ ] **8. Permissive Licenses:** Only MIT/Apache-2.0/BSD dependencies (`pg`, `zod`, `bullmq`).
- [ ] **9. Anti-Bottleneck Resource Caps:** Connection pools (`max <= 5` locally), `pool.on('error')` listeners, and bounded worker concurrency configured.

## 3. Domain & Security Verification
- [ ] **10. Restricted-Role RLS Verification:** Verified `rolsuper = false`, `rolbypassrls = false`, and transaction-local `set_config(..., true)` cleanup.
- [ ] **11. CAS Autosave & Private Answer Keys:** Answer keys isolated in `assessment_private`; autosave locks sorted rows per attempt and enforces `baseVersion`.
- [ ] **12. Durable Receipt & Outbox Reconciliation:** Submission commits receipt + outbox in 1 TX; post-run reconciliation confirms `attempts === receipts === outbox_events`.
