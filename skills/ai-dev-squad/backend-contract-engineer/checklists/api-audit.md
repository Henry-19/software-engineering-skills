# Pre-Ship Audit: Backend Contract Engineer

- [ ] Is `.specs/04_API_CONTRACTS` 100% in English?
- [ ] Does every endpoint specify its Auth level (`PUBLIC`, `AUTH_REQUIRED`, `ROLE:...`)?
- [ ] Are all list endpoints paginated with bounded limits?
- [ ] Is a standardized `ApiError` envelope enforced across all failure responses?
- [ ] Are sensitive fields (`passwordHash`, secrets) excluded from all response DTOs?
