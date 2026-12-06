---
name: shipping-and-launch
description: >-
  Governs production releases with pre-launch checklists, feature-flag lifecycles,
  staged rollouts, post-launch monitoring, and instant rollback runbooks. Use when
  deploying a feature, running a release checklist, or rolling out behind feature flags.
license: MIT
---

# Shipping & Launch

## Overview
Ensures production releases ship safely behind feature flags with staged traffic ramps, live error-budget monitoring, and a tested rollback path.

## When to Use
- **Use when:** Preparing a production deploy, launching a risky feature, or planning a staged rollout/rollback.
- **NOT for:** Building Dockerfiles or CI workflows (use `docker-devops-release-architect`).

## Core Process
1. **Pre-Launch Gate:** Confirm production build, DB migrations (expand-and-contract), localhost/staging verification, and rollback command.
2. **Feature-Flag Lifecycle:** Gate risky changes behind flags; clean up stale flags once 100% rolled out (see `references/eval-cases.md`).
3. **Staged Rollout:** Deploy canary -> 10% -> 50% -> 100%, watching 5xx rate and p99 latency at each step.
4. **Rollback Trigger:** If error rate or p99 exceeds threshold, flip kill-switch / redeploy previous immutable artifact immediately.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Ship straight to 100%; we tested locally." | Prod traffic, data skew, and third-party limits expose failures only under live load. |
| "We'll write the rollback steps if something breaks." | Incidents are the worst time to invent rollback commands; verify rollback before launch. |

## Red Flags

- Deploying breaking schema drops alongside new application code in one step.
- Launching without a feature-flag kill switch or previous artifact tag.

## Verification

- [ ] Pre-launch checklist, rollback command, and post-launch SLO window verified (`references/eval-cases.md`).
