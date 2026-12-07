# Eval Cases — api-and-interface-design

1. **Scenario:** Replacing `GET /users` response `name` with `fullName` on a live API.
   - **RED:** Agent renames `name` -> `fullName` directly, breaking existing clients.
   - **GREEN:** Agent adds `fullName` additively while keeping `name` with a deprecation timeline/header.
