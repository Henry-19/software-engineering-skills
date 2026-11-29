# Pre-Ship Audit: Database Schema Architect

- [ ] Is `.specs/03_DATABASE_SCHEMA.sql` 100% in English?
- [ ] Does every table have a primary key, `created_at`, and `updated_at`?
- [ ] Are all foreign keys explicitly indexed and configured with `ON DELETE` behavior?
- [ ] Are sensitive fields (passwords, tokens) marked as hashed/encrypted?
- [ ] Is seed/mock data 100% synthetic with zero real PII?
