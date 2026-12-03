# Release Readiness Audit Checklist

- [ ] `.dockerignore` excludes `.git`, `.env*`, `node_modules`, `.venv`, and build artifacts.
- [ ] Multi-stage `Dockerfile` uses pinned base images, cache-optimal copy order, and non-root `USER`.
- [ ] Zero secrets baked into `ENV`, `ARG`, or image layers.
- [ ] `HEALTHCHECK` and graceful `SIGTERM` handling verified locally via `docker compose`.
- [ ] `trivy image` / CI security checks passed and rollback command documented.
