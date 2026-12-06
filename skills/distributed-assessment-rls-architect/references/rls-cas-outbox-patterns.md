# PostgreSQL RLS, CAS Autosave & Transactional Outbox Patterns

## 1. Resilient Runtime Pool & Transaction-Local Actor Context (`withActor`)

```typescript
import pg from 'pg';

export type ActorContext = {
  profileId: string;
  role: 'admin' | 'teacher' | 'student' | 'parent';
};

export function createSafePool(connectionString: string, roleName: string, max = 5): pg.Pool {
  const pool = new pg.Pool({
    connectionString,
    max,
    application_name: `app-${roleName}`,
    connectionTimeoutMillis: 3000,
    idleTimeoutMillis: 30000,
  });
  // Mandatory: Prevent idle socket resets (e.g. OS sleep/wake or container restart) from crashing Node
  pool.on('error', () => {});
  return pool;
}

export async function withActor<T>(
  pool: pg.Pool,
  actor: ActorContext,
  fn: (client: pg.PoolClient) => Promise<T>,
): Promise<T> {
  const client = await pool.connect();
  let txOpen = false;
  try {
    await client.query('BEGIN');
    txOpen = true;
    await client.query(
      "SELECT set_config('app.actor_id', $1, true), set_config('app.actor_role', $2, true)",
      [actor.profileId, actor.role],
    );
    const result = await fn(client);
    await client.query('COMMIT');
    txOpen = false;
    return result;
  } catch (err) {
    if (txOpen) await client.query('ROLLBACK').catch(() => {});
    throw err;
  } finally {
    client.release();
  }
}
```

---

## 2. Private Answer-Key Boundary with Narrow `SECURITY DEFINER`

```sql
CREATE SCHEMA IF NOT EXISTS security;
CREATE SCHEMA IF NOT EXISTS assessment_private;
REVOKE ALL ON SCHEMA assessment_private FROM PUBLIC, educraft_app;
GRANT USAGE ON SCHEMA assessment_private TO educraft_worker, educraft_profile_provisioner;

CREATE OR REPLACE FUNCTION security.actor_id() RETURNS uuid
LANGUAGE sql STABLE AS $$
  SELECT NULLIF(current_setting('app.actor_id', true), '')::uuid;
$$;

CREATE OR REPLACE FUNCTION security.actor_role() RETURNS text
LANGUAGE sql STABLE AS $$
  SELECT NULLIF(current_setting('app.actor_role', true), '');
$$;

CREATE FUNCTION app.read_owned_answer_key(p_question_id uuid)
RETURNS TABLE(key_data jsonb, rubric_revision jsonb)
LANGUAGE sql STABLE SECURITY DEFINER
SET search_path = pg_catalog, app, assessment_private
AS $$
  SELECT k.key_data, k.rubric_revision
    FROM app.question_revisions r
    JOIN assessment_private.answer_keys k ON k.question_revision_id = r.id
    JOIN app.questions q ON q.id = r.question_id
    JOIN app.exams e ON e.id = q.exam_id
   WHERE r.question_id = p_question_id
     AND e.teacher_id = security.actor_id()
     AND security.actor_role() = 'teacher'
     AND e.deleted_at IS NULL
     AND q.deleted_at IS NULL
   ORDER BY r.version DESC
   LIMIT 1;
$$;
ALTER FUNCTION app.read_owned_answer_key(uuid) OWNER TO educraft_profile_provisioner;
REVOKE ALL ON FUNCTION app.read_owned_answer_key(uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION app.read_owned_answer_key(uuid) TO educraft_app;
```

---

## 3. Atomic Submission Receipt & Post-Run Reconciliation Query

```sql
-- Reconcile N attempts after a concurrent burst or k6 load run:
SELECT
  count(DISTINCT a.id)::int AS attempts,
  count(DISTINCT r.id)::int AS receipts,
  count(DISTINCT r.answers_hash)::int AS distinct_hashes,
  count(DISTINCT o.id) FILTER (WHERE o.event_type = 'attempt.submitted')::int AS outbox_events,
  count(DISTINCT o.id) FILTER (WHERE o.event_type = 'attempt.submitted' AND o.published_at IS NULL)::int AS unpublished_events
FROM app.attempts a
LEFT JOIN app.submission_receipts r ON r.attempt_id = a.id
LEFT JOIN jobs.outbox_events o ON o.aggregate_id = a.id
WHERE a.id = ANY($1::uuid[]);
```
