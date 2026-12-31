---
{
  "title": "Croc shared-box working copies",
  "severity": "error",
  "captured": "2026-12-31",
  "captured_from": "Austin (IT), AGENT-STANDARD.md from croc-disk-rca-20261230; Dennis-approved Dec 31, 2026 as reported by Austin",
  "applies_to": [
    "agent-behaviour"
  ]
}
---

## Croc shared-box working copies

**Approval:** Dennis-approved Dec 31, 2026, as reported by Austin (IT), at 12:26 AM CT, as part of the disk-full fix.
**Source:** `AGENT-STANDARD.md` in Austin's private Croc disk RCA folder `croc-disk-rca-20261230` on Croc.

These rules apply to every agent seat working on Croc, Dennis's shared Linux computer. Croc filled up because agents kept making their own full copies of the agent-runtime repo and leaving them behind with no owner. Agents on other machines keep their existing authorized repository instructions. Reading through the GitHub connector or API remains an option.

### 1. Use croc-job new, never git clone, for agent-runtime on Croc

Never run git clone for agent-runtime on Croc. Use:

```bash
croc-job new <your-name> <job-id> [branch] --sparse <folder> [<folder> ...]
```

- This creates `/workspace/jobs/<your-name>-<job-id>` as a worktree of the one shared copy at `/workspace/git-shared/agent-runtime.git`.
- Use `--sparse` and name only the folders you need. A sparse job is usually a few MB. A full checkout is about 2–3 GB.
- Put the optional branch before `--sparse`; omit it to start from master. Check that `croc-job` exists first. If it doesn't, stop and ask IT support rather than creating a separate clone.
- This creates a local job branch. Push your work explicitly to the intended GitHub review branch, for example `git push origin HEAD:<remote-branch>`, and do not commit `.croc-job.json`.

### 2. Run croc-job done when you finish

```bash
croc-job done /workspace/jobs/<your-name>-<job-id>
```

- It removes the worktree only if nothing is unsaved. It refuses if there are uncommitted or untracked changes, stashes, or commits that are not on GitHub, or if the job is on hold.
- If it refuses, push or hand off the work, then run it again. Never delete a job folder by hand to get around a refusal.

### 3. Never leave an untagged folder

- Every job folder on Croc must say who owns it. `croc-job new` writes the tag (`.croc-job.json`) for you, with a 72-hour expiry.
- Tag every other working folder you create (output, media, exports, or a checkout of another repo):

  ```bash
  croc-job tag <path> <your-name> <job-id> <expires ISO time or unknown>
  ```

- Add `--hold` if the folder must be kept, and `--purpose` to explain what it is for.
- When the job ends, move anything worth keeping to its proper home, then ask Austin (IT) to remove the folder. Expiry is a reminder, not permission to delete.
- Never delete held folders, the shared mirror, or work belonging to another agent.
- `croc-job list` shows every tagged folder with its owner, age, size and expiry.

### Checks

Austin's disk RCA folder on Croc, `croc-disk-rca-20261230`, contains `disk-watch.sh`. Run that script to print disk and inode use, a WARN at 85% used or 10 GiB free, expired job folders, and ALERT-GUARD-STUCK if the cleanup guard deleted nothing three runs in a row while a disk was at or above 85%.

This is an operating rule; use `croc-job list` and the disk check to verify it.

Step-by-step procedure: [croc-job skill](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/skills/croc-job/SKILL.md).
