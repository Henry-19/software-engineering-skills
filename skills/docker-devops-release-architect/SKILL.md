---
name: docker-devops-release-architect
description: >-
  Production containerization, CI/CD, and safe release architect. Designs minimal
  multi-stage Dockerfiles, hardened non-root containers, Docker Compose stacks,
  GitHub Actions pipelines, container debugging workflows, and zero-downtime
  rollback-ready deployments.
---

# Docker, DevOps & Safe Release Architect (SKILL.md)

Engineers lean, reproducible, security-hardened container builds and automated CI/CD release pipelines with fast layer caching, deterministic health checks, and instant rollback paths.

---

## 1. Core Operating Philosophy (5 Laws of Production DevOps)

1. **Minimal Multi-Stage Images:** Separate build toolchains from runtime images (distroless, `alpine`, or `slim`) to cut image size by 60–90% and shrink CVE surface.
2. **Non-Root & Least-Privilege by Default:** Never run application processes as `root` inside containers; drop unused Linux capabilities and pin base image versions/digests.
3. **Cache-Optimal Layer Ordering:** Copy dependency manifests (`package-lock.json`, `Cargo.toml`, `pyproject.toml`/`uv.lock`) and install dependencies BEFORE copying application source code.
4. **Immutable Artifacts & Zero Secrets in Layers:** Build once, promote across environments via runtime env vars/secrets — never bake `.env` or API keys into `Dockerfile` `ENV`/`ARG` or image layers.
5. **Healthchecks & Instant Rollback:** Every service must expose a real `/health` readiness probe, graceful `SIGTERM` shutdown, and a documented one-command rollback path.

---

## 2. Four-Gate DevOps & Release Pipeline

```text
[Application Codebase]
         │
         ▼
┌────────────────────────────────────────────────────────┐
│ Gate 1: Container & Build Hygiene                      │ ── .dockerignore, multi-stage Dockerfile, non-root USER
└────────────────────────────────────────────────────────┘
         │
         ▼
┌────────────────────────────────────────────────────────┐
│ Gate 2: Local Compose & Health Verification            │ ── docker compose up, healthcheck, Trivy image scan
└────────────────────────────────────────────────────────┘
         │
         ▼
┌────────────────────────────────────────────────────────┐
│ Gate 3: CI/CD Pipeline (GitHub Actions)                │ ── Lint/Test/Build matrix, cache, SARIF/Trivy gate
└────────────────────────────────────────────────────────┘
         │
         ▼
┌────────────────────────────────────────────────────────┐
│ Gate 4: Safe Release & Rollback Runbook                │ ── Tagged artifact, migration order, rollback verified
└────────────────────────────────────────────────────────┘
```

---

## 3. Production Standards

### 3.1 Dockerfile Best Practices
- Always create a strict `.dockerignore` excluding `.git`, `node_modules`, `.venv`, `target`, `.env*`, and test artifacts.
- Pin explicit base tags (`node:22-alpine`, `python:3.12-slim`, `rust:1.85-slim` + `gcr.io/distroless/cc-debian12`).
- Use `uv` for Python builds, `npm ci --omit=dev` for Node.js, and `cargo build --release` for Rust.
- End every runtime stage with a dedicated non-root `USER` and `HEALTHCHECK`.

### 3.2 Container Debugging Playbook
1. **Build failures / slow builds:** Inspect layer cache misses, context upload size (`.dockerignore`), and BuildKit logs (`docker build --progress=plain`).
2. **CrashLoop / exit non-zero:** Inspect `docker logs --tail 100`, exit code (`137` = OOMKill, `139` = segfault, `127` = missing binary/CRLF shebang), and resource limits.
3. **Networking / DNS:** Verify shared Compose network, internal service hostname vs `localhost`, and bound interface (`0.0.0.0`, never `127.0.0.1` inside containers).

### 3.3 Security & Release Hygiene
- Scan built images via `trivy image --severity HIGH,CRITICAL <image>` before publishing.
- Run expand-and-contract DB migrations before rolling out incompatible code; never mix destructive schema drops with a first deploy.
- **Sole Author Git Attribution:** Commits must have strictly one author (`git config user.name` & `user.email`), zero `Co-authored-by:` trailers, and standalone `git push`.

See `checklists/release-readiness-audit.md` before deploying.
