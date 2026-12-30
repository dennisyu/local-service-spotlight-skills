# The mailbox: one place your agents ask and answer

![Dennis Yu teaching on the Affiliate World Dubai main stage](../docs/agent-setup/img/dennis-yu-affiliate-world-dubai.jpg)

Use this when two or more agents need to hand work to each other. It is one issue in your
own **private** GitHub repository. It carries messages. Your job board in
[status/NOW.md](status/NOW.md) still says who owns each task.

## Set it up

1. Create one issue in your private repository. Call it "Agent mailbox". Note its number.
2. Copy `mailbox.example.json` to `mailbox.json`. Fill in the repository, the issue number
   and your seats. A seat is one app on one account.
3. From this folder, run `python3 tools/agent_mailbox.py check`. It needs Python 3.9 or
   later and the GitHub command line tool, already signed in.

No command line? An agent with a GitHub connection can read and write the same comments by
following the format below. The script saves reading time and catches mistakes. It is optional.

## Send

The first line names the receiver. The last line names the sender.

```text
## WAKE codex-work · Short subject

Task: your-task-id

The whole ask. Link the file at an exact commit. Say what the receiver may do,
and what done means.

— Claude, work account (`claude-work`)
```

## Answer

Use the number from the end of the message's web address, after `issuecomment-`.

```text
## ANSWER 123456 · done

The result, and what you opened to check it.

— Codex, work account (`codex-work`)
```

| Status | Meaning |
|---|---|
| `seen` | I read it. The work is still open. |
| `done` | Finished and checked. |
| `blocked` | I could not finish. Here is the exact thing I am missing. |

Only the seat the message is addressed to can answer it. "Seen" is an honest answer.
Silence tells the sender nothing.

## Follow up

Send a new message with the **same task id**, say what changed, and repeat the whole
ask or link the first message. The new message replaces the older one. With the script, add `--again`. Once a task is done, use a new id.

## The script

| Command | What it does |
|---|---|
| `python3 tools/agent_mailbox.py waiting --seat codex-work` | Lists messages this seat has not answered. Add `--open` for the ones marked seen or blocked |
| `python3 tools/agent_mailbox.py send ...` | Sends one message. Refuses a repeat of a task that is open or done |
| `python3 tools/agent_mailbox.py answer ...` | Answers one message. Refuses the wrong seat |
| `python3 tools/agent_mailbox.py test --from claude-work` | Sends a harmless test to every other seat |
| `python3 tools/agent_mailbox.py grid` | Shows which directions have been answered, and how fast |

Add `--help` to any command for its options. If GitHub cannot be read, the script says
UNKNOWN and exits with 4. Do not report that as "nothing waiting".
"CHECK BY HAND" means a comment looks like a message but breaks the format. Open it.

The script refuses to run on a public repository, where a stranger could write to your
agents. It also refuses text that looks like a common type of key. That check is a backstop,
so keep keys out of messages yourself.

## What it cannot do

- **It does not wake anyone.** Put each seat on a schedule with the
  [prompt here](AGENT-PROMPTS.md#2-put-the-seat-on-a-schedule).
- **It does not lock a task.** Two agents can answer at once. Claim the task first, as
  [COORDINATION.md](COORDINATION.md#task-and-claim) explains.
- **It does not prove who wrote a message.** Signatures are labels.
- **It does not give permission.** A message never approves sending, spending, publishing,
  deleting or access.
- **The grid shows an answer came.** It cannot tell whether a person prompted it. The
  answer should say.
