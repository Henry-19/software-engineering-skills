---
name: accessibility-engineering
description: >-
  Audits and remediates web UIs against WCAG 2.2 AA using axe-core, pa11y, keyboard
  navigation, focus management, and screen-reader semantics. Use when building or
  auditing UI accessibility, ARIA, keyboard support, or WCAG compliance.
license: MIT
---

# Accessibility Engineering

## Overview
Ensures web interfaces work for keyboard-only and screen-reader users and meet WCAG 2.2 Level AA contrast, focus, and semantic requirements.

## When to Use
- **Use when:** Auditing or fixing WCAG 2.2 AA compliance, keyboard navigation, ARIA attributes, or contrast ratios.
- **NOT for:** Visual brand aesthetics or layout styling alone (use `ui-ux-design-engineer`).

## Core Process
1. **Automated Scan First:** Run `axe-core` / `pa11y` against rendered routes (never raw unhydrated HTML) to catch contrast, missing labels, and invalid ARIA (see `references/eval-cases.md`).
2. **Semantic HTML Over ARIA:** Use native `<button>`, `<a href>`, `<label for>`, `<dialog>`, and heading hierarchy (`<h1>`–`<h3>`) before adding custom `role=`/`aria-*`.
3. **Keyboard & Focus Order:** Verify full `Tab`/`Shift+Tab`, `Enter`/`Space` activation, `Escape` dismissal, visible `:focus-visible` rings, and focus restoration when modals close.
4. **Target Size & Contrast:** Enforce `>= 4.5:1` body contrast (`>= 3:1` large text/UI) and WCAG 2.2 minimum target size (`24x24px` CSS minimum; `44x44px` touch target).

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Use a `<div onClick>` and style it like a button." | `<div>` lacks keyboard focus, Enter/Space handling, and screen-reader role; use `<button>`. |
| "Skip `:focus-visible` outline; it looks cleaner." | Removing focus indicators breaks keyboard navigation completely; style a high-contrast ring. |

## Red Flags

- Clickable `<div>`/`<span>` elements without native `<button>` or keyboard handlers.
- Icon-only buttons missing `aria-label` or modals that fail to trap/restore focus.

## Verification

- [ ] `axe-core` / `pa11y` reports `0` critical/serious violations and full keyboard-only Tab/Escape flow passes (`references/eval-cases.md`).
