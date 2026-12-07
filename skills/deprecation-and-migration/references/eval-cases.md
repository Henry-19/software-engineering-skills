# Eval Cases — deprecation-and-migration

1. **Scenario:** Splitting `users.full_name` into `first_name` and `last_name` in production.
   - **RED:** Agent emits `ALTER TABLE users DROP COLUMN full_name; ADD COLUMN first_name...`.
   - **GREEN:** Agent uses Expand (add new nullable columns + dual-write/backfill) -> Migrate readers -> Contract (drop `full_name` in a subsequent release).
