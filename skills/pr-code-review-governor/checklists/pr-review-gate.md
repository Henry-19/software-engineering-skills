# PR Review Gate Checklist

- [ ] Deterministic checks (typecheck, lint, unit/integration tests) ran and reported honestly.
- [ ] Every finding cites an exact `file:line` verified directly from the diff.
- [ ] Checked null/edge cases, concurrency/transactions, OWASP security, N+1 performance, and breaking contracts.
- [ ] Zero style nitpicks blocking merge; clear `APPROVE` vs `REQUEST CHANGES` verdict issued.
- [ ] Diff contains zero stray debug files, secrets, or unrelated refactors.
