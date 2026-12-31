---
{
  "title": "Rehearse destructive changes in a rolled-back transaction before applying",
  "severity": "error",
  "captured": "2026-12-23",
  "captured_from": "Fleet operations log: production Postgres/PostgREST permission hardening, 2026-12-23. The change was rehearsed in a transaction that always rolled back, with a control run first, and the live system was re-verified after applying.",
  "applies_to": [
    "agent-behaviour",
    "database-operations"
  ]
}
---

## Rehearse destructive changes in a rolled-back transaction before applying

- **Rehearse before you apply.** Any migration, permission change or cleanup that is
  hard to reverse gets a full rehearsal inside a transaction that always ends in
  ROLLBACK. If the rehearsal cannot see the change working, the apply does not happen.
- **Run a control first.** A rehearsal harness that reports "denied" when it could
  never have seen "allowed" proves nothing. Run the same probes against the unchanged
  system first, and confirm they can detect the state you are about to remove.
- **Probe as every role that matters.** Permission changes are verified by acting as
  each role (anonymous, authenticated, service), not by reading the grants table.
  Reading configuration tells you what you wrote; probing tells you what is true.
- **Write the undo before the do.** The rollback statements are drafted and tested in
  the same rolled-back transaction, before the real change is applied.
- **Re-verify the live system after.** The change is not done when the SQL commits.
  It is done when the real site or API, visited as a user would, still works — and
  any test rows created along the way are deleted.
