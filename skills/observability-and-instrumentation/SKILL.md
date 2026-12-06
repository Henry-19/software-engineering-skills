---
name: observability-and-instrumentation
description: >-
  Implements structured JSON logging, RED/USE metrics, OpenTelemetry tracing, and
  symptom-based alerting with PII scrubbing. Use when adding telemetry, debugging
  production latency, or setting up monitoring and alerts.
license: MIT
---

# Observability & Instrumentation

## Overview
Equips services with actionable telemetry (structured logs, RED/USE metrics, OpenTelemetry traces, and symptom-based alerts) while stripping PII and secrets from logs.

## When to Use
- **Use when:** Adding logging, metrics, distributed tracing, or alerting to an API, worker, or frontend.
- **NOT for:** Analyzing Antigravity agent token telemetry (use `telemetry-self-improvement`).

## Core Process
1. **Structured JSON Logs:** Emit single-line JSON logs with `timestamp`, `level`, `service`, `trace_id`, `request_id`, and `duration_ms`; mask PII/tokens before logging.
2. **RED & USE Metrics:** Track **RED** (Rate, Errors, Duration) on request services and **USE** (Utilization, Saturation, Errors) on queues/DBs/CPUs (see `references/eval-cases.md`).
3. **OpenTelemetry Tracing:** Propagate W3C `traceparent` headers across HTTP/queue boundaries.
4. **Symptom-Based Alerting:** Alert on user-facing SLO burn (error rate, p99 latency), not noisy CPU spikes.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Use `console.log('error', err)` for now." | Unstructured strings cannot be aggregated or correlated by `trace_id` in production. |
| "Log the full request payload to debug faster." | Request payloads leak passwords, JWTs, and PII into log storage. |

## Red Flags

- Logging `Authorization` headers, API keys, or unmasked PII.
- Alert rules firing on raw CPU % instead of error rate / latency SLOs.

## Verification

- [ ] Logs emit valid JSON with `trace_id` and zero secrets/PII; health/metrics endpoints verified (`references/eval-cases.md`).
