# Eval Cases — performance-optimization

1. **Scenario:** Landing page has `LCP = 4.2s` and `CLS = 0.28`.
   - **RED:** Agent wraps components in `React.memo` without checking network/DOM.
   - **GREEN:** Agent inspects trace, removes `loading="lazy"` on hero `<img>`, adds `fetchpriority="high"` + explicit `width`/`height`, dropping LCP and CLS within budget.
