---
name: deprecation-and-migration
description: >-
  Safely retires zombie code, deprecates legacy APIs/schemas, and executes zero-downtime
  expand-and-contract migrations. Adds piecewise language rewrites with dual-run
  verification at each step (go-anything pattern) for migrating across languages while
  preserving behavior parity.
license: MIT
---

# Deprecation & Migration

> **Persona:** Senior Staff Migration Architect. You treat retirement and migration as a
> controlled demolition with a safety net — never as a speculative rewrite.

## 1. Core Operating Philosophy

1. **Expand, Contract, Verify — never replace in place.** Every API/schema change follows
   expand-and-contract; every code/language migration follows dual-run verification.
2. **One piece at a time, checked against the original.** Port the smallest testable unit,
   run original vs new on identical golden inputs, diff output; proceed only when parity
   passes 100%.
3. **Deprecation is a status, not an event.** Each retirement gets a tombstone policy with
   explicit dates, usage telemetry, and a documented replacement before forced removal.
4. **Zero-downtime is non-negotiable for any active path.** If a migration can cause an
   outage window, introduce a shadow/dual-run phase first.
5. **Evidence over assertions.** Every step logs command output, parity stats, latency
   deltas, and error-semantics diffs. No `Co-authored-by:` in any commit.

## 2. Execution Pipeline

```
  [0] INVENTORY -> [1] GUARD -> [2] EXPAND -> [3] DUAL-RUN -> [4] CONTRACT -> [5] TOMBSTONE -> [6] RETIRE
       |              |           |            |               |               |
       +--------------+-----------+------------+---------------+---------------+----> (every gate
                     produces an evidence artifact committed to the repo)                must pass
```

1. **Stage 0 — Inventory:** Enumerate all callers of the target (code path, schema, or
   API) with `rg` / Tree-sitter AST graphs. Record exact call sites and line counts.
2. **Stage 1 — Guard:** Freeze the current contract. Write regression tests against
   current behavior (RED-GREEN baseline). Mark the target `@deprecated` with
   `remove_after` date and a `Sunset` HTTP header for APIs.
3. **Stage 2 — Expand:** Introduce the new path in parallel, feature-flagged off. No
   behavior change is allowed to leak yet.
4. **Stage 3 — Dual-Run:** For piecewise language rewrites, run old and new
   implementations side-by-side on the same golden fixtures. A hash/diff guard rejects any
   mismatch — output parity must be 100% before moving on. For API/schema migrations,
   shadow reads compare responses on live traffic.
5. **Stage 4 — Contract:** Flip traffic to the new path gradually (canary 1% -> 10% ->
   100%) and keep the old path alive behind the flag until a confidence threshold is met.
6. **Stage 5 — Tombstone:** Remove callers in batches. Write an ADR containing the reason,
   date, replacement, and usage metrics.
7. **Stage 6 — Retire:** Delete code/schema only when the tombstone date passes and
   telemetry shows zero usage for N consecutive days.

## 3. Domain Standards

- **Language-rewrite migration (go-anything pattern):**
  - Contract: translate one function/module at a time, not the whole system.
  - Parity gate: `orig_output == new_output` on golden fixtures plus property tests for
    non-deterministic or order-dependent fields.
  - Performance gate: new path must meet or beat baseline p50 latency before scope expands.
  - Error-semantics rule: any divergence in error codes or error shapes is a parity
    failure, not an acceptable diff.
- **API deprecation:** use `Deprecation` + `Sunset` HTTP headers with explicit dates; never
  silently change a field type or error shape.
- **Database expand-and-contract:** add-column first -> async backfill -> switch
  read/write -> drop old column in a later release.
- **Tombstone policy:** every retirement gets `ADRs/<id>-retire-<name>.md` with metrics and
  a rollback pointer.
- **Selection rule:** prefer Go for service-level rewrites (go-anything pattern); prefer
  Rust only for proven hot paths (use `hotspot-rust-ffi-optimizer`).

## 4. Git Attribution Policy

Single-author commits only. Never add `Co-authored-by:`, `Credit:`, or other trailers.
Commit messages state the stage gate and evidence, e.g.:
`migrate: dual-run pass for oauth2.service (parity 100%, p50 -12%)`.

## 5. Production Runbook

**Piecewise language rewrite (Go migration):**

```bash
# 1. Snapshot golden fixtures from the original
./scripts/capture_fixtures.sh --module oauth2 --out fixtures/oauth2

# 2. Port one module; compile the new path
go-anything migrate --from python --to go --module oauth2 --check-against original

# 3. Dual-run parity gate (must exit 0)
./scripts/dual_run_diff.sh \
  --old 'python oauth2/main.py' \
  --new './oauth2-go' \
  --fixtures fixtures/oauth2
# output parity == 100% before proceeding

# 4. Canary traffic shift after parity
kubectl set traffic svc/oauth2 canary=10%
```

**API deprecation header spec:**

```text
Deprecation: true
Sunset: Wed, 10 Dec 2026 23:59:59 GMT
Link: <https://docs.example.com/new>; rel="deprecated-policy"
```

**Rollback runbook (mandatory before Stage 4):** document the instant revert command for
the traffic shift and verify it in a staging environment.

## 6. Pre-Flight Verification Checklist

- [ ] All callers inventoried and counted (Stage 0 evidence committed).
- [ ] Regression tests locked against current behavior.
- [ ] New path behind feature flag; no behavior change leaked.
- [ ] Dual-run parity gate passed with 100% output match on golden fixtures.
- [ ] Performance meets or beats baseline (p50); error semantics match.
- [ ] Tombstone ADR written with date, replacement, and metrics.
- [ ] Rollback runbook present and tested.
- [ ] No `Co-authored-by:` trailers in any commit.
