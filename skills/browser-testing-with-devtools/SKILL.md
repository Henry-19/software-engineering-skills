---
name: browser-testing-with-devtools
description: >-
  Inspects live rendered DOM, console errors, network waterfalls, and performance
  traces via Chrome DevTools / Playwright. Use when verifying live localhost UIs,
  debugging runtime browser errors, or inspecting post-hydration DOM state.
license: MIT
---

# Browser Testing with DevTools

## Overview
Verifies actual browser behavior (post-hydration DOM, console, network, and layout) instead of guessing from static source code.

## When to Use
- **Use when:** Debugging client-side exceptions, inspecting live CSS/DOM layout, checking network `4xx`/`5xx`, or verifying localhost UI flows.
- **NOT for:** Pure backend API unit testing without a browser (use `test-driven-development`).

## Core Process
1. **Attach Error Interceptors First:** Capture `console.error`, uncaught `pageerror`, and HTTP `>= 400` responses before navigating (see `references/eval-cases.md`).
2. **Inspect Post-Hydration DOM:** Wait for `networkidle` or web-first semantic locators (`getByRole`, `getByLabel`), never arbitrary `waitForTimeout()`.
3. **Check Responsive Viewports:** Verify Desktop (`1440x900`) and Mobile (`375x812`) for zero horizontal overflow and interactive state transitions.
4. **Capture Evidence:** Record failing network/console payloads or DOM snapshots to pinpoint root cause.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "The TypeScript build succeeded, so the UI works." | Build checks miss hydration mismatches, runtime JS exceptions, and failed API fetches. |
| "Add `waitForTimeout(2000)` to let the page settle." | Fixed sleeps make tests flaky and slow; wait on semantic locators or network responses. |

## Red Flags

- Any `waitForTimeout()` / `sleep()` or brittle XPath/CSS nth-child selectors.
- Ignoring `console.error` or `404` asset requests during navigation.

## Verification

- [ ] Live browser run completes with `0` `console.error`, `0` `pageerror`, and `0` unexpected `5xx`/`404` responses (`references/eval-cases.md`).
