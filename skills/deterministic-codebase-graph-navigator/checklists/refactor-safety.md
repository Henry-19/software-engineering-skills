# Refactor Safety & Blast-Radius Checklist

Verify before and after modifying any shared symbol or database schema:

- [ ] **AST Determinism:** Every modified reference was traced through AST edges (`scripts/get_blast_radius.py`), not fuzzy search.
- [ ] **Caller Parity:** All transitive upstream callers identified in the blast radius have been updated and type-checked.
- [ ] **Schema & DDL Consistency:** Any database column or schema modifications are reflected across ORM models, migrations, and raw queries.
- [ ] **Dynamic Edges Flagged:** Any reflection/dynamic dispatch edges are explicitly audited and covered by runtime tests.
- [ ] **Compilation / Type Check Verification:** `tsc --noEmit`, `cargo check`, or language equivalent exits with code `0`.
