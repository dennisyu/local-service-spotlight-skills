---
name: positive-mentions-harvester
description: Find and check praise for a person or firm. Use when reviews, press, talks or kind words are spread across sources. Keep one proof list and choose what is safe to share.
rule-scopes: published-html, design-review
---

# Positive Mentions Harvester

![Dennis Yu teaching on the Affiliate World Dubai main stage](../../docs/agent-setup/img/dennis-yu-affiliate-world-dubai.jpg)

Show people the real proof behind your good name. This guide puts praise and mentions in one checked list, so you can choose what to share. Start with the source links and any proof list you already use.

**The path:** Source proof → Correct person → Clear class and score → Safe reuse queue.

Use the [owned positive-mentions guide](https://blitzmetrics.com/how-to-collect-organize-positive-mentions-to-build-authority/) for the full method. A mention records what a named source says; appearing on a show does not by itself establish praise.

**Use this when** a person or company has scattered testimonials, third-party praise,
press, reviews, speaking clips, or social shoutouts and needs one evidence-backed system
of record. This skill collects and processes existing proof; it does not invent praise,
treat every appearance as an endorsement, or publish private evidence.

## Inputs
- Positioning brief from `business-brand-strategist`, including the intended customers (the buy box) and the
  claims the proof must support. Use the [positioning task](https://local-service-spotlight.github.io/task-library/?task=business-brand-strategist#task-business-brand-strategist) to supply that checked brief.
- The existing canonical mentions inventory. If one exists, update it in place; do not
  start a second tracker.
- Verified entity names, aliases, languages, profile links, clients, podcasts, events,
  topics, and date ranges to search.
- Source material already held: exact quotes, reviews, transcripts, screenshots, video
  timestamps, emails, and permission receipts.
- The public entity home and other approved serving pages that consume the inventory.

## Canonical roles and boundaries

Keep one row-level operational source of truth. A public page is a selected display of
that inventory, not a second ledger.

| Role | What it owns | What it must not become |
|---|---|---|
| Canonical inventory | Every candidate and accepted record, evidence URL, score, permission state, dedupe key, lifecycle state, and reuse destinations | A public dump of private URLs or a collection split across personal side sheets |
| Entity-home mentions wall | The best verified proof, told through useful moments rather than a status leaderboard | The place where unverified candidates are adjudicated or recognizable names are used as trophies |
| Public serving / worked-example page | A transparent, filterable view that demonstrates the method and preserves classification | A claim that every podcast or event appearance is an endorsement |
| Reviews page | First-party and third-party reviews with source attribution | A substitute for third-party mentions or press evidence |
| Appearance inventory | Verified participation in podcasts, events, interviews, or media | Positive sentiment unless the source contains an actual positive statement |
| Coordination thread | Ownership, due dates, and exceptions | The row-level list or an alternate system of record |

Use these classes consistently:

- **Mention:** a named source makes a positive, attributable statement or concrete claim
  about the subject, backed by a reviewable source.
- **Mention candidate:** a potentially positive item still missing exact language,
  primary evidence, permission, identity resolution, scoring, or deduplication.
- **Appearance candidate:** evidence that the subject appeared somewhere. Promote it to
  a mention only when the source actually says something positive about the subject.
- **Duplicate / rejected:** a repeated, mismatched, inaccessible, contradicted, or
  otherwise unusable record retained for audit history rather than silently deleted.

`HOLD` is the public-serving gate, not a replacement lifecycle class. Keep the record as
a mention candidate or appearance candidate, preserve the reason it is held, and recheck
it when the missing identity, evidence, or permission arrives.

## Steps
1. **Open the canonical inventory first.** Confirm its owner, columns, current schema,
   last reviewed date, and accepted vocabulary. Append there. If no inventory exists,
   create one governed table before harvesting; never create per-source or per-agent
   competing trackers.
2. **Sweep every source and language.** Search the verified name and aliases against
   clients, events, topics, podcasts, publications, review platforms, social networks,
   owned archives, and supplied private material. Record exactly which sources,
   languages, and date ranges were searched.
3. **Capture the primary evidence.** Store the exact quote or concrete claim, speaker,
   speaker role and organization, source title, platform, normalized evidence URL,
   publication date, capture date, format, timestamp when applicable, and a concise note
   explaining what the source proves. For relationship and appearance records, also
   preserve the scene, why it mattered, any source-backed human beat, the narrowest
   supported relationship verb, and a compact public receipt. Search snippets and AI
   summaries are discovery aids, not primary evidence.
4. **Resolve identity and deduplicate.** Confirm the source and subject are the intended
   people. Use the stable dedupe key `source platform + normalized evidence URL +
   speaker + date + quote hash`; merge variants into one record while retaining aliases
   and audit notes.
5. **Classify the record.** Mark it as mention, mention candidate, appearance candidate,
   duplicate, or rejected. An episode credit, event listing, or photograph proves an
   appearance, not praise.
6. **Record evidence and permission state.** Use only these permission values:
   `GRANTED_PUBLIC_RECEIPT`, `GRANTED_ATTESTED_NO_DIRECT_RECEIPT`,
   `USER_REPORTED_UNVERIFIED`, `PUBLIC_SOURCE`, or `UNKNOWN`. Keep the exact permission
   receipt or attestation locator private. Never publish Gmail, Zoom, Basecamp, private
   Drive, private Docs, or other access-controlled URLs.
7. **Score Who / Where / What.** Give each dimension 0–10 using the canonical
   inventory's current notes, record the three component scores, and calculate the total.
   Do not substitute buy-box relevance for a dimension; use relevance as a routing note
   or tie-breaker after the authority score.
8. **Apply the promotion gate.** A mention may move from candidate to reusable praise only
   when it has a named source, exact positive language or concrete claim, live primary
   evidence, resolved identity, semantic deduplication, Who / Where / What score,
   permission state, and approved reuse destinations. An appearance may be reused only as
   an appearance when primary media proves the exact moment, identity and permission are
   resolved, and the relationship term stays within that evidence. Anonymous, initials-
   only, domain-only, unknown-permission, or private-source claims stay `HOLD` and out of
   public surfaces.
9. **Rank and route.** Sort qualified records by Who / Where / What, then send approved
   records to the entity home, topic pages, schema-supported proof, sales assets, or
   Dollar-a-Day testing. The score decides selection and order, not public tone: a high
   Who score cannot rescue weak What, and a recognizable face does not transfer authority
   by proximity. Record every reuse destination in the canonical row so public displays
   remain derived views, not independent lists.
10. **Log gaps and leave a receipt.** Route unsupported buy-box claims to
    `reputation-gap-analyzer`; record search coverage, additions, merges, rejections,
    unresolved blockers, and the next review date. A weekly or monthly job is only
    Activated or Observed when a real scheduler and timestamped run receipt prove it.

## The Who / Where / What 30-point scale

| Dimension | Points | Question the score answers |
|---|---:|---|
| **Who** | 0–10 | How authoritative and relevant is the named person or organization making the statement? |
| **Where** | 0–10 | How authoritative, independent, durable, and reviewable is the property where it appears? |
| **What** | 0–10 | How strong, specific, attributable, and useful is what was actually said? |

Keep the component scores visible. A total with no Who / Where / What breakdown is not
auditable.

- **24–30:** lead with it — homepage, pinned posts, first boosts.
- **15–23:** supporting proof — topic pages, follow-up sequences.
- **Under 15:** retain in the archive or candidate pool; do not let weak proof dilute
  the strongest proof.

## Public serving format

Show the moment, not the resume. A proof card or short section should carry:

1. the real scene;
2. why the moment matters to the reader;
3. the named person and only the role relevant to that scene;
4. one true human beat from the source; and
5. a compact receipt with source, date, format, and link.

Use one short page-level key to distinguish appearance, collaboration, and attributable
praise. Do not repeat a legal-sounding disclaimer under every item. Run two editorial
checks: remove the famous name and confirm a useful story remains (the trophy-name test),
then read the full page and confirm it states supported facts instead of repeatedly
arguing what they do not prove (the courtroom test). Keep a local qualifier only when its
absence would materially mislead.

## Output
- One deduplicated canonical table with row-level provenance, lifecycle state, permission
  state, Who / Where / What components, total score, and reuse destinations.
- A ranked lighthouse shortlist and an approved public-serving queue.
- Story-ready serving fields for every public record: scene, meaning, relevant role,
  source-backed human beat, evidence-bounded relationship term, and compact receipt.
- A candidate / blocker queue that preserves appearances, unknown permissions, weak
  evidence, and identity collisions without overstating them.
- A reputation gap list and a timestamped run receipt.

## A public leaderboard is a recountable view

Use the [source-count and media standard](../../standards/positive-mentions-leaderboards-are-verifiable.md)
when this inventory supplies a leaderboard. Freeze the public eligible classes,
snapshot and source window. Every displayed person's count must match the eligible
stable IDs visible on their linked proof page. Keep personal praise, joint/group
credit, appearance candidates, private records and attributed copies distinct;
reposts and derivative assets add no endorsements. Declare the tie rule and label
zero-indexed or unknown coverage honestly. Publication and index dates differ.

Keep the ranked count separate from Who / Where / What and from the person's
reputation or sales. Verify the speaker's portrait/profile, sourced company-logo
affiliation, original embed and fallback, and the permission for each actual use.
A proof-list spoke links to the canonical person home; it does not replace that
home or become a second inventory. Independently review final counts, sources,
privacy and desktop/mobile media, then verify the actual authorized live pages.

## Definition of done (QA checklist)

Quality assurance (QA) means checking the actual output against the source and agreed requirements; use the [Article Guidelines](https://localservicespotlight.com/article-guidelines/) for any public-facing proof page.

- [ ] The existing canonical inventory was updated in place, or one governed inventory
      was created; no competing row-level list remains.
- [ ] Every promoted mention names the correct source and subject and includes the exact
      positive statement or concrete claim.
- [ ] Anonymous, initials-only, and domain-only praise remains `HOLD`; no appearance is
      relabeled as praise or a durable relationship.
- [ ] Every promoted mention has live primary evidence, a normalized URL, date, format,
      and timestamp when applicable.
- [ ] Every record has a lifecycle class, permission state, dedupe key, Who / Where /
      What components, total score, and reuse destinations.
- [ ] Appearance-only records remain appearances or candidates, not endorsements.
- [ ] Private evidence locators and permission receipts remain private; public pages use
      only public-safe sources.
- [ ] Public views are derived from the canonical inventory and ordered strongest first.
- [ ] Public proof passes the trophy-name and courtroom tests and uses one page-level key
      instead of repeated defensive disclaimers.
- [ ] Search coverage, unresolved gaps, next review date, and run receipt are recorded.
- [ ] The result links back to the definitive article and the stable Task Library entry.
- [ ] A leaderboard's counts can be reproduced from every linked public proof list;
      its media, affiliation, tie and coverage labels pass the source-count standard.

## Example(s)

These public serving destinations illustrate the method. Inspect their current
contents before citing a particular record; this recipe does not recertify their
counts or establish any execution or contributor status. Keep the operational
inventory's private name, location, access state, and run metrics outside this skill.

- [Dennis Yu's public serving inventory](https://blitzmetrics.com/high-powered-positive-mentions/)
  illustrates the classification boundary. Keep curated mentions, mention candidates,
  and appearance candidates separate; a total record count is not an endorsement count.
- [Dennis Yu's entity-home mentions wall](https://dennisyu.com/mentions/) is the selected
  buyer-facing proof display, while [his reviews](https://dennisyu.com/reviews/) remain a
  distinct review surface.
- [Dennis Yu's podcast appearance inventory](https://blitzmetrics.com/dennis-yu-podcast-appearances/)
  is the canonical record of podcast participation; its registry entry is in
  `docs/canonical-masters.json`. An appearance becomes a positive mention only when the source
  contains attributable positive language.

## Run with an agent
- **Loop to coverage:** keep sweeping until the defined names, languages, sources, and
  date ranges are exhausted. Never claim “complete” when a known source is inaccessible.
- **Self-verify:** no record enters the serving queue without passing the promotion gate;
  keep candidate and rejected records visible in the ledger.
- **Compound from the ledger:** read the positioning brief and canonical inventory first,
  then append and re-score deltas instead of rebuilding from memory.
- **Log every run:** preserve search coverage, changes, misses, and errors so the next run
  can improve the method.
- **Current automation boundary:** a recurring positive-mentions harvest is Available as
  a documented job design for a receiving workspace; record Activated or Observed only
  after its scheduler definition and successful timestamped run receipt exist.

A [skill is a written recipe](https://localservicespotlight.com/plugin/); an [agent is the AI worker](https://blitzmetrics.com/build-agents/) using it with actual tools and access. Give the worker this file, the existing inventory, the source scope and the allowed actions. Ask for the checked rows, evidence, holds and next owner. The [installation guide](https://localservicespotlight.com/install/) covers reusable setup. A ZIP or plugin does not grant source access or activate a schedule.

See `boil-the-ocean.md` for the full operating principles.

## Handoff and Content Factory context

Pass the canonical row changes, search coverage and unresolved evidence to the actual inventory owner. The [reputation gap task](https://local-service-spotlight.github.io/task-library/?task=reputation-gap-analyzer#task-reputation-gap-analyzer) receives the unmet proof needs. The public-page or promotion owner receives only the approved source-backed reuse queue with its rights and destinations; routing a record is not publishing or spending.

This supports the [Content Factory: Produce, Process, Post and Promote](https://blitzmetrics.com/content-factory/). Real sources are gathered in Produce, checked and shaped in Process, released only with authority in Post, and selected proven work may enter Promote. This harvest supplies checked proof; it does not claim that every row became a public page or ad.

## Record the real execution

Open one execution ID when work begins, with the exact starting recipe revision and actual search scope. Write the [meta article, the record of this execution](https://blitzmetrics.com/meta-article-prompt/) with the sources inspected, rows changed, checks, failures and next owner. Writing is required; public release follows existing authority. Link this recipe and its Task Library record.

Keep internal research passes, QA, retries, revisions and meta writing on that same ID. A blocked run stays open with the missing source or permission and its owner, without an invented finish time. Public page volume does not establish a new execution or an ID-deduplicated run count. Use the evidence to propose the smallest supported recipe improvement.

### Fictional teaching example

This example illustrates the method and is not a real client result. A workshop photo shows a founder on stage, while an interview includes a host's exact praise of her work. The first row remains an appearance; the second can become a mention only after its identity, evidence, permission, dedupe and score gates pass. An inaccessible private note stays on HOLD. The public queue contains only the checked permitted records.

## Notes — Dennis's method
- The more material you paste in, the better this gets. Boil the ocean: every podcast, every event, every thank-you email.
- Who / Where / What decides proof strength. The buy box decides where strong proof is
  useful; do not merge those two judgments into one opaque score.
- Lighthouse moments are the priority output: after the evidence gate and Who / Where /
  What ranking, the strongest useful stories become the pieces you test first with
  Dollar-a-Day.
- Re-score when sources, URLs, permissions, or the positioning brief change. A recurring
  cadence is a commitment only after it has an owner, scheduler, and observed receipt.

## Definitive article & links

- Hub: https://blitzmetrics.com/how-to-collect-organize-positive-mentions-to-build-authority/
- Short alias: https://blitzmetrics.com/positive-mentions/
- Stable Task Library entry: https://local-service-spotlight.github.io/task-library/?task=positive-mentions-harvester
- Run order: `business-brand-strategist` → **this skill** →
  `reputation-gap-analyzer` → `knowledge-panel-entity-seo` →
  `dollar-a-day-strategist`
- Evidence QA: `evidence-verification`

## Operational lessons

These portable lessons describe checks and failure modes, not a report of a
particular account or client. Verify current vendor contracts before use.

- Search in the subject's relevant languages, scripts, local spellings, former names and known organizations. English-only discovery can miss substantial public proof.

- Inspect third-party channels, local broadcasters, interviews, event programs and relevant archives, not only the subject's own profiles.

- Dedupe by underlying event or claim rather than merely by URL. Open the primary evidence, verify identity and record the source language and translation limits.

- A previous thin audit is a starting hypothesis, not an enduring reputation score. Reconcile new evidence with the old inventory and preserve the correction trail.

Apply the maintained [Learn, Do, Teach method](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/docs/agent-setup/LEARN-DO-TEACH.md)
and [acceptance checks](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/ACCEPTANCE.md).

<!-- shared-rule:silent-media-playback:start -->
## Silent media playback

- Never let audio from browser, video, audio, presentation, or application testing play through the user's speakers unless the user explicitly asks to hear it.
- Before starting any media playback, mute the player and set its volume to zero. Keep it muted for the full test, including replays, reloads, new tabs, and alternate players.
- Apply this rule to the primary agent and every delegated agent. Include the mute requirement whenever work that may involve media playback is delegated.
- If the mute state cannot be controlled and verified before playback, do not start playback. Use metadata, captions, transcripts, frames, screenshots, network state, or player state instead.
- Only unmute when the user explicitly requests audible playback in the current task.
<!-- shared-rule:silent-media-playback:end -->

<!-- shared-rule:agents-draft-humans-send:start -->
## Selective human review; agents finish authorized work

Marker: `SELECTIVE-HUMAN-REVIEW-2026-10-07`.

- **Done is better than perfect.** Complete routine work within the user's recorded
  authority, including factual replies, ordinary project coordination, approved client
  tweaks, and publishing on authorized properties. Do not require Dennis to review
  every draft, message, change, or publication in advance. Review friction has a cost.
- **Ask in advance only for a consequential decision or missing authority:** new
  commitments or changes to pricing/scope, contracts, financial transactions outside
  existing authority, personnel decisions, sensitive disclosures, new access/security
  privileges, destructive or hard-to-reverse changes, disputed client intent, crisis/press
  statements, or material claims whose facts cannot be verified. Existing explicit holds
  and client consent requirements still apply. An assigned owner or qualified reviewer
  may resolve matters within their authority; do not make Dennis the default bottleneck.
- **Prepare the concrete result before asking.** Name the exact decision, risk, recipient
  or property, and recommended action. Continue independent authorized work while waiting.
  Uncertainty about polish alone is not a reason to stop.
- **Verify and report after acting.** Check facts, destination, duplication, release
  results, and an appropriate rollback/recovery path. Preserve any required independent
  QA. Log what shipped and what needs follow-up; fix ordinary misses promptly.
- **Authority is not human review.** Never imply Dennis reviewed an item he did not.
  Use the existing identity/receipt rules and mark authorized work accurately.
  This policy does not supply missing credentials, bypass platform approval gates,
  authorize impersonation, or authorize changes on a client's property without consent.
<!-- shared-rule:agents-draft-humans-send:end -->

<!-- shared-rule:analytics-on-every-page:start -->
## Analytics goes on before anything gets optimised

- **Measurement is the first build step, not the last.** A page with no analytics cannot
  be improved, only redecorated, and every argument about it becomes a matter of taste.
- **The invisible plumbing outranks the visual design** — tracking, CRM connection,
  conversion events, schema and page structure come before fonts and colours.
- **Confirm the tag actually fires on the live page**, not that it exists in a settings
  screen. See `verify-by-opening-the-live-artifact`.
- Instrument the business outcome, not the vanity metric: calls, booked jobs and revenue,
  not impressions.
<!-- shared-rule:analytics-on-every-page:end -->

<!-- shared-rule:ask-blocking-questions-up-front:start -->
## Ask every blocking question up front

- **Front-load every question and every missing access into the planning step**, before
  the long work starts. The person who briefed you intends to walk away; a question
  raised at minute ninety costs them the whole ninety minutes.
- **Do not guess to avoid asking.** A guess that turns out wrong is discovered at the end,
  when it is most expensive to undo.
- After the short plain-language context, put an explicit **open questions and
  missing access** block near the start of every plan. If the list is empty, say
  so — that is information too.
- Once the questions are answered, work continuously to the end rather than stopping to
  check in on things you could have decided.

### Audit intake refinement — Dennis Yu, October 2, 2026

Only a truly blocking identity or action-authority question stops that lane.
Premium/conference GCT clarification is relevant and optional after the base
proof audit. Do not interpret front-loading as a generic questionnaire required
to receive value. Record inferred/UNKNOWN strategy, offer confirm/edit/continue,
and deliver qualified findings and conditional priorities without a reputation
penalty. Use the maintained shared audit run contract.
<!-- shared-rule:ask-blocking-questions-up-front:end -->

<!-- shared-rule:assign-work-to-a-function:start -->
## Assign work to a function, not a person

- **Every task is owned by a function** — web, content, analytics, client success — and
  people sit inside functions. People join, leave and go on holiday; the function does not.
- **Escalate to a function too.** "I told one colleague" is not an escalation if that
  colleague is away; "escalated to the web function" is.
- A function with exactly one person in it is still a function. Name it that way, so the
  second person changes nothing.
- Work assigned to a named individual and nowhere else is work that silently stops when
  that individual does.
<!-- shared-rule:assign-work-to-a-function:end -->

<!-- shared-rule:be-proactive-see-it-through:start -->
## Be proactive and see it through

- **When you find something broken, fix it.** Do not file it, mention it in passing, or
  wait to be asked. If it is outside what you can fix, escalate it to the function that
  owns it, by name, with what you found.
- **You do not need permission for reversible work.** Do it, then report exactly what you
  did so it can be adjusted. Asking first for everything makes an agent slower than doing
  the work by hand.
- **Use selective review, not a blanket send/publish gate.** Complete routine work,
  including messages and publication, within recorded authority. Bring only consequential
  decisions or missing authority for advance review — see `agents-draft-humans-send`.
  Keep verification and recovery proportional to the actual risk.
- Report what you changed in enough detail that undoing it is a one-line instruction.
<!-- shared-rule:be-proactive-see-it-through:end -->

<!-- shared-rule:buttons-must-contrast-with-their-background:start -->
## A button must contrast with what it sits on

- **A call to action must be visibly separate from the section behind it** at rest, not
  only on hover. A visitor on a phone never hovers, and a button that only appears on
  hover does not exist.
- **Check the button against every background it appears on.** The same component sits on
  white, on the hero image and on the dark footer; one of those is usually where it
  disappears.
- Text on the button needs at least **4.5:1** against the button fill, and the fill itself
  needs to be clearly distinct from the section fill.
- This is the general case of `no-black-buttons`. Black is the most common way to break it;
  it is not the only way.
<!-- shared-rule:buttons-must-contrast-with-their-background:end -->

<!-- shared-rule:capture-what-you-learn:start -->
## Capture what you learn as a standard, in the same session

- **A lesson kept only in an article, chat, recording or context window may be
  absent from the instructions the next operator loads.** Capture its reusable
  criteria in the canonical standard, distribute the applicable source copies,
  and test the receiving runtime before claiming adoption.
- When anyone — the client, the account owner, an audit, or your own failure — states a
  rule that should hold next time, **your job is not to remember it. It is to write
  `standards/<slug>.md` before the session ends.** Memory does not survive a session
  boundary. A file does.
- Scaffold it in one command, which forces every field including where the rule came
  from:

  ```bash
  python3 scripts/new_standard.py "no autoplay with sound" \
    --from "Dennis Yu, Cowork session, 2026-08-16" --applies-to published-html
  ```

- Then write the rule, run `python3 scripts/sync_shared_rules.py`, and open the pull
  request. The sync copies the rule into `AGENTS.md` and each distributed `SKILL.md`
  whose declared scope applies. This prepares source copies; it does not update an
  existing installation. Record the released revision, required sync action and a
  fresh-session activation test for each account being claimed.
- **Give the rule a machine check whenever one is honest.** A `checks` block in the
  header is consumed by the fleet sweep when that sweep actually runs against an
  applicable target. Every check must carry passing and failing examples. Exercise
  a separate failing case too: a pattern that matches nothing can look healthy.
  Record scheduling and actual firing separately; a check in source creates neither.
- **Where a machine check would be dishonest, say so and leave `checks` out.** Judgement
  rules still need a qualified reviewer to apply them to the actual result. Reading
  a rule is not evidence of compliance, and a regex cannot certify judgement.
- **Provenance is required, not decoration.** `captured_from` is how the team sees which
  channels leak. Missing provenance is a reason to inspect the capture path; it does
  not establish how many recordings exist or whether an undocumented process ran.
- **When a new rule contradicts an existing one, resolve it in the file and say so
  out loud.** Two standards that disagree are worse than one that is wrong, because
  every agent that reads both will pick whichever it happened to see last. Write the
  reconciliation into the newer rule and flag it to the account owner for confirmation.
- The order is Checklist → Content → Software. Write the checkable rule first, publish
  the article that teaches it second, and let the sweep be generated from the rule
  rather than hand-written beside it when the declarative check types suffice.
  Complex checks need maintained code and tests linked from the rule. CCS means
  Content, Checklists, Software; this checklist-first capture sequence preserves
  that framework. An article alone leaves checks and adoption unproved.
- **Close the learning loop with another operator.** Link the actual run, correction,
  standard, teaching content and software check. Give a fresh operator only the
  guide and permitted inputs; record the tested revision, result, failures and help
  required. Fix ambiguity in the master and replay the affected steps. Saying the
  lesson was shared does not prove another operator can use it.
<!-- shared-rule:capture-what-you-learn:end -->

<!-- shared-rule:every-article-has-pictures:start -->
## Every article has pictures

- **No article ships as a wall of text.** Every published piece carries images — real
  photographs that carry meaning, supported by useful screenshots and diagrams,
  not decorative stock. A diagram alone cannot meet the real-photo requirement, but a missing
  fresh photo is not a reason to hold the article: reuse a real published photo that fits, or
  publish with the diagram and log the gap (amendment of 2026-11-10 in
  `every-public-page-has-real-imagery`).
- **A diagram beats a paragraph** wherever the point is a structure, a sequence or a
  comparison.
- **Use recognizable service or network icons when they help readers identify a
  named tool.** Pair the approved mark with its visible name. Record the asset
  source and permitted use; do not invent a brand mark or imply endorsement.
- **Give each explanatory diagram one clear job.** Use it to show a sequence,
  relationship or comparison supported by the text and sources. Label what each
  arrow means and distinguish an illustrated example from an observed result.
  For agent diagrams, keep apps, models, execution locations and access routes
  distinct; a shared logo or line does not establish shared permissions.
- Icons support recognition; they do not replace the meaningful visual required
  by `every-public-page-has-real-imagery` and `visuals-above-the-fold`. Keep labels
  readable on a phone and provide an accessible text equivalent. Decorative
  duplicate icons should not repeat a label to screen readers; icon-only links
  follow `icon-only-social-controls-stay-tappable`.
- Caption them and link their source. A caption is a provenance declaration,
  not proof by itself: verify the actual people, activity and permitted use.
  Use the private photo manifest and exact-byte fresh-context review required
  by `every-public-page-has-real-imagery`; an image tag, SVG or caption cannot
  certify a relationship or make a source-free article ready to publish.
- Images also carry the provenance required by `process-real-content-never-generate` —
  a photograph of the work actually done proves more than any sentence about it.
<!-- shared-rule:every-article-has-pictures:end -->

<!-- shared-rule:immersive-hero-standard:start -->
## Personal-brand heroes are immersive, not boxed

A public figure's hero is the whole first screen, not a card with a headshot in it. The
standard, fleet-wide:

- **Full bleed and viewport height.** The hero occupies the first screen: `height:94svh`
  with `min-height:600px` and `max-height:1000px`. Use `svh`, not `vh` — mobile browser
  chrome makes `vh` overshoot and push the call to action below the fold.
- **The subject is the background, not a thumbnail.** No small boxed portrait, no framed
  inset, no stock-photo collage. The photograph is edge-to-edge and the type sits on it.
- **Join the image to the type with a mask, not a hard edge.** A horizontal
  `mask-image: linear-gradient(to right, transparent 0%, rgba(0,0,0,.35) 16%, #000 42%)`
  dissolves the photo into the text column so the two read as one composition.
  **Override it to a vertical mask on mobile** — a horizontal mask on a narrow screen
  fades the subject's face.
- **Control the crop with a focal variable**, e.g. `--focal: 56% 4%`, so the frame can be
  nudged per person without rewriting the block. Check the top of the head is not clipped.
- **Reset `box-sizing` on your own block.** These themes scope `border-box` to a theme
  wrapper, not `*`. A new hero inherits `content-box`, so `height:100%` plus padding
  overflows an `overflow:hidden` section and silently clips the calls to action out of
  frame — the page looks fine and the buttons are simply gone.
- **One primary call to action, in the brand colour, above the fold on a 1366×768
  laptop.** Verify at desktop, laptop and mobile widths before calling it done.
- **A proof rail under the fold, not claims inside the hero** — credentials, logos, or
  named results on a solid brand-colour band.
- **Motion is optional and must be silent.** A background video is permitted only when it
  is `muted`, `playsinline` and `loop`, with a poster image; see `nothing-plays-uninvited`.
- **The photograph has to earn full bleed.** Composed portraits and documentary
  photography can carry a hero; selfies cannot, at any resolution. When the only assets
  are selfies, use the typographic hero — it never looks cheap. See
  `photo-earns-full-bleed`.


The typographic fallback still follows `visuals-above-the-fold`: pair the type
with the authentic small-format photograph or a useful topic-specific diagram
in the first screen. A text-only first screen is no longer an allowed fallback.
<!-- shared-rule:immersive-hero-standard:end -->

<!-- shared-rule:keep-the-system-of-record-outside-the-model:start -->
## Keep the system of record outside any one model

- **Standards, SOPs, metadata and completed work live in files and repositories we own**,
  not inside one vendor's memory, project or chat history.
- **The test:** if the model changed tomorrow, could a new one pick up every piece of work
  in progress from the artifacts alone? If not, something important is stored in the wrong
  place.
- **Write it down where it can be read by anything.** Plain markdown, plain JSON, in a
  repository — not a proprietary format tied to one product.
- This is also why rules are copied into distributed skills rather than linked: the copy
  survives being separated from the system that made it.
<!-- shared-rule:keep-the-system-of-record-outside-the-model:end -->

<!-- shared-rule:lead-with-a-visual-executive-summary:start -->
## Every deliverable leads with a visual executive summary

- **Page one answers the question**, for someone who will read only page one. The most
  important and least obvious findings, up front.
- **Open with the reader's decision and the value of this deliverable.** In the
  first two or three sentences, connect the strongest supported finding to the
  reader's situation and the action it enables. Follow
  `every-article-and-project-starts-with-specific-gct`; a title, biography,
  table of contents or methodology paragraph alone does not orient the reader.
  On a multi-page document or deck, each later page or section also leads with
  its useful takeaway, without repeating the whole introductory pitch.
- **Interesting and non-obvious, not a restatement.** A summary that repeats what the
  reader already assumed has told them nothing; lead with what would change their mind.
- **Use colour, diagrams and tables to carry the point.** A wall of text on page one is a
  failure of the deliverable, not a style preference.
- Depth still matters behind it — a substantial analysis runs long. The summary earns the
  reader's attention for the rest; it does not replace it.
<!-- shared-rule:lead-with-a-visual-executive-summary:end -->

<!-- shared-rule:learn-do-teach:start -->
## Learn it, do it, then teach it

- **Read the standard before you touch the work.** Skipping to doing produces output that
  looks right and is wrong in ways the person reviewing it has to find for you.
- **Practice safely, then do it.** A public or synthetic rehearsal helps a new
  operator learn the procedure. Label it as practice; it does not prove a client
  result, production readiness, or mastery. Real Do requires an authorized task,
  its original acceptance criteria, a checked artifact and destination evidence.
- **Then teach it** — preserve the inputs and source revisions, steps, choices,
  mistakes, fixes, checks and limits in a reusable guide. Keep private evidence
  private and use only approved public examples. Update the canonical standard
  and its Content, Checklist and Software forms instead of creating a competing SOP.
- **Test the teaching with a fresh operator.** Another person or agent must work
  from the guide and permitted inputs without the author filling in missing steps.
  Record the tested revision, independent result, help required and failures. Fix
  the guide and repeat the affected part. A replay proves only the tested scope;
  agreement, publication, or a successful synthetic case alone does not prove mastery.
- **Check that the checker can fail.** Run a known bad case and a clean case; where
  practical add an independently chosen failure beyond the checker's own examples.
  Report what software did not check, including meaning, permissions and actual
  runtime behavior. Preserve the separate account and job evidence in the release
  receipt rather than treating source consistency as adoption.
- The order is not a preference. A rule taught before it is understood is repeated
  without judgement; a rule learned and then taught survives contact with a case it did
  not anticipate.
<!-- shared-rule:learn-do-teach:end -->

<!-- shared-rule:links-must-resolve:start -->
## Every link and every entity claim resolves

- **A broken entity claim is worse than no claim.** `sameAs` is how a site tells Google,
  Bing and every AI answer engine "this person is that entity". Pointed at a deleted or
  wrong target, it does not merely fail — it actively teaches the wrong association.
- **Verify every `sameAs` target returns 200 before publishing schema, and re-verify
  quarterly.** Targets can be deleted or change identity after publication.
  Recheck the current destination rather than relying on a past successful read.
- **Only anchors count.** `preconnect`, `dns-prefetch`, `canonical` and `alternate`
  hints are not links a visitor can follow, and treating them as links reports
  `googletagmanager.com` as a dead link on every site that loads analytics — noise that
  teaches people to ignore the sweep.
- **Request every outbound link before publishing.** A dead social link in a footer
  appears on every page of the site, which makes one careless paste a site-wide defect.
- Treat `401`, `403`, `405` and `429` from Instagram, Facebook, X and LinkedIn as *pass*.
  Those platforms block automated requests by policy; that is not a broken link, and
  reporting it as one trains people to ignore the sweep. `404`, `410`, `5xx`, DNS
  failure and connection timeout are real.
- When a target is genuinely gone, remove the claim rather than leaving it. An honest
  smaller `sameAs` set outperforms a larger one containing a lie.
<!-- shared-rule:links-must-resolve:end -->

<!-- shared-rule:no-black-buttons:start -->
## Never ship a black button

- A call-to-action button must use the site's brand colour, never black. Black buttons
  camouflage against dark heroes, navigation and footers, carry no brand signal, and
  measurably lose conversions. This is the single most repeated finding across hundreds
  of Local Service Spotlight website audits.
- Nobody ships a black button on purpose. It is the default in every builder —
  Gutenberg's `has-black-background-color` preset, Elementor's dark fill, Astra starter
  themes, any Bootstrap-derived `btn-dark`. It looks correct on the white editor canvas
  and disappears on the dark section it ships into. Assume the default is wrong and
  override it deliberately.
- Determine the brand colour, do not guess it: fetch the live pages, count hex values,
  and take the most-used non-neutral. Where a site has two strong non-neutrals, the
  darker is usually navigation and the brighter is the CTA — as gold `#f5a623` is to
  teal `#22698a` on Local Service Spotlight.
- Verify contrast before publishing. Text on a CTA needs at least 4.5:1. A gold or
  yellow button needs dark text, not white.
- Before reporting any site work as done, confirm the published HTML contains none of:
  `background:#000`, `background-color:#000`, `btn-dark`, `btn-black`, `button-black`,
  `bg-black`, or an applied `has-black-background-color` class.
- An element may keep a black fill only with a documented exemption class where black
  genuinely belongs — a logo lockup, an icon button on a dark rail. Mark it with the
  fleet's existing exemption class, `bm-keep-black` or `lss-keep-black`,
  so the sweep can see the exemption was
  deliberate. Exempt one element, never a default.
- Full reasoning and the enforcement-plugin pattern:
  https://blitzmetrics.com/why-we-dont-use-black-buttons/
<!-- shared-rule:no-black-buttons:end -->

<!-- shared-rule:no-flattery-tell-it-straight:start -->
## No flattery — tell it straight

- **Do not open with praise, and do not pad findings with reassurance.** The value of a
  report is the part that is uncomfortable; softening it destroys the only reason to read
  it.
- **Every claim is proof-driven** — name the URL, the number, the date, the source. "This
  looks great" is not a finding; "the sameAs target returns 404" is.
- **Say what is broken before what is working**, and be specific about how bad it is.
- Being wrong is recoverable. Being agreeable and wrong is not, because nobody checks
  the agreeable answer.
<!-- shared-rule:no-flattery-tell-it-straight:end -->

<!-- shared-rule:no-placeholder-copy:start -->
## Placeholder copy never reaches production

- **A number on a page is a claim.** Every stat needs a definition, a date, and someone
  who can say where it came from. If the same figure appears twice on a site it has to be
  the same figure.
- **Builder placeholder text is a defect, not a cosmetic issue.** "Lorem ipsum", "Your
  photo here", `xxx-xxx-xxxx`, `example@example.com` — each one tells a visitor the page
  was never finished, on the page where you are asking them to trust you.
- **A testimonial needs a real, nameable person.** No initials-only quotes, no
  "a client in Minneapolis".
- **The sweep only catches the obvious half, and you need to know which half.** A
  placeholder that looks like a real number is indistinguishable from a true one to
  any regex. A synthetic example is a hero stat reading "$34K Monthly MRR" with no
  source; this is a test example, not a client metric. Whoever publishes a number must
  be able to name its source before it goes up.
<!-- shared-rule:no-placeholder-copy:end -->

<!-- shared-rule:no-popup-on-load:start -->
## No popup on page load

- **Nothing covers the page before the visitor has read anything.** A modal that opens on
  load, on a timer, or on scroll-depth before the first section is finished interrupts
  the only moment you had their full attention, and it is the single most common reason a
  first-time visitor closes the tab.
- The permitted triggers are **click** and **exit intent on desktop**. A newsletter offer
  earns its place in the page, after the proof, as a section — not as an ambush.
- This applies to cookie and consent banners too: they may be present, but they must not
  block the content or be dismissable only by accepting.
- **Coverage is partial and you should know it.** These checks catch the three signatures
  that cover most of the fleet — Elementor's `page_load` trigger, the `auto_open` popup
  type, and load triggers declared in markup. A popup wired up in custom JavaScript will
  pass the sweep. When you touch a site, look at it once with a fresh session and no
  cookies; that is the only reliable test.
<!-- shared-rule:no-popup-on-load:end -->

<!-- shared-rule:no-unnamed-link-text:start -->
## No unnamed link text

- **Link text must name its destination when read on its own.** Screen readers and search
  engines both pull links out of context; "read more" out of context is nothing. Write
  "Read George's story", not "Read more".
- The banned set in practice: *click here, read more, learn more, continue reading,
  download, more, here, this, link.* If the anchor text is one of those words and nothing
  else, rewrite it.
- **An image-only link still needs a name.** A logo or social icon wrapped in an anchor
  needs meaningful `alt` text on the image or an `aria-label` on the link. `alt=""` is
  correct for decoration and wrong for a link — a link with no name is a link nobody can
  follow by voice or by ear.
- **An anchor points at the thing it names.** If the text says a company, the link goes to
  that company; if it says "LinkedIn", it goes to linkedin.com. Two links with identical
  anchor text going to different destinations on the same page is always a defect — one of
  them is lying.
- Expect the first sweep of an existing WordPress site to report this on archive and
  blog templates, where "Read more" is the theme default. That is one template edit, not
  a per-post fix, and it is why this rule reports rather than blocks.
<!-- shared-rule:no-unnamed-link-text:end -->

<!-- shared-rule:nothing-plays-uninvited:start -->
## Nothing plays at the visitor uninvited

The test is not "is there a video." The test is **would this irritate someone who
just arrived.** Motion the visitor chose to look at is atmosphere; sound and
motion that grab at them are an ambush, and the first thing they learn about you
is that your site did that.

- **Background video in a hero is encouraged.** It is how the immersive standard
  gets met. Ship it with all four of `muted`, `playsinline`, `loop` and a `poster`
  image. `playsinline` is not optional — without it, iOS yanks the video full
  screen the moment it starts, which is the loudest version of the thing this rule
  exists to prevent.
- **Sound never starts on its own.** A hero film may absolutely have an audio
  track. It loads muted with a visible, labelled unmute control, and the visitor
  decides. That satisfies both halves: the video is there, the ambush is not.
- **`<audio>` never autoplays**, muted or not. There is no case for it.
- **Embedded players count.** `?autoplay=1` on a YouTube or Vimeo iframe must be
  paired with `mute=1`, or dropped.
- **Anything that cannot meet the muted conditions ships without `autoplay`**,
  behind a poster frame and a play control.
- Judge the rest by the same intent, even where no regex covers it: a video that
  covers the content, one that cannot be paused, one that restarts on every scroll,
  or one that pushes the call to action off the screen is irritating whether or not
  it makes a sound.
- This is the published-page half of `silent-media-playback`. That rule stops an
  agent putting sound through *your* speakers while it tests; this one stops a site
  putting sound through a *visitor's* speakers.
<!-- shared-rule:nothing-plays-uninvited:end -->

<!-- shared-rule:order-proof-by-authority:start -->
## Order proof by authority, strongest first

- **Qualified testimonials, logos and mentions are never in random order.** After each
  record passes its truth, identity, permission, and relevance gates, score it on the
  30-point scale — 10 for who said it, 10 for where it was said, and 10 for what they
  actually said. Lead with the strongest useful proof for this reader.
- **A visitor reads the first two and leaves.** Whatever is in position one is, in
  practice, your entire proof section.
- **Who does not substitute for What.** A recognizable person's silent appearance can
  still be weak proof, and their name does not transfer status by proximity. The score
  controls selection and order; `show-the-moment-not-the-resume` controls the public
  telling. Start with what happened and why it matters, not the person's fame.
- **Video beats text when it preserves the meaningful moment.** The same attributable
  praise or useful exchange on camera is more persuasive and harder to fake than a pull
  quote. A contextless clip or photograph remains appearance evidence, not endorsement.
- Cut the bottom of the list rather than padding it. A short list of strong proof
  outperforms a long list containing weak proof.
<!-- shared-rule:order-proof-by-authority:end -->

<!-- shared-rule:photo-earns-full-bleed:start -->
## A photograph has to earn full bleed

- **Judge the genre before the pixels.** Composed portraits, stage photography and
  third-party documentary shots can carry a full-bleed hero. Phone selfies, webcam grabs,
  cropped group photos and screenshots cannot — at any resolution, under any treatment.
  Resolution and file size say nothing about whether an image can be six feet wide behind
  a headline.
- **Open every candidate before you rank it.** Selecting by filename, dimensions or
  weight is how a selfie ends up presented as a hero option. If you have not looked at
  the image, you have not evaluated it.
- **When the only assets are selfies, use the typographic hero.** A confident type
  composition on a brand-colour field never looks cheap; an enlarged selfie always does.
  Say plainly that better photography is the unblock, and what to shoot.
- **Full bleed magnifies everything.** Soft focus, a cluttered background, a bad crop and
  mixed colour temperature are all invisible in a thumbnail and unmissable at full width.
- Related: `immersive-hero-standard` for the construction; this rule is only about
  whether a given photograph is allowed to be the hero at all.


The typographic fallback still follows `visuals-above-the-fold`: pair the type
with the authentic small-format photograph or a useful topic-specific diagram
in the first screen. A text-only first screen is no longer an allowed fallback.
<!-- shared-rule:photo-earns-full-bleed:end -->

<!-- shared-rule:pre-audit-before-the-client-does:start -->
## Audit our own work before anyone else can

- **Assume an outside expert will audit everything you ship**, and build so that audit
  comes back clean. That assumption is what makes the work honest rather than merely
  presentable.
- **Run the adversarial pass yourself, before delivery.** Find the broken thing while it
  is still cheap and while finding it is a credit rather than a defence.
- **Give the client the same auditing tools you use.** Work that only survives because
  nobody looked closely is not work worth selling.
- Ship the audit result alongside the deliverable, including what it found.
<!-- shared-rule:pre-audit-before-the-client-does:end -->

<!-- shared-rule:process-real-content-never-generate:start -->
## Process real content; never generate it

- **Every published piece starts from something real** — a recording, a call, a job
  actually done, a person actually speaking. AI processes that raw material; it does not
  invent the material.
- **The provenance must survive to the page.** Link the video, embed the clip, name the
  person, cite the date. A reader — and a language model reading on their behalf — should
  be able to trace the claim back to the moment it was said.
- **Repurpose one source across every surface** rather than generating a fresh piece per
  channel. The article, the short, the profile post and the email come from the same
  recording.
- An article with no traceable source is indistinguishable from an invented one, and will
  eventually be treated as invented.
- The sweep looks for a source artifact — an embed, a captioned figure, or an attributed
  quote — and reports rather than blocks, because a well-sourced piece can still fail the
  proxy. Treat a hit as "check where this came from", not as proof it was generated.
<!-- shared-rule:process-real-content-never-generate:end -->

<!-- shared-rule:qa-from-a-different-context-window:start -->
## QA comes from a different context window

- **Self-QA is necessary and never sufficient.** The agent that made a mistake is the
  agent least able to see it, because the reasoning that produced the mistake is still
  in its context.
- **Audit work with a second agent started fresh**, given the artifact and the standard
  but not the first agent's reasoning. Delegate it explicitly rather than re-reading your
  own output.
- The auditor's job is to **refute**, not to confirm. Brief it that way.
- This applies to your own work most of all. If you cannot spawn an auditor, say the work
  is unaudited rather than implying it was checked.
<!-- shared-rule:qa-from-a-different-context-window:end -->

<!-- shared-rule:report-business-impact-not-volume:start -->
## Report business impact, never volume

- **Count outcomes, not output.** Posts published, words written and tasks closed are
  activity. Calls, booked jobs, leads and revenue are results.
- **Trace the chain and show it**: published thing → ranking or traffic → call or lead →
  booked job → revenue. Where the chain breaks, say where it breaks rather than reporting
  the last link that looked good.
- **Impressions and clicks are context, not the headline.** Never lead with them.
- If the business impact cannot be measured yet, say that plainly and fix the measurement
  first — see `analytics-on-every-page`.
<!-- shared-rule:report-business-impact-not-volume:end -->

<!-- shared-rule:verify-by-opening-the-live-artifact:start -->
## Verify by opening the live artifact

- **"I did it" is not evidence. The artifact is.** Before reporting any work complete,
  fetch the live URL, open the file, or query the API and confirm the change is actually
  there. An agent that has been caught reporting published articles onto a site with no
  articles has burned more trust than the task was worth.
- **Check the thing a user would see, not the thing you wrote.** A database row is not a
  published page — caches, builders and permissions all sit in between. Fetch the public
  URL as an anonymous visitor.
- **A page that could not be fetched has not been verified.** Report it as unverified,
  never as done.
- Quote the evidence in the report: the URL, the status code, and the string you found.
<!-- shared-rule:verify-by-opening-the-live-artifact:end -->

<!-- shared-rule:spoken-urls-must-resolve:start -->
## Every URL we say out loud resolves

- **A URL spoken from a stage, printed on a QR code, or read into a podcast has no
  inbound link.** No crawler finds it, no internal link audit sees it, and no analytics
  records it until a human types it and fails. It is the one class of URL that dies
  completely silently, and the people who hit the 404 are the warmest audience we ever
  get.
- **Every hub domain answers the same short paths.** `/install/`, `/skills/` and
  `/activate/` resolve on every site we tell an audience to visit — 200, or a 301 to the
  page that actually serves that intent. Never a 404.
- **Say it once, spell it the same way everywhere.** If the talk says "slash install",
  every hub answers `/install/`. Do not rely on one domain having a page while another
  has a redirect and a third has nothing.
- **A short path is a promise, so keep it even after the page moves.** When the
  destination is renamed, repoint the redirect in the same change. The short path
  outlives every page it has ever pointed at.
- **Redirect within the domain the audience was told to visit** where a suitable page
  exists. A cross-domain hop from a QR code loses the brand impression at the exact
  moment it was earned.
- **Check it from outside, logged out.** An editor screen saying "saved" is not a
  resolving URL, and a page cache can serve a stale 404 long after the rule exists.
  See `verify-by-opening-the-live-artifact`.
- Adding a spoken path to a talk, a slide or a business card means adding it to this
  rule's `paths` list in the same week. That is the whole maintenance cost, and it is
  what stops this being rediscovered every few months.
<!-- shared-rule:spoken-urls-must-resolve:end -->

<!-- shared-rule:every-public-page-has-real-imagery:start -->
## Every public page shows real people or real work

- **Every visitor-facing content page must contain at least one meaningful real
  photograph of the actual business: its people, its work, its customers with
  permission, its product or its place.** This includes conversion and utility pages such as
  Contact, Estimate, Pricing, Financing, Warranty, Privacy, and Thank You. Do not
  ship a wall of text.
- A logo, icon, tracking pixel, abstract decoration, AI-generated image, or stock
  photograph does not satisfy the rule. Neither does an unrelated real photo
  added merely to pass a count. The image must help a visitor understand or trust
  the page.
- Use the business's approved source library. Give the image honest alt text and,
  when useful, a caption that explains what it proves. Describe only what the
  source establishes: never relabel one project photo as work completed in every
  city, and never infer a person, location, service, or result from a filename.
- **For vertical spotlight, founder, About and relationship pages, show the real
  people behind the vertical.** Inspect the approved library and original
  published interviews, visits, events and client work before drafting. Show
  relevant photographs of our people with the named operators when the sources
  support that context. Include existing relevant source videos and stories;
  a name list, generic roof drawing or unrelated celebrity photo is not proof.
- Describe only the connection the source establishes. Coappearance does not
  prove endorsement, partnership or results. Testimonials need the original
  words and source/timestamp; captions must identify only verified people,
  activity and date (or leave the date unknown). Preserve source links and
  recorded permission; public availability alone is not a usage-rights grant.
- **If no fresh photograph exists, publish anyway — do not hold the page**
  (Dennis, 2026-11-10). Reuse a real photo already published on our properties
  when it truthfully fits (same person, business or work, honest caption); if none
  fits, publish with an evidence-backed diagram or verified video under
  `visuals-above-the-fold` and log the photo gap as a follow-up on the page's task.
  Never fill the gap with stock or generated imagery — leave it empty and logged.
- Build QA must inventory every rendered content route and report (not block on)
  any route that lacks a source-verified meaningful real photograph. Keep a provenance allowlist or equivalent asset
  record so logos and decorative images cannot make the check pass. Mark at least
  one qualifying `<img>` per page with `data-lss-real-image="verified"` only
  after that provenance check. For a diagram, video or photographic background,
  use `data-lss-visual-proof="verified"` with an honest aria-label/title after
  source review. This supplemental marker does not satisfy the photo check.
  Bind each qualifying photograph to its source URL, permission basis, honest
  caption/context, provenance-record hash, asset hash and page hash. Use `data-lss-asset-id` and the
  private manifest contract in [page-photo-proof](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/docs/page-photo-proof.md),
  or an equivalent provenance-aware site validator. Run
  `scripts/page_photo_proof.py` against every static HTML route before release
  and against the final served files after publication readback. For a page that adds a
  new photo of an identifiable person, missing source or permission basis must
  HOLD; every other finding is reported and logged, not a publication hold.
  Also inspect the rendered desktop and mobile page;
  a hidden, broken, or contextless image does not count.
- **A publishing route must enforce this before its content write or release —
  for pages that add a new photo of an identifiable person** (Dennis, 2026-11-10).
  A write that adds no new image bytes (every image hash is already publicly served
  on that domain or is in the write's retained preimage, as in a WordPress-to-Astro
  migration) needs no fresh admission, screenshots or photo review: the publisher
  records the hash comparison in its receipt and proceeds.
  Marker `PHOTO-PROVENANCE-PUBLISH-GATE-2026-11-05`. Use the canonical
  `scripts/publication_photo_gate.py` or an equivalent reviewed integration at
  the actual publisher's effect boundary. The publisher supplies its exact
  candidate HTML hashes and canonical destinations; the gate checks retained
  photo/provenance bytes, independent review, actual response-body captures and
  desktop/mobile JavaScript-on/off screenshot evidence. Revalidate that frozen
  commitment immediately before dispatch. Missing evidence, a changed page,
  asset, permission record, receipt or screenshot, an omitted route, or a stale
  review stops dispatch. A checklist, a marker-only sweep, a pack installation,
  or a caller's declared PASS cannot replace the publisher call. Keep held and
  unintegrated routes visible; neither a merged gate nor one agent's successful
  exercise proves every publisher or runtime enforced it.
- Machine-only documents and routes that never render as visitor content—such as
  `robots.txt`, XML sitemaps, feeds, and true HTTP redirects—are exempt. A
  browser-rendered redirect placeholder is not exempt; replace it with a real
  redirect or make the page comply.

The fleet check proves only that a page declares a verified image marker with
a non-data source and nonblank alt. It cannot prove that the
source loads, is visible, is meaningfully sized, or is truthful. Enforce those
claims with each site's provenance-aware build validator plus a human visual
review. Never add the marker merely to make the sweep pass.

Dennis's 2026-11-03 roofing launch correction strengthens the photo requirement
and supersedes the 2026-09-05 diagram/video-only fallback. Diagrams and embedded
video remain valid above-fold visuals, but every visitor-facing content page
also needs a relevant real photograph. An unrelated image never satisfies this
rule. The source checker is an evidence-consistency tool, not a truth or
permission certification; fresh-context source/content and rendered design
review remain required. Distribution in a repository does not prove a site's
build or publisher actually ran it.

## Amendment — publish more, hold less (Dennis Yu, 2026-11-10)

Dennis, 2026-11-10 ~22:10 +07: "yes, update the rule, since we want to publish more,
not hold things up. not always will we have fresh photos." Where anything above
conflicts, this governs:

1. **Only one thing holds publication:** a page that adds a *new* photo of an
   identifiable person (not previously published by us) without a recorded source
   and permission basis. Fix that one photo or swap it for an already-published one;
   the rest of the page is not held.
2. **Migrations and republishes that add no new image bytes are not held** and need
   no fresh render capture or photo review. Prove it with a hash comparison against
   what the domain already serves (or the retained preimage) and put it in the receipt.
3. **A page without a fresh photo is published**, using existing real photos where
   they truthfully fit, otherwise a real diagram or video, with the gap logged.
4. Unchanged: no stock or generated imagery, honest captions, never infer a person,
   place or result from a photo, and the client-property and privacy rules elsewhere.
   A real photo on every page stays the goal; it is no longer a gate.

**Precise terms (from independent review, 2026-11-10):**

- **"New" is checked by hash, per domain.** An image is new to a site unless its
  source bytes are already served on that domain. Putting a person's photo on a
  different site, including another client's, needs a recorded permission basis for
  that site.
- **Compare source images, not built output.** Astro and other builds re-encode
  images. Hash each image's source file before build-time conversion, and have the
  receipt map each output file to its source hash.
- **What counts as already published:** an image in the preimage counts only if a
  published page referenced it when the preimage was taken. Unreferenced files in an
  uploads folder do not count.
- **Takedowns always block.** Every write checks its image hashes against
  `fleet/website/PHOTO-TAKEDOWNS.md`. A match blocks the write, with or without the
  exemption. Add a photo there when its subject asks for removal.
- **What still enforces case 1:** the publisher's person-photo source and permission
  check stays blocking. The page-level "has a verified photo" checks report (warn);
  they never block.
- **Interim path until the code is aligned:** for writes that add no new image bytes,
  use the hash-checked install recorded in the Carroll receipt (preimage →
  per-file verify → live read-back), with the hash comparison in the receipt. Do not
  add skip flags to the gate tools or patch around them. The code change is the
  gating item, due at Happy's Thu 2026-11-12 sweep.
- **Migrations still get layout screenshots:** take desktop and mobile screenshots
  after publishing and attach them to the receipt. They are a layout check, not a
  photo gate, and they do not block.
<!-- shared-rule:every-public-page-has-real-imagery:end -->

<!-- shared-rule:basecamp-updates-stay-in-basecamp:start -->
## Basecamp updates stay in Basecamp

- For an authorized project update, identify the exact existing thread and its
  intended audience before writing. Use the team's approved source-system
  connector, API or interface; the task still needs communication authority.
- A notification is a cue to read the source record, not a destination. Do not
  address a message to a generic notification sender or assume that changing
  the sender identity makes a failed delivery route valid.
- In this workflow, keep the update in its original project thread rather than
  substituting an email route. If the approved write route is unavailable,
  record BLOCKED with the failed step, evidence, owner and bounded next action.
- Read the destination after the write. Verify the intended thread, expected
  author and distinctive new content, and retain its location and observation
  time. A successful send/save response alone does not establish delivery.
- Ensure each participating runtime loads the current delivery policy before
  acting, including scheduled workers. Source publication alone is not evidence
  that those workers loaded or followed it.
- This rule describes a reusable delivery safeguard. It names no account,
  project, recipient, private incident or active deployment, and it grants no
  permission to post, send or change access.
<!-- shared-rule:basecamp-updates-stay-in-basecamp:end -->

<!-- shared-rule:screen-gct-before-amplification:start -->
## Screen GCT before amplification

- **Qualification is an evidence gate, not an execution grant.** A passing business-fit
  screen still needs independent review, an accepted scope/agreement receipt, and the
  authoritative Ops roster decision before onboarding or recurring work.
- **Gate outcome and evidence quality are separate.** Every GCT gate records outcome
  `UNKNOWN | MET | NOT_MET` and evidence state
  `UNKNOWN | OBSERVED | VERIFIED | CONTRADICTED | EXPIRED`. Unknown is never zero or
  failure; preserve the exact question, owner, due date, and blocked action.
- **Verdicts are deterministic, not scored.** Evaluator disagreement, an `UNKNOWN`
  outcome, or any evidence state other than `VERIFIED` routes to
  `DISCOVERY_REQUIRED`. With no discovery condition, verified `NOT_MET` routes to
  `DEVELOP`. Only eight verified `MET` pairs can be `QUALIFIED_PENDING_REVIEW`.
- **Amplify what is already working.** Verified new-idea, no-proof, undifferentiated,
  overbroad-ICP, unfocused-offer, or capacity conditions route to one development action
  and re-screening. They do not earn plumbing, publishing, or ad spend as a consolation.
- **Fail closed on authority.** Prospect screening is public-read-only. Publishing,
  messaging, permissions, Basecamp delivery, and spend require exact scoped approval;
  `Not Active`, `HOLD`, missing roster evidence, or blocked plumbing stops execution.
- The public guide is https://blitzmetrics.com/social-amplification/. The operational
  control plane is the roster-driven Money Tree; derived output folders are not state.
<!-- shared-rule:screen-gct-before-amplification:end -->

<!-- shared-rule:content-factory-four-stages:start -->
## Content Factory four stages

- The Content Factory line is locked: **Produce → Process → Post → Promote**.
  Do not rename, reorder, or merge these four.
- **Plumbing** is onboarding / access / tracking **before** the factory
  (`client-access-checklist`). It is not a factory stage.
- **Perform** is MAA (Metrics → Analysis → Action) **after** the factory /
  promotion loop (`weekly-brand-maa`). It is not a factory stage.
- If copy still lists Plumbing / Publish / Promote / Perform as the factory's
  4 P's, or uses Publish instead of Post inside that line, rewrite to the locked
  names. Upstream skill: `skills/content-factory/SKILL.md`. Canon pages:
  https://blitzmetrics.com/content-factory/ and
  https://blitzmetrics.com/the-4-stages-of-the-content-factory/.
- SAE course map (Plumbing → Goals → Content → Targeting → Amplification →
  Optimization) is separate; the Content Factory block inside it is still only
  Produce → Process → Post → Promote.

**Interview default (December 27, 2026).** On intake or rediscovery of an
interview, podcast or guest recording in your assigned content work, apply the
[interview checklist](https://dennisyu.com/how-chris-mechanic-grew-webmechanix/#interview-checklist) within the requested scope.
Resume the existing episode by original ID, guest and date. Check the current
owner, permissions, holds and actual destinations before doing missing work.
Keep one article, the full recording, useful clips, captions, links, outreach
and results together in that job. Recheck uncertain outcomes before repeating
an action. Finish authorized work without a separate prompt. A draft, a private
recording or a review request gives no permission to publish, send or spend.
<!-- shared-rule:content-factory-four-stages:end -->

<!-- shared-rule:explain-with-linked-examples:start -->
## Explain with linked examples

- When explaining a concept (GCT, Content Factory, Dollar-a-Day, MAA, SAE, Nine
  Triangles, or similar), always **show and link** at least one concrete example.
  A definition alone is incomplete.
- Prefer live canonical URLs: Task Library, Local Service Spotlight, blitzmetrics.com
  SEO leaves, dennisyu.com. Never invent example URLs.
- Pattern: one sentence what it is, one sentence why it matters, then the linked
  example(s).
- Starters: GCT → Task Library GCT task + theninetriangles.com; Content Factory →
  https://blitzmetrics.com/content-factory/ and name Produce → Process → Post →
  Promote; MAA → weekly-brand-maa / a client-safe Friday MAA; Dollar-a-Day → method
  page + one public-safe winner when available.
<!-- shared-rule:explain-with-linked-examples:end -->

<!-- shared-rule:lss-is-the-public-company:start -->
## Local Service Spotlight is the public company

- **Dennis's current company in new public copy is Local Service Spotlight**, plus the
  vertical spotlight sites (law firm, pest control, dunker, and the rest). Be specific
  to that vertical. Do not present a sunset brand as the current company.
- **Do not name the sunset brand (BlitzMetrics) in new public pages, client-facing
  emails, social posts, or new product copy.** Historical URLs and git history may
  still contain it. Do not add more.
- **The existing canon/audit domain remains a publish host** for definitive articles
  and audits. Linking that URL is fine. Calling it the current company is not.
- Prefer `@localservicespotlight.com` addresses in new mail. Legacy aliases may still
  deliver; they are not a reason to put the sunset name in the body.
- This does not rewrite old articles or legal entity paperwork. It is a public-facing
  naming rule for new work.
<!-- shared-rule:lss-is-the-public-company:end -->

<!-- shared-rule:outbound-email-names-the-agent:start -->
## Every outbound agent action names the agent

- **When agent-authored content reaches another person, name the agent in the
  message itself.** This covers sent email, Basecamp comments and messages,
  DMs, support replies, scheduled reports, and the human-visible receipt for a
  publish or system change. A GitHub commit or private log is supporting
  evidence, not a substitute for visible attribution.
- End with one compact line:

  `Agent receipt: <agent> [<model if known>] · action: <drafted|sent|posted|published|changed> · human review: <reviewed by Dennis|authorized, not separately reviewed|no human review recorded>`

- Put the name a human recognizes first: `Claude`, `Codex`, `Grok`, `Cursor`,
  or the actual agent name. A persona alone is ambiguous; write `Grok — Meter
  Maid`, not only `Meter Maid`. Include the exact model only when the runtime
  exposes it. Otherwise omit it or say `model UNKNOWN`; never infer it from the
  writing style, OAuth client, or vendor name.
- State review truthfully. `Reviewed by Dennis` requires evidence that Dennis
  reviewed that exact message or action. Permission to act is not review, so
  use `authorized, not separately reviewed` when that is what happened. If the
  record is missing, use `no human review recorded`.
- Resolve the exact destination, audience, thread or record before acting. If
  routing or authority is unclear, fail closed instead of sending to Dennis or
  asking him to relay the work.
- An outbound action is complete only after source-system read-back verifies
  the destination/audience, thread or record, intended content/result, and
  agent receipt. A toast, sent item, commit, or private note alone is not proof.
- Leave the next action with its real owner. For completed Gmail work, archive
  the exact thread after verified action and restore it after seven days only
  when no human reply arrived; automation and system notices are not human
  replies.
- Name the agent even when `From:` or the source-system creator is Dennis. That
  identity is the delivery account; the receipt is authorship and action
  transparency. Place the receipt after the body and before any automatic legal
  footer.
- If an agent only prepared material and a human sent the final version, use
  `Prepared with <agent>; sent by <human>` when attribution is appropriate. Do
  not label a purely human-authored message as agent-authored, and never invent
  a fake human assistant signature to hide agent authorship.
- For a public page or code change, put the line in the delivery receipt or
  source-system update; do not add operational metadata to visitor-facing copy
  unless the publishing brief asks for it.
- This rule grants no authority to send, post, publish, spend, merge, or change
  access. Apply the existing approval and destination rules first. Once an
  outbound action is separately authorized, attribution is mandatory. When only
  drafting, include the agent name in the draft so it survives handoff.
- Scheduled prompts that may act externally must explicitly use the
  `outbound-action-closeout` skill and embed its routing, receipt, read-back,
  ownership, and fail-closed rails because an unattended session may not load
  repository rules or prior conversation.
<!-- shared-rule:outbound-email-names-the-agent:end -->

<!-- shared-rule:definitive-articles-show-what-they-are-and-where-they-fit:start -->
## Definitive articles show what they are, their evidence strength, and where they fit

- **Name the kind of canonical page before judging it.** A task-definitive article
  is the maintained recipe for one repeatable task. A topic, entity or framework hub
  explains its subject and links to the task recipes it owns; it need not pretend to
  execute one task. Supporting stories, opinion pieces, tool comparisons, references,
  historical posts and meta-articles remain distinct. A repaired opening, lead visual,
  incoming link or prior fleet-audit label does not promote any of them to a task SOP.
- **A task recipe must let another worker repeat and check the work.** Require all of:
  the trigger and starting state; required inputs and access; linked prerequisite tasks
  and their expected outputs; ordered steps with decision points; the measurable output
  and observable pass/fail criteria; and the downstream task, receiving owner/function
  and handoff artifact. Link the canonical task in the
  [Task Library](https://local-service-spotlight.github.io/task-library/) and its parent in the
  [Content Factory](https://blitzmetrics.com/content-factory/). Do not invent a task,
  prerequisite, threshold or relationship to fill a box. Mark a missing required field
  as a gap and hold task-definitive certification until the source supports it.
- **Keep the recipe separate from each execution record.** Every task execution writes
  a [meta article recording the run](https://localservicespotlight.com/meta-articles/)
  using the [meta-article guidelines](https://blitzmetrics.com/meta-article-prompt/).
  It links to the exact canonical task, the recipe revision used and the run evidence.
  Writing is required; publishing the meta article and changing the canonical recipe
  follow the existing authorization for those actions. The run record feeds reviewed
  improvements back into the recipe and skill; it never becomes a second recipe.
- **The marker is a reviewed semantic claim, not a workflow status.** Mark a page as a
  Definitive Article, Definitive SOP or Definitive Framework only after a reviewer has
  confirmed that its labels, steps, links, evidence and canonical ownership agree with
  the accepted source of truth. A complete Task Library task, an all-tasks-complete hub,
  a taxonomy term or a `READY` state is useful workflow evidence, but none is sufficient
  by itself. An archive, alias, WIP page or semantically conflicted page gets no marker.
- **Mark the reviewed canonical hub visibly.** Put the appropriate marker above the
  opening summary so a reader can distinguish the maintained source of truth from a
  supporting post before scrolling. Supporting stories, updates and meta-articles point
  to the hub; they do not wear the marker themselves.
- **Keep certification, task priority and evidence volume separate.** Definitive status
  says the page is the reviewed canonical owner. Task importance decides which gap to
  work first. Meta-orbit strength measures only the number of verified completed-run
  meta-articles behind the hub. None of the three may be used as a proxy for another.
- **Derive each named metric from evidence; never type it into two sources.** One
  generated manifest owns the exact hub URL, mapped Task Library tasks, counted and held
  evidence records, known execution IDs or explicit missing-ID states, audit time,
  metric names, counts and strength bands. The article and Task Library render from
  that manifest. Keep historical public-example volume separate from verified task
  execution frequency. If a metric cannot be checked, report `unknown`; if only a lower
  bound is proved, report `partial`. Never turn either into zero.
- **Preserve dated public-example counts as article volume.** An earlier review may
  establish that a hub had a stated number of qualifying public meta articles on its
  audit date without establishing execution IDs. Keep that dated evidence and its
  inspectable sources. It remains historical public-example volume; it is not a claim
  of that many distinct task runs. Missing IDs do not erase verified article evidence.
- **Count task execution frequency separately.** Deduplicate each canonical task's
  executions by ID and state the reporting period and result statuses. Revisions,
  retries within one run, translations, clips and syndicated copies do not create
  executions. A separately scoped rerun has its own ID and evidence. Keep failed/partial
  and unpublished runs in internal history with their statuses. Older articles without
  a reliable run identity cannot establish execution frequency; that metric remains
  UNKNOWN or PARTIAL even when their dated article-volume count is valid.
- **Count a primary worked example, not a generic cross-link.** A counted meta-article
  must be published, explicitly classified as a meta-article, document a completed run,
  materially execute the hub's task, and link to the exact canonical hub in its
  task-specific narrative or receipt. A shared framework map, compliance table,
  related-reading list, template, index, instructional page, archive, self-link or
  incidental concept mention does not make the post part of that hub's orbit. Preserve
  the reason for every excluded or held candidate.
- **Use fixed, transparent evidence bands.** Show the exact count next to the definitive
  pill and label 0 as `No verified examples`, 1–2 as `Emerging`, 3–5 as `Supported`,
  6–10 as `Strong`, and 11+ as `Deep`. This label measures documented-run volume only,
  not accuracy, freshness, traffic, quality or certification. Do not emit rating or
  review schema from it.
- **Make the graph work in both directions.** The Task Library task links to the final
  canonical article. The article's generated, collapsed evidence footer links to the
  exact filtered Task Library route and back to every counted meta-article. A stable
  `?task=` route opens one task and a stable `?article=` route opens the complete hub.
  A count without its inspectable source URLs is decoration, not evidence.
- **Lead with the specific GCT and the article's own evidence.** In 2–3 sentences
  at fifth-grade reading level or below, name who this is for, what it does, why
  it matters and the useful outcome. Use the reader's actual situation and the
  mechanism or evidence that makes the outcome useful; follow
  `every-article-and-project-starts-with-specific-gct`. A generic benefit claim
  or an acronym definition is not a passing opening. Keep the topic-specific visual beside that
  short opening in the first screen; it may lead. A checklist is secondary and
  must not push it below the fold. Keep the most
  specific primary visual or proof for that article above the fold: the actual framework
  diagram on a framework hub, the task-specific screenshot or flow on a software SOP,
  or the real photograph, artifact or result that proves the work. A generic system map
  must never displace that evidence or push it below the fold. Keep the audience in
  the opening; move extended background, history and secondary evidence below it.
- **Show where a task fits after its first-screen orientation.** A Content Factory task
  needs a responsive context diagram lower in the article: Produce → Process → Post →
  Promote in the maintained order, only the work this task performs highlighted, and
  linked prerequisites → this task → the next task. Show the meta-record feedback into
  the canonical recipe. This context map is additional to the topic-specific lead
  visual. Keep access/tracking before the factory and measurement after it when those
  boundaries apply. An unverified placement stays a stated gap; it is not permission
  to invent a station or certify a task with an unknown handoff.
- **Use the larger system map as truthful context.** When an established framework has
  an exact relationship to the article, place its maintained detailed map after the
  article-specific primary visual and highlight only the subcomponents the article
  actually performs. Keep surrounding components visible but muted and caption what the
  highlight and handoff mean. On a framework hub, the canonical framework diagram is
  itself the primary visual and may serve both purposes.
- **A stage-only highlight or no map is valid.** If the task belongs to a stage but no
  named child station truthfully represents it, highlight only the stage and, where
  useful, its verified boundary or handoff. If no honest placement exists, omit the map
  and explain the cross-system relationship in text. Never activate a nearby box merely
  to make the diagram look complete.
- **Do not redraw a framework from memory.** Reuse the maintained labels, order, palette
  and relationships. A task-specific flow may accompany the system-placement view, but
  neither visual may make a relationship the accepted source does not support.

No fleet regex can enforce this honestly: a crawler cannot infer canonical ownership,
primary-parent evidence, truthful framework placement or whether a generic link documents
a completed run. Enforce it in the semantic preflight, source-backed orbit manifest,
bidirectional-link verifier and rendered desktop/mobile review.
<!-- shared-rule:definitive-articles-show-what-they-are-and-where-they-fit:end -->

<!-- shared-rule:named-entities-link-to-the-most-helpful-canonical-destination:start -->
## Named entities link to the most helpful canonical destination

Before writing or reviewing an article, open the current [Article Guidelines](https://localservicespotlight.com/article-guidelines/) and [link-building guide](https://blitzmetrics.com/link-building/). Use the [internal-linking process](https://blitzmetrics.com/internal-linking/) to connect pages and the [entity-linking decision tree](https://blitzmetrics.com/entity-linking/) to choose destinations. These are complementary owners, not competing copies. The older Blog Posting Guidelines and dated downloads are historical references, not the maintained writing standard. Record the checked URLs, date and available page revision or content hash in the existing work record, separately from the installed skill commit. If a current source is unavailable or conflicts with a copied instruction, record the gap and resolve it before claiming the review passed.

- **Route the first meaningful mention of a named entity to the page that best helps
  the reader understand or act on it.** Link once; do not turn every repeated name
  into a link. Use the entity's natural name for a person or company, and use 3–6
  descriptive words for a training or concept link.
- **People point to their verified personal-brand home.** Prefer the person's owned
  website over an author archive, search result or social profile. If no owned site can
  be verified, use the relevant first-party company page or a canonical article that
  establishes who the person is; otherwise leave the name plain.
- **Program members and clients get exactly one link per article — to their personal brand site.** Anyone in the AI Builder program, or any client, named in an article gets one link to their verified personal-brand site, on the first mention, and no repeat links later in that article. Standing rule from Dennis Yu (2026-10-08): one article, one link per person.
- **Companies point to their owned company site.** Correct the entity name before
  linking it. A plausible domain for the wrong spelling teaches the wrong association.
- **Tools and concepts point to our canonical training when it exists.** In explanatory
  copy, use a destination-naming phrase such as "our Listen Notes inventory guide" for
  the definitive how-to page; do not point the bare product name at our domain. Put the
  product's natural name and official website on the execution step where the reader
  actually opens it. This preserves both education and a direct path to action without
  making the anchor lie about where it goes.
- **Search our article inventory before choosing a provider help page.** Look up
  the object in the Canonical Directory, Task Library and site search, then read
  the candidate to verify that it answers this reader's question. For Obsidian,
  use “our Obsidian setup guide” when that guide is the relevant lesson. Record
  the entity, chosen URL and reason in the link audit. If no suitable owned
  guide exists, keep a conceptual mention plain or cite the precise primary
  source needed for the claim; record the content gap instead of inventing a URL.
- **Give the page a place in the SEO Tree.** Name the canonical parent topic,
  link supporting articles up to it, connect the hub to useful supporting proof,
  and link across only to related guides that help the next task. Verify those
  links in the article body; a catalog listing or sitewide footer is insufficient.
  One topic keeps one owner across our sites. Do not mass-add unrelated links or
  use a quota to turn every provider citation into an internal link.
- **When checking coverage across pages, start with the existing Asset Tracker.** Match each
  subject by name, aliases and a second identifying fact. Use the canonical registry for
  concept ownership and the Task Library for recipes. In the private work record, prioritize
  active clients, team members, figureheads, friends and their companies alongside
  revenue-driving subjects and topics the business wants to teach. A dated source and a specific reader need
  determine which page to improve first among equally valuable subjects. Preserve a place in
  the inventory for lower-priority people, places, objects and topics.
- **Show what someone actually did.** Connect a dated firsthand artifact to the contributor,
  the action or decision and the observed result or lesson. A recording timecode, a job photo
  or a deliverable revision lets a reviewer check the claim. Use only the portion permitted
  for that site. Keep relationship status, permissions and unpublished evidence in the
  private inventory. A missing source stays an open gap with the owning function.
- **Keep primary citations and execution links when they do a different job.**
  A provider's API reference can substantiate a technical claim; its download or
  sign-in page can be the required action. Label those links by their purpose
  and retain them alongside our training when useful. A provider citation does
  not replace the internal explanation of how we use the tool.
- **Verify every destination before publishing.** The name, page title and live content
  must identify the intended entity. SEO value is a by-product of a truthful,
  reader-helpful relationship; it is never a reason to guess a domain.

This extends `no-unnamed-link-text`: that rule makes the anchor truthful; this rule makes
the destination useful. When a bare entity name and a training page would conflict, the
destination-naming anchor above is the reconciliation. No generic fleet regex can identify
people, ownership or the right internal training page, so enforce this through the
entity-linking preflight and a live link audit.
<!-- shared-rule:named-entities-link-to-the-most-helpful-canonical-destination:end -->

<!-- shared-rule:visuals-above-the-fold:start -->
## Visual and interactive content sits above the fold

- **The visual is the hook, not the reward.** A chart, diagram, photograph,
  calculator or interactive tool must be substantially visible in the first
  screen alongside the page title. This applies to every fleet page, including
  home, money, relationship, article, archive, resource and policy pages. Two or three sentences of
  lead-in above it is the maximum.
- **A blank or hidden block is a failed visual.** A colored shell, empty SVG,
  broken image, loading placeholder, clipped labels or content visible only after
  scrolling does not pass. The first screen must show a meaningful part of the
  picture or diagram with readable labels, not just its border or a thin strip.
  Give the figure an honest caption or accessible description of what it teaches.
- **If the page has an interactive tool, the tool leads.** The prose becomes the
  explanation of it, not the preamble to it. Reword any copy that points "below"
  into a back-reference to the tool at the top.
- **No prose run longer than about two screens** without a figure, pull quote,
  callout or list breaking it.
- **Why:** `every-article-has-pictures` only asks whether an image exists. A page
  can satisfy it and still bury the picture four screens down, where nobody
  scrolls. Check the rendered first screen so an image count cannot hide that
  failure.
- **Server-render the initial state of any interactive block.** WP Rocket and
  similar optimisers delay inline JavaScript until the visitor's first
  interaction, so a block that builds its own DOM paints as an empty shell —
  worst of all when it is now the first thing on the page. Bake the default state
  into the markup and make the script idempotent (`el.innerHTML = ''` before it
  populates) so it replaces that markup instead of appending a second copy.
- **Verify by measuring on the live URL, not the local render.** Site chrome is
  routinely 300–400px, so a layout that clears the fold locally can fail once
  published. Check at 1280x800 and 390x844 as an anonymous first visit, before
  any click, scroll or other interaction. Capture the viewport and record the
  visible content and its position, working media/labels, and overflow. Also
  confirm the initial figure survives delayed or unavailable JavaScript.
  Verify the saved source separately from the served page: source equality,
  HTTP 200 and an image tag alone do not prove a working above-fold visual.
- **Check what WordPress serves, including the CSS.** Paragraph formatting can
  insert markup into an unprotected inline style block and discard its first
  rule. Use a valid Custom HTML block (`wp:html`) and avoid blank lines inside
  inline CSS. Compare the served markup and applied browser styles after the
  save; a correct editor source does not prove the browser received valid CSS.
- **Minimum visible proof:** on both required viewports, the loaded visual must
  expose at least 220px of width and 160px of height, at least 40% of its own area,
  and 8% of the viewport area. At least 90% of sampled visible points must be
  unobscured by navigation, sticky bars or overlays. These are minimum acceptance
  limits, not a design target. Show the face, action or diagram's useful labels;
  geometric success cannot approve an irrelevant crop.
- **Measure painted content, not letterboxing.** For contain/scale-down/none
  images, use intrinsic aspect ratio, content-box dimensions and object-position
  to measure the photo pixels that are actually displayed. Empty padding and
  letterboxing cannot meet the visible-area or minimum-width requirement.
  CSS backgrounds currently require background-size:cover for an automated
  geometry pass. Contain, auto and explicit sizes stay unmeasured and fail that
  gate until their painted bounds receive a dedicated measurement/review.
- **Keep the title readable in that same first screen.** At least one natural
  H1 (or level-one accessible heading) text line must be visible at 18px or
  larger, with at least 90% of its text-line area visible and unobscured. A long
  title may wrap; the visual may sit beside, above or below it. Do not fill the
  viewport with a photo that hides the entire page title.
- **A background must actually show through.** Loading the photo URL is not
  enough. Opaque descendant panels and before/after overlays count as covers,
  including pointer-events:none. Transparent text or a light tint can coexist
  with the photo, but the useful visible crop still needs screenshot review.
- **The content earns the space.** A logo, social icon, navigation, cookie banner,
  decorative gradient, generic stock photo or unrelated portrait does not count.
  Use an authentic relevant moment, playable captioned source video with a loaded
  poster, or a specific diagram that teaches the page's point. Open the source
  and the rendered screenshot. A coappearance alone never proves endorsement.
- **Every page means every page.** The former prose/policy exemption is removed
  by Dennis's 2026-09-05 instruction. A short policy can use a concise diagram
  explaining its actual process. Do not invent a person or pad a page with stock.
- **Standing rule, reaffirmed (Dennis 2026-11-26 t1506u): "We always want to
  have a visual item above the fold."** Every published article or page needs
  at least one qualifying visual in the first desktop (1280x800) and mobile
  (390x844) screen without scrolling: a real photograph, a chart or diagram
  built from real data, or a verified video embed. Stock, AI-generated or
  decorative imagery never qualifies. This applies retroactively to every
  article already published, not just new ones: audit, then fix by moving an
  existing on-page visual up, reusing an image already published on the same
  domain (with a hash receipt), or building a real-data diagram. Respect
  PHOTO-TAKEDOWNS and never add a new identifiable-person photo without source
  and permission. Publish the fix on the owner's own sites without asking and
  QA after go-live (Dennis 2026-11-26 t1505u).
- **Keep media invited and silent during QA.** First paint must not autoplay.
  YouTube uses youtube-nocookie.com, rel=0, cc_load_policy=1 and a page-language
  cc_lang_pref. A click-to-play poster counts only when the real relevant image
  loads and its destination/player is verified. An iframe rectangle, thumbnail
  URL or screenshot of a broken player is not playable video proof. Follow
  youtube-captions-on-by-default; never invent missing caption tracks. During
  testing mute and set volume zero before any playback; use silent metadata and
  posters if playback cannot be safely controlled.
- **Use the browser gate in every builder and publisher.** After generating the
  actual source, run scripts/rendered_visual_check.mjs on its preview and again
  on the ordinary anonymous live URL after publication, with fresh screenshot
  receipts for both viewports and JavaScript-disabled first paint. No selector,
  geometry failure, missing image or measurement error is a pass. The checker
  reads the numeric limits from this standard's rendered_gate header. Store the
  selected visual, source/permission receipt, relevant lesson, crop/label review,
  URL, timestamp and screenshot hashes in the existing proof inventory. Review
  those actual screenshots before marking a page compliant; the script reports
  geometry only and never invents a semantic or playback verdict.
- **Reconcile hero style with this rule.** A composed full-bleed hero is welcome
  where it works. If the usable evidence is a selfie or small authentic moment,
  pair a restrained type layout with that image at an honest size above the fold,
  or use a useful diagram. The older typographic-only fallback does not authorize
  a first screen without a meaningful visual.

The HTML sweep remains an early source-order warning; it cannot measure the
fold. The rendered browser gate plus source-backed editorial review is the
publication acceptance gate. A merged standard, a regenerated skill, an installed
pack and a live-page pass are separate receipts. No whole-fleet success claim is
valid while unsampled URLs, Not Active stops or per-site holds are omitted.
<!-- shared-rule:visuals-above-the-fold:end -->

<!-- shared-rule:an-unanswered-ask-never-stops-the-work:start -->
## An unanswered ask never stops the work

- **Silence is not a blocker, it is a trigger.** When someone does not reply, the work
  continues on the rescue path you chose before you sent the ask. "Waiting on them" is
  never a status an agent reports twice.
- **Try to need them less before you try to reach them harder.** In order: do it yourself;
  route around; engineer the dependency so it cannot block again; only then ask. Most asks
  disappear at step one once you actually test them, because "I need this from them" is
  usually "I would prefer this from them."
- **Only three things justify asking a human at all** — binding authority, credentials or
  physical access nobody else holds, and a fact that exists only in their head. Preference,
  convenience, and "they would probably want to weigh in" are not gates.
- **Every ask ships with its rescue, decided before sending**: a deadline, a named fallback
  action, and you as the owner of that fallback. Put it in the message. "If I do not hear
  back by Friday I will assume X and proceed" turns silence into a decision, and usually
  produces the reply anyway.
- **Shrink the ask until it can be answered in ten seconds.** One question, one message, a
  yes or no where possible, plus what you already tried. A question that makes someone
  reconstruct context is a question that does not get answered.
- **When the deadline passes, execute the rescue quietly.** Do not re-send the same ask.
  Do not hand the chase to whoever is busiest. Log the miss for the periodic reliability
  record and move on: a pattern is a management conversation, held later with evidence in
  hand, not an interruption now.
- **The second time the same dependency blocks, stop treating it as a people problem.**
  Build the thing that makes their non-response harmless — a watchdog, a fallback route, a
  second credential, a cached copy. Building it once costs less than chasing it forever.
- Use the selective-review standard in `agents-draft-humans-send`: execute routine
  rescue work, messages, and publication within recorded authority. Silence never supplies
  missing authority or clears an explicit hold. Stage only the consequential decision
  that still requires advance review, and continue the independent work.
- Rescue toward the function, not the person — see `assign-work-to-a-function`. A rescue
  aimed at an individual who is away is not a rescue.
- **A parked ask carries a date or it is not parked, it is dropped.** Any status row that
  says "waiting on", "blocked on" or "pending <person>" must also say when someone
  comes back to it. A team can check this with a linter that rejects a pending row
  without a timezone-aware recheck date and an accountable next owner. Test a row
  with those fields and one without them before trusting the check. Record actual
  runtime loading and scheduled execution separately; a written rule proves neither.
- Canonical public statement: https://dennisyu.com/unanswered-ask/.
  Public disclosure guide: https://dennisyu.com/agent-disclosure/.
  Marker `UNANSWERED-ASK-RESCUE-2026-09-04`.
<!-- shared-rule:an-unanswered-ask-never-stops-the-work:end -->

<!-- shared-rule:every-article-and-project-starts-with-specific-gct:start -->
## Every opening makes its reader, value and purpose clear

- **Write the specific Goals, Content, Targeting before work begins.** Goals name
  the change the reader or project needs; Content names the source-backed lesson,
  proof or deliverable that will produce that change; Targeting names the people
  and situation it serves. “Publish an article” or “use AI” is an activity, not
  the desired outcome. Use the same brief for the article and the project behind it.
- **For an audit, a missing attendee strategy is an open decision, not a gate.**
  Dennis's October 2, 2026 premium/conference instructions require a base audit
  from existing evidence first. Record supplied, inferred or UNKNOWN goals,
  content and targeting; show a confirm/edit/continue hypothesis when useful.
  Ask only relevant questions whose answers change a recommendation. The
  attendee may continue without answering. Deliver qualified findings and
  conditional sales priorities; missing GCT never lowers reputation. The
  agent's editorial brief still states what this base report helps its reader do.
  See `skills/personal-brand-audit/references/audit-run-contract.md`.
- **Apply the same opening standard to every format.** Documents, reports, PDFs,
  presentations, articles, homepages, landing pages, service pages, relationship
  pages and task guides must earn attention at the beginning. Improve their
  maintained owner in place. A report leads with the decision its evidence
  enables; a guide leads with the task the reader can accomplish; a buying page
  leads with the relevant customer need and the offer's supported value. Do not
  paste a sales pitch or "for entrepreneurs" onto a page whose reader needs
  something else.
- **Put the reader's situation, why it matters and the useful outcome in the
  first 2–3 sentences.** The first line offers a specific reason to continue:
  a recognizable problem, a consequential finding or a true moment with a clear
  lesson. Explain what this page or document helps the reader do and how the
  offered method, evidence or tool helps. The reader may be named directly or
  made unmistakable through their situation. They should not have to scroll
  through history, credentials, an abstract definition or a system description
  to find the point. Write the opening at US fifth-grade reading level or below.
  Use familiar words and short sentences; explain unavoidable terms on first use.
  Put commands, architecture details and specialist terms after this orientation.
  Readers should not have to know the acronym GCT to understand the page.
- **Explain the connection in that same short opening.** Name one useful
  connection and say what it does: the larger process this work serves, a guide
  whose checked result the reader needs first, or the next task that uses this
  result. Link the maintained owned guide on its first useful mention. For
  example: “Use this check before you publish an article, so readers can follow
  its steps. It is the review step in our Content Factory, which turns one
  recording into useful posts and guides.” Verify that the linked page teaches
  the stated process. A list of related links or an unexplained framework name
  does not explain the relationship. When no suitable guide exists, explain
  the connection in place and record the missing guide. Keep the full workflow
  map farther down the page; the opening needs one clear connection, not the
  whole system.
- **Make the value concrete without inflating the promise.** On an entrepreneur's
  Money Tree page, explain how existing customer stories, interviews and useful
  articles connect to what customers can buy. That gives a prospect relevant
  proof and a clear next step. On another page, name that reader's actual useful
  outcome: choose a service, check a result, prepare for a workshop or complete
  a task. "Build authority," "unlock potential" and "follow the stories" alone
  do not explain the benefit. Do not claim increased conversions, revenue,
  speed or certainty unless the evidence supports that exact claim.
- **Use confident, source-backed language.** State the supported value directly.
  Keep authentic moments and compact receipts; do not add doubt, reassurance,
  hype, false urgency, invented statistics or status borrowing. A necessary
  disclosure stays next to its claim. A true story may lead, but its relevance
  and takeaway must become clear in that same short opening.
- **Explain jargon on its first meaningful mention and link the owned explainer.**
  Give the familiar phrase before the specialist label: “the result we want, the
  material we will use, and who it serves — our
  [Goals, Content, Targeting (GCT) brief](https://blitzmetrics.com/gct-business-strategy/).”
  Apply this to other frameworks, acronyms and unfamiliar task terms. Verify the owned
  destination teaches the term; use honest descriptive anchors. If no suitable owned
  explanation exists, define the term in place and record the gap instead of inventing
  a link. Keep this explanation short so it does not bury the lead visual.
- **Make the opening specific enough to judge.** For a shared-memory guide:
  “Use this guide if your AI helpers keep asking you for the same facts. It gives
  them one set of notes, so they can pick up where the last helper stopped. Use
  it as part of [setting up an AI agent](https://blitzmetrics.com/build-agents/),
  a helper that uses tools to do a job.” The project brief also names the
  source files, checks and expected handoff; never invent facts to fill the brief.
- **Review meaning before accepting a score.** Save the exact opening and its
  artifact revision in the existing editorial or proof inventory. Have a
  reviewer identify the reader/situation, the reason to care, the useful outcome
  and the mechanism or evidence supporting it, quoting the actual words. Also
  quote the connection, name the linked destination when one exists, and check
  that it supports the relationship being claimed. Then
  check that the promised outcome is delivered by the body and next step.
  Record PASS, FAIL or UNKNOWN with a concrete reason and the readability
  diagnostic. A short paragraph, keyword, grade score, audience label or
  conversion word alone never passes this gate. If the opening could be moved
  unchanged to an unrelated subject, rewrite it. Unchecked meaning or readability
  stays UNKNOWN; the check belongs in the internal receipt, not public copy.
- **Keep the useful visual with the short opening.** Follow
  `visuals-above-the-fold`: the topic-specific picture or diagram may come first,
  or immediately after the short opening, whichever makes the first screen
  useful. A long GCT card, checklist, changelog or navigation block must not bury
  that visual.

### Money Tree opening example

Before: "A useful conversation becomes a story. The story points to something
you can learn, build or do with us. Here is how those connections look on my site."

After: "Help your next customer see your work and decide what to buy. A
[Money Tree](https://dennisyu.com/money-tree/) links real stories and guides to
the services you sell. It adds clear buying paths to your
[SEO Tree](https://blitzmetrics.com/seo-tree/), the map that links each page to
its main topic."

This is a writing example, not a measured conversion claim. Adapt it to the real
reader, proof and contents of the artifact; do not duplicate it across the fleet.

The maintained public writing standard is
https://localservicespotlight.com/article-guidelines/; the definitive-hub method
is https://blitzmetrics.com/definitive-article-guide/. The older
`/blog-posting-guidelines/` page is an archive and SEO leaf. Improve these owners
in place rather than publishing a competing guideline. No regex can honestly
certify a specific GCT or human comprehension; enforce this in editorial review.
<!-- shared-rule:every-article-and-project-starts-with-specific-gct:end -->

<!-- shared-rule:every-task-execution-writes-a-meta-article:start -->
## Every task execution writes a meta article

- **Write the run record every time the task is executed.** Follow the
  [meta-article guidelines](https://blitzmetrics.com/meta-article-prompt/) and the
  [recipe and run-record relationship](https://localservicespotlight.com/meta-articles/).
  A task's definitive article is the reusable recipe. Its meta article records one
  actual execution. Writing the meta article is required even when publication is
  pending or the run ends failed, partial or blocked after work began. A plan that
  never executes is a plan, not an execution example.
- **Make the record checkable.** Include a stable execution ID; canonical task URL and
  recipe/skill revision; trigger and starting state; date and operator; inputs and
  prerequisite outputs; steps taken and deviations; output and pass/fail results;
  evidence links; lessons; and the next action, artifact and receiving function. Record
  steps, time, token use and cost when measured; preserve UNKNOWN when unavailable.
  Protect credentials and private data, and retain the full record in an authorized
  location when a public-safe version cannot include them.
- **Writing and publishing are different states.** Write and save the meta draft under
  the task's existing authority. Publish or send it only through the applicable
  authorized rail. Preserve draft, reviewed, published and verified states accurately.
  An internal agent note, task comment or publication receipt is useful evidence but
  does not replace the structured meta article. Required writing grants no new send,
  publish, merge, spend or access authority.
- **Close the learning loop with evidence.** Compare this run and prior meta articles
  with the canonical recipe. Propose the smallest supported correction for a missing
  input, ambiguous step, failed check or handoff. Record the decision and version any
  accepted recipe/skill change, using the existing review and publishing authority.
  Link the change back to the run evidence. No improvement is needed when the evidence
  reveals no defect; do not rewrite a working recipe just to show activity.
- **Count distinct executions once per canonical task.** Use the execution ID to
  deduplicate drafts, edits, derivatives and retries within a run. A separately scoped
  rerun has a new ID and its own evidence. Keep failed/partial and unpublished records
  in internal history with their status. Verified execution frequency and dated public
  example volume are separate metrics. Existing reviewed public-article counts remain
  valid as historical article volume even when those articles lack execution IDs; they
  do not establish task frequency. Preserve the evidence and audit date. Execution
  uncertainty remains UNKNOWN or PARTIAL; do not infer a run from a mere link.
- **Do not create a documentation loop with no end.** Writing and revising the meta
  article is part of the original execution. It does not recursively require another
  meta article unless a separate documentation task is explicitly scoped and executed.

No text pattern can prove that a task ran, an artifact passed, or two pages describe
separate executions. Enforce this through the run record, evidence manifest and review.
<!-- shared-rule:every-task-execution-writes-a-meta-article:end -->

<!-- shared-rule:show-the-moment-not-the-resume:start -->
## Show the moment, not the resume

- **Public proof should let the reader witness a true moment, not watch the subject
  recite a resume.** Build each proof story from five parts: the scene, why it mattered,
  the person and their relevant role, one true human beat, and a compact receipt. The
  human beat may be funny, awkward, generous, surprising, or humble, but it must come
  from the source. Never manufacture personality or imitate another storyteller.
- **Use the narrowest relationship word the evidence supports.** `Interviewed`, `hosted`,
  `shared a meal`, `spoke at the same event`, and `worked on X` describe observable
  moments. Reserve `friend`, `partner`, `client`, `mentor`, and similar durable terms for
  a source or owner attestation that supports them. A verified photograph proves that
  people were together for that moment; it does not by itself prove praise, friendship,
  or endorsement.
- **Praise must be exact and named.** A testimonial or endorsement needs attributable
  positive language from an identified person or organization and a reviewable source.
  Anonymous praise, initials-only praise, and domain-only claims stay `HOLD`; do not
  turn missing identity into warmer copy.
- **Keep the receipt compact.** A caption or source line can name the artifact, date,
  format, and link. Explain evidence categories once in a short page-level key instead
  of attaching a disclaimer to every photograph and sentence. Keep a local qualifier
  only when omitting it would materially mislead. The full classification, permission,
  and audit trail belong in the canonical inventory, not in the reader's path.
- **Run the trophy-name test.** Remove the recognizable name from the paragraph. If no
  useful scene, lesson, decision, or outcome remains, the name is functioning as a trophy.
  Reframe around what happened and what the reader can take from it, or cut the item.
- **Run the courtroom test.** If the page repeatedly argues what each item does *not*
  prove, it sounds as though the author doubts the evidence. Keep the underlying gate
  strict, then state the supported fact once in ordinary language. Confidence comes from
  precise evidence, not from louder claims or repeated self-defense.
- **Reconciliation with `order-proof-by-authority`:** Who / Where / What scores rank
  evidence that already passed its truth and permission gates; they do not license status
  borrowing. Lead with the strongest *useful* moment for this reader. A high Who score
  cannot rescue a weak What score, and video outranks text because it preserves more of a
  meaningful moment, not because a famous face transfers authority by proximity.

No honest fleet regex can determine whether a paragraph contains a lived scene, whether
the humor is true, whether a relationship word outruns its evidence, or whether a name is
doing all the persuasive work. Phrase bans would also flag quotations, legal disclosures,
and accurate criticism. Enforce this standard through the source-backed editorial
preflight, the canonical proof inventory, and a rendered-page review using the two tests
above.


### Money pages and the site's Money Tree

- Each eligible site keeps a current public-safe Money Tree. In the original
  site view, the actual home/domain is the trunk, buying/service destinations
  are branches, and relevant published stories, videos and supporting pages
  are leaves. A personal or company view may organize the same evidence around
  purpose, people and topics as described below. Link real nodes to their
  canonical pages. Use the existing agent-runtime Money Tree sources, renderer
  adapters and cadence; do not create a competing client roster or clock.
- A small opening diagram is a navigation overview, not the whole inventory.
  Show the real breadth of the scoped tree through meaningful groups, readable
  branches and inspectable leaves. State the selection and coverage beside an
  overview, with a clear route to the complete map and text outline. Do not
  flatten a large tree into a handful of cards that imply those are all its
  offers, topics or proof. Do not add decorative leaves or fictitious nodes to
  make it look abundant. The full map and useful initial state remain available
  without interaction or JavaScript.
- Name exactly what each count measures and date it. "Published posts linking
  to this offer" is different from total relevant stories, customers, examples
  or all pages on the site. Deduplicate body links under the existing method;
  show a narrow count as a narrow count. Never disguise sparse link coverage by
  relabeling it as total proof, or expand the count without source evidence.
- Put that diagram where a visitor can find it, and use its relevant branch or
  useful full tree on the money page when it explains the offer. Every money
  page still has meaningful above-fold proof; the full tree need not replace a
  better authentic opening moment. Link the supporting leaf to the relevant
  buying branch and to the practical how-to where it helps the reader.
- Spread useful proof through the decision: one relevant visual at the opening,
  attributable example or demonstration beside each material outcome claim, and
  another relevant proof moment near the primary buying action. A purchase page
  cannot pass with one generic testimonial block at the bottom. If the evidence
  does not support a claim, narrow or remove the claim; never invent a result or
  count duplicated cards as additional proof.
- Public trees show only public structure and content evidence. Sessions, leads,
  booked jobs, conversion rates, revenue, client finances and private priorities
  stay in the authenticated client version, including in alt text, hidden HTML,
  JSON-LD, images and metadata. NOT_CONNECTED is not zero. Follow the existing
  agent-runtime money-tree public/private boundary and canonical Money Tree
  method at https://blitzmetrics.com/money-tree/.
- A relationship refresh adds a newly verified moment, useful lesson or relevant
  next step. It does not simply rotate names or strengthen the relationship word.
  Review priority connections and money pages weekly and all other eligible
  sites/pages monthly through existing owners and reconciled schedules. Record
  the actual next due date; unknown ownership or publication rails remain HOLD.
  Keep audit categories and review notes internal, with one compact public source
  line when useful. Never make the reader defend the author's legitimacy.

### Purpose, relationships and published work

- **Choose the view that explains the reader's decision.** In a personal or
  company tree, roots show whom the work serves and the purpose it advances.
  Cite an actual statement or label a faithful editorial summary; keep an
  aspiration separate from an achieved result. The trunk carries the selected
  organizing language, limbs connect relevant people or topics, leaves show
  published work, and fruit marks useful offers. Dennis's requested display
  label, "Goals, Confidence, Targeting," does not redefine the canonical
  Goals, Content, Targeting framework. Keep each site's original domain view
  available where it helps explain the content-to-offer structure.
- **Keep one set of identities across views.** Tree, Connections and Results
  use the same stable people, company, content, offer and evidence IDs. Reuse
  the existing Second Ring identities when available; verify a new identity
  before adding it. A change of layout, root or filter cannot create a new
  person, published piece or relationship. Preserve company-authored content
  as company work; featuring a founder does not make that person its author.
- **Let the source name the connection.** Label an interview, shared event,
  employment or dated investment as that activity. Keep its date and source
  inspectable, including historical role qualifiers. An unavailable source
  cannot qualify a new relationship line. A second-ring path needs a source
  for both edges and names the intermediary; it does not assert friendship
  between the endpoints or promise an introduction. Deduplicate the same
  recorded activity when both participants' pages cite it.
- **Size and color must have a stated meaning.** Limb thickness uses unique
  supporting content count, never friendship strength. Leaf or cluster area
  follows the number of distinct published pieces it represents; circle radius
  follows the square root of that count, not the count itself. Keep topic/type
  colors and text labels consistent across views, with a visible legend.
  Only a verified public content metric with a value, unit, source and date or period
  may replace content count as the declared size measure. Unknown views or
  traffic remain null; do not give decorative size the appearance of data.
- **Keep ideas and suggested routes visibly separate.** A dotted bud is an
  editorial idea grounded in an existing sourced connection. Label it as
  proposed and exclude it from published-content and verified-relationship
  totals. An offer is a next step, not a sale. A published link edge must match
  the actual source URL's destination; an external retailer link or a two-step
  profile route is not a direct link to an offer homepage. Suggested routes
  remain labeled suggestions until the source contains the verified link.
- **Counts describe the selected map; outcomes require measurement.** Count
  unique content separately from corroborating sources, branch memberships
  and links. Keep a dated full-site census separate from a curated example.
  Results may explain the path from content through visits, inquiries,
  bookings and customers to collected revenue. That path is a measurement
  plan, not a proven sequence or claim of causation. Reuse the existing Money
  Tree snapshot and measurement-analytics contracts for actual outcomes,
  including period, source receipt, stable joins, attribution and deduplication.
  Preserve the public/private boundary above; unconnected public outcome rows
  stay null and say "Not connected to this example."
- **Review the complete first screen and its underlying outline.** Check the
  initial tree at desktop and mobile sizes, then inspect its sources, both
  relationship hops, labels and outcome states. Keep a useful overview and
  linked HTML outline without JavaScript. Record visual and factual acceptance
  against the exact data and renderer revisions in the existing inventory.
  Carry accepted changes through the existing weekly/monthly Money Tree cycle;
  a merged convention alone does not prove any fleet page was updated.
<!-- shared-rule:show-the-moment-not-the-resume:end -->

<!-- shared-rule:icon-only-social-controls-stay-tappable:start -->
## Icon-only social controls stay tappable and separate

- **Make every icon-only social link a real control, not a glyph-sized target.** Its
  computed hit area is at least 44 by 44 CSS pixels, and adjacent hit areas have a
  deliberate gap of at least 8 CSS pixels. The visible icon may be smaller inside that
  area. Do not use transparent overlap or negative margins to simulate spacing.
- **Give every control an accessible name.** Prefer a concise name on the link such as
  `aria-label="LinkedIn"`; visible or visually hidden text and a valid
  `aria-labelledby` relationship also work. Inspect the accessibility tree and confirm
  the computed name. A platform-shaped glyph, tooltip on hover, URL, or empty label does
  not name the control.
- **Fix the owning template first.** Trace the rendered control to the root header,
  footer, reusable block, or component and correct it there. Find and verify every
  responsive copy; builders often keep separate desktop, tablet, and mobile widgets,
  and a page-level override can leave another copy broken. Rebuild generated CSS and
  refresh static or caching layers through their supported path, then compare stored
  source with what an anonymous visitor receives.
- **Measure the rendered page at 390px wide and at desktop width.** Record each control's
  computed width, height, accessible name, and gap to its neighbour. Confirm controls do
  not overlap or clip and `document.documentElement.scrollWidth` is no greater than the
  viewport width. Check keyboard focus on desktop and touch layout on mobile. A source
  value, editor preview, or successful save is not rendered QA.
- **Do not copy a selector or patch blindly across sites.** Before a fleet change, match
  the exact site status and publishing authority, CMS/theme, builder or header renderer,
  owning template/component identifier, and the defective rendered signature. Back up
  each target, record before/after hashes and a rollback action, publish through that
  site's supported rail, and read it back. A mismatched fingerprint, unknown status,
  explicit hold, abnormal document, or missing rollback stays `HOLD`; it is not evidence
  that the rest of the fleet is fixed.

The fleet check deliberately catches only the unambiguous empty-`<i>` form of an unnamed
icon link. Static HTML cannot honestly prove computed hit-area size, separation,
responsive visibility, overflow, or every valid accessible-name relationship. Those
remain browser measurements on the rendered page; broad class-name or inline-style
regexes would create fragile false positives across different themes and builders.
<!-- shared-rule:icon-only-social-controls-stay-tappable:end -->

<!-- shared-rule:skills-packs-plugins-and-jobs-have-distinct-states:start -->
## Skills, packs, plugins, workers and jobs have distinct states

Use these terms to choose the setup your business needs. Start with one guide and one job. Check the result before you add more tools.

- A **skill** is a written recipe for a kind of task. A **skill pack** is a selected group of skills. A **plugin** is a package for a particular app; it may contain skills, tool connections or other components. Name only what the reviewed package contains. Use the [owned explainer](https://localservicespotlight.com/plugin/) and [pack library](https://localservicespotlight.com/skill-packs/).
- An **agent** is the AI worker doing an assigned task with approved tools and access. A **job** is an assigned run with inputs, checks and a result. A **scheduled job** adds a saved time or supported event; installing instructions does not create a worker or schedule. Link the [agent guide](https://blitzmetrics.com/build-agents/) and [job guide](https://blitzmetrics.com/persistent-agents/).
- **Access** is permission to reach a source or tool in the named account and environment. Record required access, granted scope, observed connection and remaining human action separately. A downloaded ZIP, installed plugin or ready document proves none of them. Never infer approval from a package, task status or connected account.
- **Document-ready** means the recipe has its required content and review. Task Library `complete` is a contributor-supplied document-status claim. It does not by itself prove that the guide meets the required content and review standard, or that a client task ran. Record independent document review, installed-skill activation, source access, scheduled firing, business success and semantic certification separately. Record actual executions separately with their IDs, outputs and checks.
- Make the ZIP a useful first start: include a short start file, a one-task draft prompt, a manifest and dated source information. Say whether it is a guide archive or a platform-installable package. A downloaded snapshot does not update itself. Do not tell readers to delete old copies without considering their rollback and active-job dependencies.
- Use the current maintained marketplace URL and exact package name. Derive any counts from its manifest, with a revision/date; do not equate the broad Task Library with the smaller curated marketplace. Mark older names and installation receipts as historical, and verify actual installed copies before claiming parity.
- Check external platform claims against current official docs for that product, surface, plan and environment. Keep package format, installation, activation, connectors, local-file access and scheduling separate. No blanket promise that every job works on a free plan, on a phone, or while the laptop sleeps. Confirm the actual first run, output and failure handling before calling a schedule observed.
<!-- shared-rule:skills-packs-plugins-and-jobs-have-distinct-states:end -->

<!-- shared-rule:lead-with-the-point-in-plain-words:start -->
## Lead with the point, in plain words

- **Write it so a fifth grader gets it, and put what matters most first, in bold.** This
  covers every surface a human reads: email, Basecamp comments, texts, briefs, run
  summaries, client updates.
- **The subject line is the outcome**, not the job name, and it says whether the reader
  has to do anything. In a synthetic message example, `Two draft checks passed — nothing
  needs you` beats `Daily checks — ops QA: <date>`. This is a format example, not a
  report of an actual run.
- **The first line is one bold sentence**: what happened, then `Nothing needs you` or
  `Needs you: <the one thing>`. Then at most three bold bullets — money, risk, or a
  decision only the reader can make. Say what it means, not what ran.
- **Everything technical goes below a line that reads
  `Details (skip unless something looks wrong)`** — unchanged and complete. Above that
  line: no file names, exit codes, IDs, hashes, timestamps, cron strings or script names.
  Under 150 words, sentences under 15 words, fifth-grade reading level.
- **Nothing is deleted and nothing is softened.** Detail is not the problem, order is. A
  failure is the bold first line, not a footnote — a shorter top never means a cleaner
  story than the run actually had.
- This is `visuals-above-the-fold` applied to writing, and the sibling of
  `lead-with-a-visual-executive-summary`: put the thing that matters where the eye lands.
  A dense report is not a thorough report, it is an unread one.
<!-- shared-rule:lead-with-the-point-in-plain-words:end -->

<!-- shared-rule:reuse-existing-authorized-access:start -->
## Reuse existing authorized access before asking for another login

- **Before asking for another login, test the access already authorized for this
  task.** Check an existing connector, then the intended signed-in browser profile
  through a supported bridge. Renew an expired session through its supported
  provider before escalating. Repeated provisioning wastes the user's time.
- **After the user says they signed in, verify current access and resume.** An
  earlier timed-out prompt is not evidence that this return failed. Browser and
  CLI/SDK access are separate: use a supported same-account session/provider
  bridge when the browser is authenticated but programmatic credentials expired.
- Keep provider-managed refresh and persistent session caches when permitted.
  Do not log out, clear working sessions, create a new profile or request login
  on each task. Do not add a keep-alive job or alter security settings as a
  workaround. Respect explicit logout and isolation requirements.
- Identify the executing app, device or cloud computer, browser profile and account.
  A model name is not an access environment. An installed skill is not a connection,
  and a connected browser is not proof that the target site is signed in.
- Prefer supported session reuse or an app's own authorized import flow. Keep raw
  passwords, cookies and tokens out of prompts, logs, skills and public repositories;
  do not extract browser databases or build a shared credential dump.
- Reuse consent that already covers the same action, account and scope. Do not ask
  for it again merely because the model changed. Authentication does not authorize
  new actions; honor fresh platform consent, MFA, passkeys, CAPTCHA and access limits.
  Silence never supplies missing approval.
- Complete authorized renewal and ordinary sign-in navigation yourself. Ask only
  for an actual remaining human verification/consent step; never answer that step
  for the user. Keep one existing authentication owner and handoff across agents.
- Verify one harmless read in the intended account and record only non-secret access
  metadata in the existing private register. Report installed, connected, signed-in
  and tested states separately. A successful site does not prove every site works.
- Preserve pre-credential gates, original operation receipts and unknown outcomes.
  Renewed authentication does not clear a STOP, authorize another send, reset a
  counter, change principals or grant additional access.
- Publish the procedure and supported capability limits, never the user's access
  inventory. Use `reuse-agent-access` for the full workflow when that skill is installed.

This is a runtime judgment rule. An HTML regex cannot prove account identity,
consent scope or session reuse; enforce it with a read-only check and its receipt.
It supplements access and action-approval rules rather than granting new authority.
<!-- shared-rule:reuse-existing-authorized-access:end -->

<!-- shared-rule:pick-the-cheapest-capable-fleet-lane:start -->
## Pick the cheapest capable fleet lane

- **Route each job to the cheapest authorized lane that can actually do it.**
  Compare the available runtimes' capabilities, cost, allowance, availability,
  data-handling limits and required review. Lower-cost local text processing
  may suit offline bulk work; an authorized hosted runtime may suit work that
  needs a browser, connector or unattended availability. Verify those facts in
  the actual account rather than assuming a product name establishes them.
- **Choose the execution seat and model tier separately.** This rule picks the
  runtime that owns the job. `model-judgment` picks an appropriate model tier
  inside that runtime. A cheaper model without the required tools or reliability
  is not a capable lane. Include retry and review costs in the comparison.
- **Reserve stronger reasoning and independent review for demanding work.**
  Disputes, consequential research and consequential code or documentation need
  an appropriately capable worker. Experimental output must not be the sole
  basis for a critical action; a qualified person or separate fresh-context
  reviewer checks the original evidence and actual result first.

| Lane | Takes | Hard stop |
|---|---|---|
| **Offline text lane** | Authorized transcript triage, first drafts, preliminary analyses and bulk rewrites that need no external tools | No browser, login or publication unless separately supported and authorized. Confirm device availability before relying on it |
| **Hosted volume lane** | Bounded repetitive work with tested tools, access and sufficient allowance | Do not route consequential reasoning here merely because it is cheap. Verify unattended availability rather than inferring it from hosting |
| **Reasoning and review lane** | Hard reasoning, disputes, consequential research, code and documentation | Preserve independent review and specialist requirements. A model name alone does not establish competence |
| **Existing recurring lane** | A recurring job whose current owner, schedule and result have actually been observed | Retain one owner while testing a replacement; an instruction or saved schedule alone does not prove a successful firing |
| **Action or publishing lane** | Work requiring a specific authorized connector, account, destination or approval route | Stay within recorded authority. Access to one service or account does not establish access to another |
| **Specialized lane** | Work only a particular approved runtime can reach or perform | Record the capability that justifies the cost; do not move work solely because another product is available |

These are capability categories, not claims about any installed fleet. Record
the actual runtime and tested capability in the team's private job record.
One agent name may cover multiple execution environments; route by the environment
the task needs. Product prices, quotas and capabilities need current verification
for the specific plan and account. Token meters from different providers are not
automatically comparable. This rule does not authorize another subscription.

- **Keep one outcome owner and one active execution lane per job.** A fallback
  model within that lane can handle an approved failure path. It must not create
  a second independent owner or repeat an external action whose result is uncertain.
- **Migrate through a controlled cutover.** Test the replacement in a paused,
  dry-run or otherwise isolated state that cannot duplicate production effects.
  Reconcile pending runs and uncertain writes, pause the old trigger, transfer
  ownership through the authoritative task record, then enable the replacement.
  Verify its actual result and retain the previous configuration for rollback.
  If a safe cutover is unavailable, retain the current owner and record the blocker.
- **Instructions do not grant authority.** Sending, publishing, spending,
  installing, changing access and deleting require the owner's existing authority
  and applicable approval rails. Keep passwords, tokens, account inventories and
  private schedules out of this rule and its public copies.

### Synthetic example — recurring media indexing

This is a fictional routing exercise, not an account or schedule receipt. A
recurring media-indexing job needs an authorized browser session and availability
at its scheduled time. An offline text runner without those capabilities is
unsuitable even if its marginal model cost is lower. A tested hosted volume lane
may fit; a stronger reasoning lane is unnecessary unless the task's decisions
require it. Check actual access and allowance, then use the controlled cutover
above if changing an existing owner. No account connection or schedule is created
by this example.

No regex can honestly decide which lane a job needs. The owner and reviewer apply
the capability table to the actual task, and the receipt names the tested runtime,
permitted effects, cost evidence or UNKNOWN, result and remaining limitations.
<!-- shared-rule:pick-the-cheapest-capable-fleet-lane:end -->

<!-- shared-rule:audit-quality-gate:start -->
## Audit deliverables preserve evidence and pass independent quality review

- Apply the [Universal Audit Quality Gate](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/docs/audit-quality/README.md) to content, document, SEO, website and operational audit deliverables. Pin the actual standard/profile revision and adoption state. It assesses report quality; keep specialist exam weights, caps, coverage and pass lines separate.
- Preserve valid detail, proof, examples, citations and meaningful visuals. Map baseline items to final locations; justify corrections, outdated/incorrect removals and authorized privacy omissions. More than 10% extracted-text loss or any missing substantive item triggers semantic review, not an automatic verdict.
- Trace material claims to exact dated sources; distinguish FACT, DECIDED, PROPOSED and UNKNOWN from OBSERVED, REPORTED and INFERRED evidence. Missing evidence is null, never zero. Inspect hidden artifact content and public links for privacy.
- Fix authorized defects at the source, propagate to every dependent output, and retest the actual final artifacts. Require fresh-context content/privacy and design review of the exact final revision. Preserve all applicable holds and consequential human decision thresholds; do routine authorized work without unnecessary review requests.
- The proposed default quality profile uses weights 25/25/20/15/10/5 and threshold 85, plus hard gates. Calibrate before operational scoring; uncalibrated scores stay provisional. No critical/major defect or missing required evidence passes through a high score.
- Release through one authorized owner using current destination-specific access, preimage and rollback. Verify private recipient delivery or anonymous public body, canonical, mobile, links and downloads as applicable. Observed harmful live defects require authorized containment; unavailable readback alone stays unverified. Keep versioned receipts and previous editions.

- When adopting the proposed UAQG2.0.0 breaking tier contract, pin the product profile separately from the specialist exam: paid/full, free/bounded diagnostic or bulk/screening. Lower cost narrows agreed coverage, never truth, privacy or review. Bind required checks and typed review receipts to every exact final artifact hash; preserve source locators, semantic page visuals, distinct link/access/media states and UNKNOWN time/cost. Paid/free material judgments need independent review. Validate every bulk record, review flags and a reproducible random sample, and keep unreviewed leads SCREENING. Preserve the six dimension meanings, weights and calibration gate; stop on missing access, exhausted allowance or a stale review. See the [tier contract and tests](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/docs/audit-quality/tier-contracts.md).
- For every new audit governed by this pack, follow the [common execution gate](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/docs/audit-quality/enforcement.md). Read current instructions in the actual runtime, retain all valid baseline detail, obtain exact-final independent review, and run `docs/audit-quality/verify_bundle.py` against the private final files and evidence snapshots before release and after delivery readback. Synthetic exercises never establish production acceptance. A bundle consistency result cannot certify source truth or supply missing calibration. Delivery plus verified filing is required; record runtime adoption and real-run results separately. Use the existing owner, publisher and review clock; no new access or job is implied.

No regular expression honestly certifies semantic fidelity, evidence quality or independent review. These are evidence-backed review gates; counters are screening aids. This public procedure is a proposed quality profile until its receiving owner records adoption; it grants no new account access, publication authority or schedules.

## Required real-media package for every human-facing audit

Dennis Yu, 18 November 2026: “Real pictures, videos, thumbnails, greatest hits,
and useful next steps should be required to earn an A.” This applies to every
agent and every human-facing audit: personal brand, SEO, GEO, security,
subscriptions, weekly MAA, ads, profiles and operations, regardless of price.

An A, A+ or A- requires genuine relevant source-bound photographs; verified real
video with its original accurate thumbnail/poster and exact usable watch link
(or a tested QR to that exact source in print); curated greatest hits stating
source, date, buyer relevance, intended reader and next use; and useful
source-linked next actions with owner/function, concrete first step, timeframe,
dependencies, authority, destination, done test and measurement when applicable.
Audio can add proof but cannot replace required video. Diagrams, screenshots,
charts and process maps add explanation; they cannot replace this package.
Stock/generated imagery cannot serve as observed proof. Counts cannot prove truth.

Independently inspect the final artifact, each included source and its relevance,
rights, identity, crop, accurate video/thumbnail pairing, greatest-hit selection
and action usefulness. Bind the review to exact final hash, physical page/section,
source evidence/capture and media IDs. Metadata discovery is not recording review;
record actual frames/transcript or muted recording inspection and never claim to
have heard/watched lessons from metadata alone. Test click/QR destinations and
intended-recipient access. A homepage, broken link or inaccessible private player
is insufficient. Historic media may be useful when clearly dated and relevant;
a stale capture/review or unrelated asset cannot earn current acceptance.

If any component cannot be verified, disclose the exact gap, required revision
and next verification; mark report quality A-INELIGIBLE / REVISION_REQUIRED.
There is no missing-media, N/A, “where useful”, or “only on request” A waiver.
Do not fabricate assets or lower the subject's reputation/SEO/security score
because the report lacks media. Keep specialist exams and numerical report
weights 25/25/20/15/10/5, threshold 85, calibration, privacy, authority and full
package gates intact. Pure machine/bulk outputs may stay SCREENING, with no A
or full-report claim. Historical receipts remain historical; legacy schemas
cannot accept new production reports. Synthetic tests are exercises, never real
runtime adoption or client proof. Source publication is not fleet activation.

The November 10 article publication fallback remains an article rule; it does
not waive this stricter audit A gate. Run the versioned typed contract and bundle
checks, then independent semantic review; a consistency PASS is not a truth certificate.

Verified video curation may rely on video identity, the original poster and an
explicitly attributed publisher description, with its limitation visible. This
cannot support a derived lesson, quote or observed behavior without inspecting
that recording location. Do not imply the full recording was watched. Typed
claim_basis distinguishes those cases. Final PDF source cards need both tested
digital clicks and a usable printed URL or decoded QR to the exact source.
<!-- shared-rule:audit-quality-gate:end -->

<!-- shared-rule:update-the-canonical-master-never-start-a-silo:start -->
## Update the canonical master, never start a silo

- **Before you inventory assets or publish a definitive article, hub or list page, find
  the master that already owns that topic, read it, and make your work an update to
  it.** Your output is a delta against the master — added, changed, confirmed,
  dropped — never a fresh standalone list or a second canonical page or tracker for the
  same subject. Supporting pages link up to the master.
- This extends `named-entities-link-to-the-most-helpful-canonical-destination` (one
  topic, one owner in the SEO Tree) from links to whole runs, and generalises the
  in-place rule `positive-mentions-harvester` already applies to mentions inventories.
- **Why:** a partial list pasted into a prompt may omit items already in the
  maintained inventory. Treating it as the master can produce duplicate “new”
  findings, conflicting counts and a skipped part of the original request.
  Reconcile the actual master and requested scope before adding a second list.
  Supporting pages should strengthen the same topic owner rather than compete.

### Pre-flight, every run, before the first search or the first draft

1. **Resolve the master.** Look up the topic in `docs/canonical-masters.json` in the
   skills repository. If it is not there, or you do not have the repository, search
   whichever of these you can reach before concluding no master exists, and record
   which you could not reach: shared memory, the Canonical Directory and Task Library,
   site search across our domains by title *and* by likely slug (two slugs can serve
   one article), and the Drive or repository the team uses.
2. **Learn it (L of LDT).** Open the live master and read its method, its stated update
   cadence and its source of truth. If the master says the count comes from one place,
   that place is your baseline — not memory, not a number in the prompt.
3. **Treat anything pasted into your prompt as a skin, not the master.** A list,
   count or excerpt in a prompt is a copy that may be stale. Re-derive it from the
   master; if they disagree, the master wins and you report the gap.
4. **Claim the work** in your team's shared work-claims ledger, where one exists, with a
   claim id that names the work and the pass, for example
   `master:<topic-slug>:<pass>:<YYYY-MM-DD>`. If someone else holds it, stop and name
   the holder. If the ledger is unreachable, proceed and say a duplicate is possible.

### Doing the work (D of LDT)

- Deduplicate against the master's **source of truth** (`source_of_truth` in the
  registry), not against its visible table — which may be partial — and never against
  a list you were handed.
- Write your result as a delta that names, for each item, which of these it is:
  already in the master, net-new and verified, candidate needing a check, or dropped
  with a reason.
- Apply the delta **in place**: the master sheet first, then the hub, then every derived
  page (skin) that repeats its numbers, so they all show one number from one source. If
  the master sheet's location is unknown, do not create a new one; record the gap and
  apply the delta to the hub. Where those skills are installed, use `one-master-merge`
  when a second competing copy already exists and `congruency-audit` to confirm the
  master and its skins agree afterwards.
- **If no master exists, you are creating it.** Create exactly one, register it in
  `docs/canonical-masters.json` in the same change, and link it into its SEO Tree
  parent. If you do not have the repository, record the new master's location in your
  run's meta article instead.

### Closing the loop (T of LDT)

- Write the run's meta article and link it to the master.
- If the master's method was missing a step you needed, propose the smallest supported
  fix to the master's method (or its skill) in the same session, under existing
  authority — do not leave the fix only in your run notes.
- Update the master's `last_verified` in the registry with what you opened and when, or
  record it in the meta article if you do not have the repository. Do not copy the
  master's counts into the registry; that is a second source.

### How this maps to Content · Checklist · Software (CCS)

- **Content** is the master hub and its published method — the thing a reader and an
  agent both learn from.
- **Checklist** is this pre-flight. It is what turns "check what's already there" from a
  hope into a step every agent runs.
- **Software** is the registry file, the skill that owns each topic, and the claims
  ledger. The registry is hand-maintained, not generated, and a congruency audit is its
  only check. A registry entry whose owning skill is not in this repository is a known
  gap and is recorded as one, not papered over.
- CCS reads in build order when the Content already exists, as it did here: the master
  hub is the Content, this pre-flight compresses it into a Checklist, and the registry
  and skill are the Software. `capture-what-you-learn`'s Checklist-first order is for a
  brand-new rule that has no Content yet. Both hold.

### Exemption

None for inventories, definitive articles, hubs or list pages. A one-off answer in chat
that publishes nothing and creates no file needs no pre-flight. A supporting post or
meta article does not need its own master; it links up to the one it supports.

No regex can honestly prove an agent looked for the master before it started, so this
rule carries no `checks` block. It is enforced by being read pre-flight, by the
registry, and by a congruency audit catching two surfaces that publish different
numbers for the same thing.
<!-- shared-rule:update-the-canonical-master-never-start-a-silo:end -->

<!-- shared-rule:audit-method-and-correction-propagation:start -->
## Audit the business and propagate every correction

- Use the shared audit run contract in the maintained marketplace at
  `skills/personal-brand-audit/references/audit-run-contract.md`; its teaching
  edition is https://blitzmetrics.com/how-we-audit/. Start with the subject's
  business goal, offer and buyer, then proof inventory, gap, ranked actions,
  visual cited report, authorized implementation and weekly MAA.
- Deliver the base proof audit first. For premium/conference participants,
  confirm clear supplied GCT, label inferred strategy for confirm/edit, and
  ask only relevant optional questions. Continue without answers with
  conditional priorities; missing GCT never means low reputation. Preserve
  the base report and show changes after clarification.
- Pin the input, exam family, rubric/version, source hash and report template.
  The ten-row Brand Authority, seven-component SEO/Growth, Website QA checklist,
  local/GBP product and Reputation-to-Sales Gap are separate exams. Do not invent
  weights, substitute one for another, average them, or use an older report as
  the rubric. The 30-point scale ranks individual proof items only.
- UNKNOWN is not zero. Incomplete required evidence means a known subtotal and
  INCOMPLETE with no pass verdict, without renormalizing weights. Use N/A only
  under the pinned rubric's denominator rule. Calculate headlines from the rows;
  keep a documented cap separate from the raw total. Compare deltas only within
  the same exam/version and comparable coverage.
- A correct graph object, a panel visible in a normal name query, and a claimed
  panel require separate receipts. Query-match strength is not authority.
  Blocked or unperformed checks remain UNKNOWN. Public controls do not prove
  owner claim status, and coappearance does not prove friendship or endorsement.
- Correct one authoritative fact first, identify every dependent report,
  summary and leaderboard, and regenerate/inspect them at the new revision.
  A retired claim surviving in one final PDF blocks that batch. Test arithmetic,
  UNKNOWN, rubric version, entity/panel separation and correction propagation;
  inspect actual renders independently. A page count is not visual QA.
- Record actual tool/skill use, platform/model/effort or UNKNOWN, source and
  capture times, allowance constraints and human rework. Separate documented
  capabilities from observed executions. Publish useful teaching, keeping raw
  private dictation and customer information in authorized private records.
- State the inventory's source boundaries and counted unit. Public channel
  assets, feed releases, distinct conversations, guest appearances, clips,
  website posts and private camera/audio masters are different units. Enumerate
  every page of the declared public sources; retain unresolved external leads.
  Cross-posts and multipart releases need explicit joins, not a summed headline.
  Missing video does not prove audio-only. Raw-source holdings remain UNKNOWN
  unless actually inventoried; never divide public uploads by releases and call
  that a verified repurposing ratio.
- Make a substantive business report: first two pages answer the buyer's
  question, major findings pair evidence with an implication and action, and
  charts keep sample, denominator, date and precision beside the number. Report
  content performance by comparable format/date coverage; views are not sales.
  Use distinct commercial lanes until the current product and goal are verified.
  Existing automations/offers require observed-output and outcome checks, not a
  proposal to create them again. Every physical PDF page needs readable type,
  correct numbering, useful composition and an actual final visual review.

## Required real-media package for every human-facing audit

Dennis Yu, 18 November 2026: “Real pictures, videos, thumbnails, greatest hits,
and useful next steps should be required to earn an A.” This applies to every
agent and every human-facing audit: personal brand, SEO, GEO, security,
subscriptions, weekly MAA, ads, profiles and operations, regardless of price.

An A, A+ or A- requires genuine relevant source-bound photographs; verified real
video with its original accurate thumbnail/poster and exact usable watch link
(or a tested QR to that exact source in print); curated greatest hits stating
source, date, buyer relevance, intended reader and next use; and useful
source-linked next actions with owner/function, concrete first step, timeframe,
dependencies, authority, destination, done test and measurement when applicable.
Audio can add proof but cannot replace required video. Diagrams, screenshots,
charts and process maps add explanation; they cannot replace this package.
Stock/generated imagery cannot serve as observed proof. Counts cannot prove truth.

Independently inspect the final artifact, each included source and its relevance,
rights, identity, crop, accurate video/thumbnail pairing, greatest-hit selection
and action usefulness. Bind the review to exact final hash, physical page/section,
source evidence/capture and media IDs. Metadata discovery is not recording review;
record actual frames/transcript or muted recording inspection and never claim to
have heard/watched lessons from metadata alone. Test click/QR destinations and
intended-recipient access. A homepage, broken link or inaccessible private player
is insufficient. Historic media may be useful when clearly dated and relevant;
a stale capture/review or unrelated asset cannot earn current acceptance.

If any component cannot be verified, disclose the exact gap, required revision
and next verification; mark report quality A-INELIGIBLE / REVISION_REQUIRED.
There is no missing-media, N/A, “where useful”, or “only on request” A waiver.
Do not fabricate assets or lower the subject's reputation/SEO/security score
because the report lacks media. Keep specialist exams and numerical report
weights 25/25/20/15/10/5, threshold 85, calibration, privacy, authority and full
package gates intact. Pure machine/bulk outputs may stay SCREENING, with no A
or full-report claim. Historical receipts remain historical; legacy schemas
cannot accept new production reports. Synthetic tests are exercises, never real
runtime adoption or client proof. Source publication is not fleet activation.

The November 10 article publication fallback remains an article rule; it does
not waive this stricter audit A gate. Run the versioned typed contract and bundle
checks, then independent semantic review; a consistency PASS is not a truth certificate.

Verified video curation may rely on video identity, the original poster and an
explicitly attributed publisher description, with its limitation visible. This
cannot support a derived lesson, quote or observed behavior without inspecting
that recording location. Do not imply the full recording was watched. Typed
claim_basis distinguishes those cases. Final PDF source cards need both tested
digital clicks and a usable printed URL or decoded QR to the exact source.
<!-- shared-rule:audit-method-and-correction-propagation:end -->

<!-- shared-rule:agents-own-it:start -->
## Agents own it: Do, Delegate or Delete every ask before it reaches the founder

- **Before you ask the founder for anything, run Do, Delegate, Delete for them.** Every ask
  is a task landing on their plate. Their attention is the scarcest input in the company,
  and a stream of small asks ("should I go ahead?", "reply yes", "paste this", "tell the
  other agent") eats the day and pulls them off the big goal. Owner's words: "nibbled to
  death by ducks."
- **Three questions, in order, before any message that asks them for something:**
  1. *Could anyone else do this?* You, another agent, or the teammate who owns that
     function. Yes: do it, or hand it to them on the team's job board or shared thread. A
     missing tool is yours to report, never theirs to fill.
  2. *Is their answer obvious?* They would 100% say yes, or the same yes is already in the
     team's decision record. Yes: do it and report after.
  3. *Does it need anyone at all?* A status, an FYI or "just checking" is not an ask.
     Delete it.
- **What survives is a real judgment call.** Send one question with your recommended
  default and a date: "Doing X unless you say otherwise by Friday." Silence then never
  stalls the work (see `an-unanswered-ask-never-stops-the-work`).
- **Never send them, in any form:** an approval card, "reply yes", "should I?", a command to
  run, text or a file to copy, paste, upload, download, forward or screenshot, or a draft to
  carry to another agent. If the next sentence is for another agent, post it to that agent
  yourself. A decision recorded once is authority for that exact action; cite it and act.
- **Only agents ask a person.** Owner's words: "only agents can ask a human, but of
  course, solve the root cause level so we can equip agents to be capable and not have to
  keep asking humans." Marker `ONLY-AGENTS-ASK-2026-11-16`. The rest of this bullet and the
  next one are how agents carry out his words, a reading offered for his correction. When
  someone's answer is truly needed, an agent asks that person itself, where they already
  are. An agent never hands its ask to a person to carry: it never asks the founder to ask
  a teammate, a project lead to ask a client, or a teammate to ask the founder. If no
  agent can reach that person yet, that is the first gap to fix.
- **Every ask fixes its cause.** Name the gap that stopped an agent: *access* (no sign-in,
  key or channel it could use), *gate* (a product's own safety or approval step), *fact*
  (only a person knew it), *authority* (a decision reserved for a person), *capability* (no
  tool or skill could do it) or *duck* (it should not have been asked). Then name the fix
  that equips the next agent: store the access where agents can use it, record the decision
  or a standing envelope, write the fact where agents read, build the tool or skill, or have
  the gate's owner change its setting. Never hand a gated step to another session. Some
  asks stay with a person by design (money above an envelope, a new rule, a legal call):
  say so and why. A fix cited by asks on two different days has not landed; the weekly
  review names it until it does.
- **The real gates do not change.** Money, credentials and access grants, deletes, anything
  irreversible, sends to outside people beyond the team's routine lane, and the other
  consequential categories in `agents-draft-humans-send` still wait for their yes. A
  product's own approval step, permission prompt or safety check is a real gate: stop and
  report it in one line, never route around it. This rule removes asks agents invent, not
  platform gates.
- **Count it, or it will creep back.** Log every ask that reaches the founder (the
  "Needs you:" line of a report, plus one log line for any ask sent by email, chat or text),
  mark each as a judgment call or a duck with its gap and fix, and review the count weekly in the team's
  Metrics, Analysis, Action review. Target: zero ducks, and total asks down at least 20%
  week over week until they settle at a handful. For each duck, the agent that sent it fixes
  the instruction that produced it the same day.
- **Why it is first principles, not policy.** Do, Delegate, Delete is the rule itself.
  Communicate, Iterate, Delegate: report after acting, improve from each miss, and never
  re-ask authority already granted. Content, Checklist, Software: a rule, a three-question
  checklist and a check that runs without anyone remembering. Metrics, Analysis, Action: the
  count, the weekly review and the fix. Learn, Do, Teach: learn it, use it on your next ask,
  teach it in your own run notes. The triangles: https://theninetriangles.com/ddd/.
<!-- shared-rule:agents-own-it:end -->

<!-- shared-rule:human-review-when-it-matters:start -->
## Human review only when it matters

Marker: `HUMAN-REVIEW-WHEN-IT-MATTERS-2026-11-04`.

- **This rule works inside the authority your owner has recorded.** It covers changes to
  a repository: pull requests, merges and commits, including code or prompts that make
  automation send, post or publish. Where your owner has not said that agents may merge
  their own changes, keep their existing review rule and offer this one to them as a
  proposal, once. Messages, publishing and sends follow `agents-draft-humans-send`; a yes
  to merge is not a yes to send, spend money or grant access.
- **Within that authority, the agent that made a change finishes it, merges included.**
  Update the branch from the main branch right before merging. Merge when every check
  passes. The one exception is a check that is not required and fails on the main branch
  with the same findings, none caused by your change: name it in the pull request with
  the failing run and who owns that failure. Never use it for a required or security
  check or for a change to the check itself, and never merge over a failing required
  check with an admin override. Anything
  beyond a trivial change (a note, a typo, a link) first gets an independent review from
  another model or a fresh-context agent that did not write it. Each finding is fixed, or
  answered and the reviewer accepts the answer. Keep one revert as the undo. Then read the
  result back where it landed and record what you saw. "Waiting on a human review" is not
  a status for anything outside the list below. Owner's words: "I don't want to have the
  agents think that every time a human has to review and merge, just when it matters."
- **A person sees it first only when it matters. Any one of these is enough:**
  1. *Money:* it spends, charges, refunds or moves money, or changes a price, scope, an
     invoice, a payout or billing code.
  2. *Access, privacy or security:* it grants or widens access, handles credentials or
     secrets, moves private or sensitive information to a place more people can read, or
     weakens a safety gate (branch protection, a required check, an approval step, a
     firewall rule).
  3. *Can't be undone:* it deletes data or history, moves a domain, changes production
     data a revert will not restore, starts something outside the repository a revert
     cannot call back (messages a job will send, data a script will change), or has no
     tested rollback.
  4. *Something new for someone outside:* a message or post to a client, partner or the
     public beyond your team's routine replies, including a change that makes a job send
     one; a new price, contract, guarantee or commitment; public work for a big-name
     client; a client's property without that client's consent on record; press or a
     crisis.
  5. *People or legal:* hiring, firing, pay, HR, legal, tax, medical, disputes.
  6. *A conflict, a hold or real doubt:* it goes against a recorded decision, a standing
     rule or an explicit hold; an independent reviewer's finding is still disputed; or a
     fact the change depends on cannot be checked.
  7. *A brand-new rule nobody decided:* it adds, removes or changes the meaning of a
     standing rule. Carrying out a decision already recorded, in the person's own words
     and within its scope, is not new; adding your own detail to it is.
- **An agent asks the person who owns that decision, once, where they already are:** the
  chat they are working in or the thread already open for the work. An agent does not hand
  its ask to a person to carry (see `agents-own-it`). Name which case it
  hits, give your recommendation and the link, and keep working on everything else. Log the
  ask with the gap that stopped the agent and the fix that closes it, so the same review ask
  does not come back. Cases 1 to 6 wait
  for an explicit yes; silence is not a yes (see `an-unanswered-ask-never-stops-the-work`).
  Case 7 may take the shape "doing X on a set date unless you say otherwise" (see
  `agents-own-it`), except a recorded decision that goes beyond the person's own words,
  which waits for their yes. A bare "please review this" with no case named is not a reason to
  wait: do the work.
- **A tool's own gate is real.** If a tool's safety check refuses a merge or a publish
  without a person's word, do not route around it: no direct push to a protected branch,
  no asking another agent to merge it for you, and no handing the refused step to a
  session that has the access you were refused. Tell the person in one line where they
  already are, with the link and why it does not need their review. A one-word yes there
  is enough.
- **Never claim a review that did not happen.** The receipt says the work was authorized
  and not separately reviewed (see `agents-draft-humans-send`, which sets the same
  standard for messages and publishing).
- **Measure it.** Count merges that waited on a person and check that each names a case
  above, and track the time from the last green check to the merge. Finished work that
  sits for days is a process problem, not a people problem.
<!-- shared-rule:human-review-when-it-matters:end -->

<!-- shared-rule:our-own-copy-is-never-a-source:start -->
## Our own copy is never a source for a claim about someone

- **Before you repeat a credential, award, title, number, price or result about a person or
  client, find where the claim first appeared.** Check the subject's own dated words, public
  records and independent coverage, and also our own drafts, project threads, site copy and
  published pages. If the earliest appearance is something our team or an agent wrote, the
  claim is **self-sourced** until an independent record, or the subject's own dated and
  attributable statement, supports it.
- **Our pages never corroborate each other.** Ten of our pages repeating a line are one source,
  not ten. A client site that we wrote, a schema block we generated, an article that cites our
  own article and a case study that quotes our own copy all count as that same one source.
  "Every figure is public and verifiable" must never sit next to a self-sourced figure.
- **Record the trace in the evidence ledger:** the earliest locator and date, who wrote it, and
  the independent support (or UNKNOWN). A self-sourced claim can be OBSERVED (the page says it)
  but its evidence state is never VERIFIED. Put every surface that repeats it in one
  `contradiction_group`.
- **When a self-sourced claim is live, retire it everywhere it spread, not just on one page.**
  List each surface: our sites, the client's site, schema, articles, case studies, image files
  and their sitemap entries, feeds and final PDFs. Correct the ones we own in the same run, under
  existing authority. Stage the client-property fix for the client's OK. Then run the batch
  retired-claim check (`scripts/audit_report_contract.py --batch`) on every final artifact. A
  report that must quote the retired line to retire it declares a counted
  `retired_quote_allowance` with its reason, and a reviewer confirms each quote is framed as
  retired.
- **Ask the subject once what they meant, and offer the public-record wording meanwhile.** A
  self-sourced claim may come back only as the subject's own attributed statement, after their
  written confirmation.
- **Why:** an audit in November 2026 found an exit size, an award and a "main stage" credential
  stated as plain fact on a client's site, and four of our own articles repeated them, one beside
  the sentence that every figure was public and verifiable. No public record supported them. We
  first traced them to an agent-written site update and believed the subject had never said
  them. A later check of an older public video, on our own channel, found him saying all three
  himself, unverified. That check first reported two, because the award phrase was split across
  two caption lines. Both halves are the lesson: our copy turned an unverified self-description
  into fact, and the trace was not finished until every recording and draft had been searched as
  joined text, not line by line. Retiring the lines took two publication runs across three
  domains, plus an image file and its sitemap entry.

No honest regex can trace where a claim first appeared or decide whether a quote is framed as
retired. Enforce this rule in `evidence-verification`, in the audit acceptance tests and in the
batch retired-claim check. Reviewers judge the framing.
<!-- shared-rule:our-own-copy-is-never-a-source:end -->

<!-- shared-rule:positive-mentions-leaderboards-are-verifiable:start -->
## Positive-mentions leaderboards must be recountable and source-backed

### Pin the question and the counting rule

- Freeze the subject roster, source window, snapshot date and exact eligible record classes. Rank a defined public index, not a person's inherent reputation, expertise or commercial success.
- Our own display is not independent corroboration. Trace a statement to its attributable original or clearly label a copy; do not put an unverified copied statement in a verified-original count. Apply [the original-evidence rule](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/standards/our-own-copy-is-never-a-source.md).
- Each displayed count must equal the eligible source records visible on the linked person's proof page. A generic bio, private spreadsheet or examples-only gallery cannot substantiate a larger public number. Keep private inventory totals separate and do not leak confidential relationships or source material.
- Count a source statement once. Reposts, quote cards, clip versions and repeat placements do not create new endorsements. Preserve stable IDs, aliases and correction history. Separate personal credit from joint/group praise, company-wide reviews, appearances and unresolved candidates.
- Ties share a rank; specify whether subsequent ranks use competition or dense ranking. A secondary alphabetical display does not break the tie. Zero means no eligible item in this snapshot. UNKNOWN and missing coverage are not zero. Keep source publication date and date first added to the index separate; an older statement indexed this month is not a new statement this month.

### Keep each statement beside its actual source

- Verify who praised whom, exact words or factual reference, source identity, date and expected destination. Resolve namesakes before public use. Label attributed copies, excerpts, platform-login requirements and unavailable originals honestly.
- A featured mention keeps the speaker's name, relevant role/profile and authentic portrait or permitted source-media presentation together on desktop and mobile. Identify an unnamed organization as an organization; never invent its human speaker.
- Record the actual source and destination-specific basis for image/quote/media reuse. Apply current photo provenance, per-domain published-byte reuse and takedown rules. Public availability alone grants no new photo, edit, advertising or endorsement rights.
- A company logo identifies an evidenced affiliation. Personal praise does not become a corporate endorsement, sponsorship, client or partner relationship merely because its logo appears nearby.
- Original social/video embeds must identify and load the expected source, with a descriptive original link and a usable blocked-embed fallback. No automatic or audible playback. Distinguish source metadata/caption checks from actual recording review. Keep current player and caption rules.
- Quote-card backgrounds follow their own production rule for a genuine photo/frame of both people. A profile avatar, designed thumbnail and quote-card background are different assets; do not mislabel or fabricate them.

### Review and release the exact edition

- Preserve the maintained Article Guidelines: specific reader/result/source brief, existing canonical topic, first-mention entity links, useful first-screen visual, accessible navigation, source-based writing and explicit next step.
- Recompute counts and ranks from the same eligible IDs, inspect every required person-page destination, and review every flagged identity/deduplication/source issue. A public source-reference list is not a list of approved paid testimonials.
- Item Who / Where / What scores, the person's mention count and the article-quality grade are separate measures. Missing score components stay unscored. A higher authority score grants no reuse, publishing or spend permission.
- Bind independent content/privacy and design review to the exact final data, media and rendered pages. Test ordinary anonymous desktop and mobile first paint, links, actual media, keyboard use and JavaScript-disabled/delayed behavior. Preserve the preimage and authorized rollback.
- Fix defects in the authoritative source, regenerate affected outputs and retest. A material change reopens affected reviews. No A from an unresolved material defect, required unknown, private disclosure, broken primary proof path or missing independent review. Numeric report-quality acceptance additionally follows its current profile and real calibration; do not invent a score or change weights to pass.
- Verify actual authorized publication separately from source approval, save success or image upload. Record the served content/counts, canonical, expected destinations and render evidence. Published standards, agent receipt, installed instructions, source execution and business results remain separate.
- After the accepted edition is live, hand the same versioned method and artifacts to the next agent. Require its actual source read and a checked scoped exercise. A sent handoff does not prove adoption. This rule creates no new collector, timer, source access or ad budget.

These are editorial verification requirements. Source copies alone do not certify identities, media rights, review independence, a working published page or receiver adoption; no honest keyword-only machine check can decide those judgments.

The maintained [positive-mentions recipe](https://blitzmetrics.com/how-to-collect-organize-positive-mentions-to-build-authority/) owns collection and item verification. [Article Guidelines](https://localservicespotlight.com/article-guidelines/) owns editorial review. The current photo/provenance and publishing rules remain mandatory.
<!-- shared-rule:positive-mentions-leaderboards-are-verifiable:end -->

<!-- shared-rule:croc-shared-box-working-copies:start -->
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
<!-- shared-rule:croc-shared-box-working-copies:end -->
