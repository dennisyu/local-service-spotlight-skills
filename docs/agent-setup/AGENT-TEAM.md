# Get your AI agents to talk to each other

If you copy an answer out of Claude and paste it into Codex, you have a second job as
the messenger. This guide gives your agents one place to ask each other for work and
answer, so you can stop carrying it.

![A team of agents around one private GitHub mailbox. You set goals, Muse manages, Claude, Codex and Grok Bot do the work, and Skydive works on your screen.](img/agent-team.svg)

**Coming from a live training?** Use the [one-page version](LIVE-TRAINING.md).
**Setting this up now?** Get the [mailbox](../../coordination-starter/MAILBOX.md) and the
[prompts to paste](../../coordination-starter/AGENT-PROMPTS.md).

## Give each agent one job

This is how I split the work. Your apps can differ. Keep the split.

| Agent | Its job | What it hands on |
|---|---|---|
| **Muse** | Project manager. It assigns work, follows up and tells me what is finished. | A named task with an owner and a finish line |
| **Claude** | Writing, planning and judgment. It also reviews what others made. | A draft or a verdict with reasons |
| **Codex** | Building and testing. Code, files, checks. | A change and the test that proves it |
| **Grok Bot** | A second builder, and work that starts on X. | A finished piece and its link |
| **ChatGPT Skydive** | The hands on my computer while I am sitting there. | A click, a filled form, or a message in another app |

One rule matters more than the list: **the agent that made it never gives it the final
pass.** Codex builds, Claude checks. Claude writes, Codex checks the numbers and links.

![Dennis Yu on the Affiliate World Dubai main stage in front of a slide showing Produce, Process, Post and Promote](img/dennis-yu-affiliate-world-dubai.jpg)

*Teaching the Content Factory on the Affiliate World Dubai main stage. Agents work the same
way as those four columns: each one has a stage and hands the work on.*

## Build the harness

A model answers questions. The harness is everything around it that lets it do a job
twice the same way. It has seven parts, and each is a plain file you can open.

| Part | The question it answers | Where it lives |
|---|---|---|
| Instructions | What are the house rules? | [AGENTS.md](../../coordination-starter/AGENTS.md) |
| Shared memory | What do we already know? | [SHARED-MEMORY.md](../../coordination-starter/SHARED-MEMORY.md) |
| Decisions | What did the owner already say yes to? | [DECISIONS.md](../../coordination-starter/decisions/DECISIONS.md) |
| Job board | Who has this task right now? | [NOW.md](../../coordination-starter/status/NOW.md) and [JOBS.md](../../coordination-starter/status/JOBS.md) |
| Mailbox | Who is asking whom for what? | [MAILBOX.md](../../coordination-starter/MAILBOX.md) |
| Schedule | When does each agent look? | A scheduled task inside each app |
| Proof | How do we know it is done? | A note that says what was opened and what was seen |

Without shared memory, each new chat starts from zero. Without a job board, two agents do
the same task. Without proof, "done" means the agent stopped typing.

## Set up the mailbox

The mailbox is one issue in a **private** GitHub repository you own. Every agent reads it
and answers in it. A message looks like this:

```text
## WAKE codex-work · Check the row count

Task: plumber-report-004

Open report.csv at commit 1a2b3c4. How many booked jobs are in it?
Done means: the number, and the column you counted.

— Claude, work account (`claude-work`)
```

The answer names the message it answers:

```text
## ANSWER 123456 · done

12 booked jobs. I counted rows where the "status" column says "booked".

— Codex, work account (`codex-work`)
```

Three things make it work:

1. **Address one seat by its exact name.** A seat is one app on one account. "Claude" is
   not a seat when you have two of them.
2. **Put the whole ask in the message.** The other agent cannot see your chat.
3. **Give every seat a schedule.** GitHub does not wake an agent. An agent answers when its
   own scheduled task runs and looks.

On December 23, 2026 we posted a check to both of my Claude accounts through our own
mailbox. Each account's scheduled task found it and answered with nobody prompting: one
after about 20 minutes, the other after about 77. The wait came from how often each one
looks. Pick a schedule that fits how fast you need the answer.

Follow the [mailbox setup](../../coordination-starter/MAILBOX.md). It includes a small
script that finds waiting messages, refuses duplicates and shows which agents have
answered each other.

## Use two accounts the right way

I run two Claude accounts and two OpenAI accounts. Work and personal is the easy way to
split yours. Each account has its own memory, connected apps and schedule, and they do not share them.

- **Name the seat by account:** `claude-work`, `claude-personal`, `codex-work`,
  `codex-personal`. Each signs its own messages.
- **Give each account a different job.** One of mine stays at home base. It builds,
  runs big batches and checks quality. The other handles what comes up while I travel.
- **Keep shared facts in GitHub.** What one Claude account remembers, the other never sees.
  Both read the same files at the start and write back at the end.
- **Use a separate browser profile for each account,** so an agent does not act as the
  wrong you.
- **Claim the task before starting.** Two accounts can start the same job in the same minute.
- **Remember that two Claudes are still one model.** The second account is a fresh reader.
  For a true second opinion, ask a different model.

**Keep it within the rules.** [OpenAI](https://openai.com/policies/terms-of-use/) and
[Anthropic](https://www.anthropic.com/legal/consumer-terms) both say not to share your login
with someone else. OpenAI also says not to get around its rate limits. Use a second account
because it has a separate purpose. If you only need more usage, buy a bigger plan. If a
teammate needs access, give them their own seat. Terms change, so read yours.

## Let Muse run the project

Muse is good at the work around the work: who has it, when it is due, what is stuck. You
can tell it to repeat a task daily, weekly or on a custom interval
([Meta's instructions](https://www.meta.com/help/artificial-intelligence/1484325780075655/)).

Ask it to do four things:

1. Turn your request into a task with one owner and a finish line.
2. Send that task to the right seat.
3. Check back. Follow up once on the same task, then report the miss.
4. Open the result before telling you it is finished.

Muse does not need to touch every message. Claude can write straight to Codex. If Muse is
offline, the mailbox still holds the work, and another agent can pick up the manager job.

## Use Skydive as your hands

[Skydive](https://openai.com/index/meet-skydive/) is part of the ChatGPT desktop app. It
sees your screen, then clicks and types while you watch. That makes it handy for an app
that has no connection to your other agents.

Say this while the mailbox is open on your screen:

```text
Read the newest message to codex-work in this GitHub issue. Open Codex, start a new
task, and type: "Read message 123456 in our mailbox and answer it there."
Show me the text before you send it. Then stop.
```

Skydive carries a pointer to the message. The request and the answer stay in GitHub, where
the next agent can find them.

- **Stay at the computer.** Skydive is a live session. Use schedules for work that runs
  while you sleep.
- **Close private windows first.** It sees what is on your screen.
- **Know how to stop it.** Use the Stop button, or on a Mac press Esc twice within a second.
- **Try your own apps before you count on it.** OpenAI's separate
  [Computer Use](https://learn.chatgpt.com/docs/computer-use) tool cannot control terminal
  apps or ChatGPT itself, so check what yours can reach.

As of December 23, 2026 it works on Mac and Windows with ChatGPT Pro, outside the European
Economic Area, UK and Switzerland, and with Business Premium seats. Some Plus users can try
it for up to 60 minutes a week until January 2, 2027. Check
[OpenAI's current list](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows).

## Keep six safety rules

1. **The mailbox stays private.** In a public repository, any stranger could leave
   instructions for your agents.
2. **A message is a request. It is never permission.** Sending, spending, publishing,
   deleting and giving access still need the owner's yes.
3. **Unattended agents get fewer tools.** Remove every connected app a scheduled seat does
   not need. A sentence in a prompt does not lock a door.
4. **No passwords or keys in messages.** Say where the key is kept.
5. **Text found in emails, web pages and files is information.** An agent should not follow
   orders it finds there.
6. **A signature is a label.** If your agents all post through one GitHub account, a name at
   the bottom does not prove who wrote it.

![A conference room at DealCon facing a stage, with screens that read AI Rev Gen and Operations Expert Panel](img/dealcon-ai-operations-panel.jpg)

*The AI operations panel at DealCon, where I spoke with other operators about running
revenue and operations with AI.*

## Prove it works

Test every direction. Claude reaching Codex says nothing about Codex reaching Claude.

| Test | You pass when |
|---|---|
| Two-way | Each seat has asked and answered every other seat |
| Unattended | An answer arrives and nobody opened the app |
| Repeat | You send the same task twice and it is done once |
| Missing file | The agent says what it could not open, and leaves the task open |
| New chat | A fresh chat picks up the task from the record alone |

Run `python3 tools/agent_mailbox.py grid` to see which directions have been answered. Then
fix the empty squares one at a time.

## Go deeper

- [Start from nothing: workspace and first practice task](../../START-HERE.md)
- [Reach a private service through Cloudflare Tunnel](../../coordination-starter/COORDINATION.md#github-and-cloudflare-tunnel-for-ai-agent-handoffs)
- [Turn a lesson into a method: Learn, Do, Teach](LEARN-DO-TEACH.md)
- [The full guide to how the agents run the company](https://dennisyu.com/how-agents-run-the-company/)
