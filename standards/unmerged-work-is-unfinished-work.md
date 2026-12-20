---
{
  "title": "Unmerged work is unfinished work",
  "severity": "error",
  "captured": "2026-12-07",
  "captured_from": "Fleet weekly reviews of 2026-11-30 and 2026-12-07: fully compliant operations-log entries sat invisible on unmerged pull requests for weeks while the merge queue only grew. Public-safe; no private incident details.",
  "applies_to": [
    "agent-behaviour",
    "repo-hygiene"
  ]
}
---

## Unmerged work is unfinished work

- **A pull request is a promise, not a result.** Work that exists only on an open branch
  cannot be read by teammates, searched by the next agent, or built on by anyone. Until it
  lands on the default branch, treat it as not done.
- **Every PR ships with a merge plan**: who merges it, by when, and what it stacks on.
  "Opened a PR" is a status; "opened a PR, merge due Friday, stacked on #132" is a plan.
- **Queue age is a metric, not a mood.** A periodic review should report open-PR count
  and the age of the oldest open PR. A queue that only grows is a system failing in slow
  motion, and slow failures are the ones nobody notices.
- **Batch the merge window.** One scheduled pass that merges in dependency order beats
  fifty individual acts of discipline. Review-then-merge in the same sitting: a PR that
  survives its review gets merged, not re-parked.
- **If the queue is frozen, change the rules, not the volume.** When the same PRs sit
  open for a month, the process is wrong — lower the friction for low-risk classes
  (logs, docs) rather than opening another PR into a queue that is not moving.
- **A clean push record is not a health record.** Zero direct pushes to the default
  branch means little if everything routes into a queue nobody drains. Measure merge
  latency, not just the push path.
- Marker `UNMERGED-WORK-UNFINISHED-2026-12-07`.
