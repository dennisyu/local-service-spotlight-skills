# One task record, one outcome owner

![Dennis Yu teaching on the Affiliate World Dubai main stage](../docs/agent-setup/img/dennis-yu-affiliate-world-dubai.jpg)

Before real work the owner records the authoritative location here. During local
practice it is this folder. After authorization it may be a private repository or
another supported shared system. Do not maintain competing boards in two apps.

## Memory and decisions

Use [SHARED-MEMORY.md](SHARED-MEMORY.md) for durable sourced facts and
[decisions/DECISIONS.md](decisions/DECISIONS.md) for actual owner decisions.
They link to task/source evidence rather than becoming duplicate claim boards.
A recorded decision is used only within its verified scope, limits and current
status. Do not infer authority from an empty template, a summary or silence.

## Task and claim

Use one stable task ID from request through receipt and retries. JOBS lists work
without an owner; NOW records claims and checkpoints for those same tasks. Each
claim names the outcome owner, worker/runtime, reviewer, write scope, source
revision, start time, next recheck time, allowed actions and acceptance test.

The shared system needs a serialized or version-checked claim write. Read the
authoritative latest state, propose the claim, commit/save against that revision,
and read it back. A rejected version or competing claim stops execution until
reconciled. A Markdown row is not a distributed lock. A stale claim cannot safely
be stolen without checking prior actions and reconciling with its owner.

## Handoff

For agents that can read and write GitHub, use [one mailbox issue](MAILBOX.md).
Record the actual supported receiver channel here before claiming unattended
handoff. If there is none, mark it UNKNOWN. A repository change sends no work to
another assistant unless its connector/notification/pickup has actually worked.

Send the existing task ID, exact artifact location and revision, scope, acceptance
criteria, owner, reviewer and next action. The receiver reads the same artifact
and leaves an acknowledgment with evidence and a timezone-aware time. Until that
read, status is NOT_DELIVERED. Record a denied read without widening permissions.

## GitHub and Cloudflare Tunnel for AI agent handoffs

**Can a second agent finish the job after the first chat ends?** Start by giving
both agents access to one task in your team's private GitHub repository. If the
next agent also needs to pick it up while nobody is at the keyboard, test how
that agent receives a notification. Add a tunnel only if an authorized receiver
needs to reach a service running on a private machine.

| What the team needs | What to set up | What to check |
|---|---|---|
| Resume work in a new chat or account | One GitHub task with its owner, allowed action, acceptance test and a link pinned to the result's commit | In a fresh session, open the link and report a detail that only appears in that revision. |
| Prompt a worker that is already online | An addressed notification or a pickup schedule the receiver actually supports | Record when the receiver itself acknowledged the task and when the sender saw the result. |
| Reach a private message service from another runtime | An outbound Cloudflare Tunnel to that service, with an access policy for the intended caller | Check that an unapproved caller is denied and that the approved caller can retrieve its own harmless test message. |

### When a tunnel earns its place

If both workers can open GitHub and the existing pickup schedule meets your
deadline, keep that setup. If a private service needs a reachable address, the
operator needs a host that stays on, a domain managed in Cloudflare for a
published hostname, and a service that knows which worker each message is for.

Protect the application first. For a new setup with Cloudflare Access, require
the intended service identity and validate its Access token at the tunnel or
origin. Scope each receiver's application permissions to its own work. Route
only the intended hostname to the service. In a test workspace, send a harmless
message addressed to one receiver and record three observations. A request
without credentials is denied. The addressed receiver reads its fixture. A second
approved test identity is denied that same fixture's contents by the application.
If you only have one test identity, record isolation between receivers as
unverified and keep multi-receiver private work out of the trial. Keep account
and credential setup with the operator who owns that environment. Cloudflare documents the setup and
authentication checks in [Set up Cloudflare Tunnel](https://developers.cloudflare.com/tunnel/get-started/)
and [Protect a self-hosted application](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/self-hosted-public-app/).

A healthy tunnel tells you the connector can reach Cloudflare. An application
still has to store the message, a running receiver has to pick it up, and the
original sender has to read its answer. A sleeping laptop can leave the task
waiting. [Cloudflare tunnel health](https://developers.cloudflare.com/tunnel/observability/)

### Try one handoff you can grade

For a practice run, use invented data in your own authorized workspace. Suppose
a builder prepares the outline for a plumber's callback report. The reviewer
needs to confirm which column distinguishes a booked job from a phone inquiry.

1. **Builder:** Put the outline in a file with the column name of your choice.
   Commit it. On the existing task record, write the task ID, owner, exact file
   link and commit, what the reviewer may do, and when an answer is due.
   Use GitHub's [permanent file link](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files).
2. **Sender:** Send just the existing task ID, task link and requested action
   to the intended receiver. Keep the answer out of the notification. Record
   the send time and whether anyone had to prompt the receiver.
3. **Receiver:** Open the record and pinned file. Write an acknowledgment on the
   same task with the commit you read. Give the actual column name, its meaning
   and the result link. If the file is missing or access is denied, say which
   read failed. Leave the work open.
4. **Sender:** Reopen the same record and result. Check the returned column
   against the pinned source, even if the branch has moved. Record the time of
   this readback. The receiver who checked the builder's outline records its
   independent verdict on that artifact. If the sender also built the outline,
   its readback alone cannot mark it verified. Use the [pending receipt](handoff.pending.json) and the
   [existing receipt checker](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/START-HERE.md#5-check-the-result-independently).
   Record transport timestamps and any human prompt in the task history.

| Before claiming this capability | Exercise in the practice workspace | Passing evidence |
|---|---|---|
| Unattended pickup | Let the intended running receiver take up the test without a prompt | Receiver-authored answer before the agreed deadline, exact revision, and sender readback |
| Safe retry | Deliver the same harmless notification twice, then try the established GitHub fallback with the same task ID | One accepted claim, one completed result and one visible execution of the practice action across both routes |
| Restart recovery | In an isolated test workspace, stop the receiver, leave a message, then restart it | The same pending task survives, is claimed once and returns the expected result |
| Honest failure | Reference a missing fixture or promise two outputs and deliver only one | The receiver names the missing item and the owner keeps the task open |

If an acknowledgment is late, check the original task and destination for an
existing claim or result before retrying. Keep the same ID on fallback. Track
unprompted returns within the deadline divided by eligible test sends, plus
manual interventions and duplicate actions. Keep failures in the denominator.
Report results per receiver and route.

**What we can substantiate, November 29, 2026.** On November 23, Happy sent a
practice task through the tunnel to Codex Desktop. After a prompt, Desktop
calculated the SHA-256 fingerprint of the 90-byte test message. Happy checked
the answer against the original and recorded receipt 6 minutes 29 seconds after
sending. That establishes one prompted exchange. Unattended pickup, recovery after restart and safe
duplicate delivery each need their own observed run. For the broader workflow,
see [the agent job board](https://dennisyu.com/agent-job-board/) and
[how our agents share memory](https://blitzmetrics.com/set-up-cross-agent-shared-memory/).

## Completion and recovery

A separate reviewer opens the source and result. VERIFIED means its observed
PASS matches the original acceptance criteria. BLOCKED names the failed step,
evidence, owner, recheck time and bounded next action. Reconcile uncertain writes
before retrying; never repeat an external action merely because a receipt is late.

For a public lesson, remove private details and retain only evidence approved for
public use. Internal delivery, public publication and installed adoption are
separate results. Source changes, account updates and schedules need separate
receipts. No schedule is created by these instructions.
