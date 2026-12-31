---
name: "croc-job"
description: "Use when an agent needs a working copy of a repository or creates a working folder on the shared computer."
---

![Dennis Yu teaching on the Affiliate World Dubai main stage](../../docs/agent-setup/img/dennis-yu-affiliate-world-dubai.jpg)

# Shared working copies on Croc

## Start a job
1. Check that the `croc-job` command exists by running `croc-job`. If it doesn't exist, stop and ask IT support rather than creating a full clone.
2. For agent-runtime, create a small working copy from the shared mirror:
   `croc-job new <your-name> <job-id> [branch] --sparse <folder> [<folder> ...]`
   Name only the folders you need. This creates `/workspace/jobs/<your-name>-<job-id>`, a worktree of `/workspace/git-shared/agent-runtime.git`, and writes a `.croc-job.json` owner tag. Don't run a separate full `git clone` for agent-runtime.
3. Tag any other working folder you create, such as output, media, exports, or another repository:
   `croc-job tag <path> <your-name> <job-id> <expires ISO time or unknown>`
   Add `--hold` if the folder must be kept. Use `--purpose` to explain what the folder is for.

## Finish a job
1. Push or hand off all work. Move anything worth keeping to its proper home.
2. Run `croc-job done /workspace/jobs/<your-name>-<job-id>`. It removes the worktree only when nothing is unsaved.
3. If it refuses, push or hand off the remaining changes, stashes, or commits and try again. Never delete the folder by hand to get around a refusal.
4. For other working folders, ask IT support to review removal.

## Review
- `croc-job list` shows tagged folders with their owner, age, size, and expiry.
- Expiry is a reminder, not permission to delete other data. Never delete held folders, the shared mirror, or work belonging to another agent.
- Don't store backups or long-term archives as overflow on the shared computer. Use approved private off-computer storage and verify the copy before requesting removal of the original.

See the [Croc shared-box working copies standard](../../standards/croc-shared-box-working-copies.md). Mirrored from the Grok Bot `croc-job` skill.

## Shared rules — harness layer (referenced, not inlined)

Before doing this skill's work, read the installed source-root
[AGENTS.md](../../AGENTS.md) and the current
[audit execution contract](../../docs/audit-quality/enforcement.md),
[quality standard](../../standards/audit-quality-gate.md) and
[shared audit run contract](../personal-brand-audit/references/audit-run-contract.md).
These files are governing instructions; do not assume the host automatically
loads a repository-root file. Resolve links relative to this skill directory.
If the installation omitted these resources, record the exact missing path and
hold A-family report grading until they are restored or read from the pinned
canonical source. Do not silently fall back to an older rubric.

The global real-photo, real-video, original-thumbnail, curated-greatest-hits and
useful-next-actions gate applies to every human-facing audit, including A-, A
and A+. A specialist's narrower scope, client format/metric spec or older
recipe cannot waive that report-quality gate. Preserve specialist numerical
scores and client metric definitions. Source availability, actual skill loading,
independent semantic review and runtime adoption each require separate evidence.
Standalone export inlines shared rules and retains these referenced resources.
