# Eval Cases — observability-and-instrumentation

1. **Scenario:** Developer logs `req.headers` and `req.body` on `/api/login` failures.
   - **RED:** Passwords and session cookies land in plaintext logs.
   - **GREEN:** Structured JSON logger redacts `password`, `token`, and `authorization`, keeping `trace_id` and `status`.
