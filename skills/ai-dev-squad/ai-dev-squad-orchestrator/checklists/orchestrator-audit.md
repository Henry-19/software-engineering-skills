# AI Dev Squad Orchestrator Audit Checklist

Verify before closing Stage A or Stage B:

- [ ] Stage A emitted all 5 spec files (`.specs/01_PRD.md` through `.specs/05_UI_UX_SPEC.md`) in 100% English.
- [ ] `.agent/state.md` is initialized and synchronized with current phase status.
- [ ] All required phase prerequisites (CLIs, `.env` keys, DBs) were alerted before entering dependent phases.
- [ ] Every `risk: standard | critical` phase passed tests and used standalone sole-author git commit + push.
- [ ] Localhost preview gate (`http://localhost:<PORT>`) verified with HTTP 200 and zero fatal console/network errors before deployment.
