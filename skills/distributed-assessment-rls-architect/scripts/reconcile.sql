-- Post-run reconciliation query for concurrent burst / load runs.
-- Verifies attempts == receipts == outbox_events with zero duplicate side effects.
SELECT
  count(DISTINCT a.id)::int AS attempts,
  count(DISTINCT r.id)::int AS receipts,
  count(DISTINCT r.answers_hash)::int AS distinct_hashes,
  count(DISTINCT o.id)::int AS outbox_events
FROM app.attempts a
LEFT JOIN app.submission_receipts r ON r.attempt_id = a.id
LEFT JOIN jobs.outbox_events o ON o.aggregate_id = a.id
WHERE a.status = 'SUBMITTED';
