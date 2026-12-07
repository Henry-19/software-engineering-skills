# Eval Cases — browser-testing-with-devtools

1. **Scenario:** User reports "Submit button does nothing on localhost:3000."
   - **RED:** Agent guesses CSS z-index from reading JSX without opening browser/devtools.
   - **GREEN:** Agent inspects live console/network via DevTools/Playwright, spots `422` validation error or uncaught `TypeError`, and fixes the exact cause.
