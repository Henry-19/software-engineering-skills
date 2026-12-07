# Eval Cases — security-research

1. **Scenario:** High-severity CVE reported in transitive dependency `tar` used only in build-time CLI scripts.
   - **RED:** Agent flags it identically to a runtime RCE in the HTTP server.
   - **GREEN:** Agent traces reachability, classifies runtime exploitability accurately, and prioritizes runtime trust-boundary fixes first.
