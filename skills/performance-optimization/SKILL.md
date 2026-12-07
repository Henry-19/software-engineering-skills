---
name: performance-optimization
description: >-
  Optimizes web Core Web Vitals (LCP, INP, CLS), runtime CPU/memory profiling, and
  bundle size via evidence-based measurement. Use when diagnosing slow page loads,
  high INP/LCP/CLS, bloated JS bundles, or runtime bottlenecks.
license: MIT
---

# Performance Optimization

## Overview
Improves user-perceived speed and Core Web Vitals (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`) using profiler traces and bundle analysis rather than guesswork.

## When to Use
- **Use when:** Debugging slow initial load, layout shifts, interaction lag, or oversized client bundles.
- **NOT for:** Porting Python/Node CPU hot loops to Rust FFI (use `hotspot-rust-ffi-optimizer`).

## Core Process
1. **Measure Baseline First:** Capture Lighthouse / DevTools Performance trace and bundle analyzer output before editing code (see `references/eval-cases.md`).
2. **Optimize LCP (`<= 2.5s`):** Preload critical hero image/font, eliminate render-blocking CSS/JS, and serve `avif`/`webp` with explicit dimensions.
3. **Optimize INP (`<= 200ms`) & CLS (`<= 0.1`):** Break up long main-thread tasks (`> 50ms`), debounce heavy handlers, and reserve `width`/`height` or `aspect-ratio` on media/ads.
4. **Trim Bundle:** Code-split heavy routes, replace large dependencies with native/lightweight equivalents, and verify before/after metrics.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Add `useMemo` everywhere just in case." | Premature memoization adds memory/complexity without fixing network or main-thread bottlenecks; profile first. |
| "Lazy-load the above-the-fold hero image." | Lazy-loading the LCP element delays initial paint; `eager` + `fetchpriority="high"` is required. |

## Red Flags

- Optimizing without a recorded before/after trace or bundle report.
- Missing `width`/`height` on `<img>` causing CLS spikes.

## Verification

- [ ] Before/after trace or Lighthouse report confirms `LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1` (`references/eval-cases.md`).
