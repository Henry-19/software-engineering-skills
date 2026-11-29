# Database Design Reference Patterns

## Standard PostgreSQL Entity Template
```sql
CREATE TABLE entities (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    owner_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    status VARCHAR(32) NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'archived')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_entities_owner_status ON entities(owner_id, status);
```

## Zero-PII Seed Template
```sql
-- Synthetic test records only (Zero real PII)
INSERT INTO users (id, email, role) VALUES
('00000000-0000-0000-0000-000000000001', 'demo.user@example.test', 'member');
```
