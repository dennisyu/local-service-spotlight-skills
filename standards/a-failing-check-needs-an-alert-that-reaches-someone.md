---
{
  "title": "A failing scheduled check needs an alert that reaches someone",
  "severity": "error",
  "captured": "2026-12-25",
  "captured_from": "Fleet operations log, 2026-12-14 to 2026-12-25: a daily health check failed ten runs in a row and nobody was told, while the site it watched stayed down for nine days. Follow-up entries record the watcher that was then built and its drill.",
  "applies_to": [
    "agent-behaviour",
    "engineering",
    "operations"
  ]
}
---

## A failing scheduled check needs an alert that reaches someone

- **A check nobody hears is not a check.** Every scheduled health check needs a
  failure path that posts to a place a person or agent actually reads. Ten silent
  failures in a row were found only because someone looked by hand.
- **Do not trust the platform's cron to be on time.** One repo's "hourly" scheduled
  jobs started a few times a day, hours late. Work that must run on time should be
  started from an event — a push, a comment, another job's completion — with the
  schedule as backstop.
- **A watcher must not use exit code 1 for an expected outcome.** Python exits 1 on
  any unhandled crash, so a crashed watcher read as "handled outage". Reserve
  distinct codes, and test the crash path too.
- **A drill that several seats answer by claiming tests only the first seat.** The
  others stand down, exactly as they should in a real incident. To measure each
  seat, ask each one by name.
- **Test what happens before a new workflow reaches the default branch.** The API
  answers 404 for its runs until then, and that one answer can take down a whole
  health check.
