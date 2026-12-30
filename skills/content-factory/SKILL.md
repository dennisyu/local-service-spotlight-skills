---
name: content-factory
description: Turn ONE recording into a full library — definitive article, clips, reels, posts, and ad-ready creative — through Produce, Process, Post, Promote, with every asset pointing at one canonical hub. Apply by default to new and backlogged interviews, podcasts and guest recordings, or when designing a content system inside the Social Amplification Engine.
rule-scopes: published-html, design-review
---

# Content Factory

![Dennis Yu teaching on the Affiliate World Dubai main stage](../../docs/agent-setup/img/dennis-yu-affiliate-world-dubai.jpg)

**Use this when** you've captured one thing — a Zoom interview, a 60-second hallway clip, a conference talk — and want a content library that compounds instead of a post that disappears. Step 8 of the Local Service Spotlight method, and the engine the other nine skills feed.

## Every interview starts here

Turn one real answer into a lesson someone can try. Run this on the first handoff and when an older interview comes back into scope. Follow the [Task Library recipe](https://local-service-spotlight.github.io/task-library/?task=repurpose-videos-into-blog-posts-via-content-factory#task-repurpose-videos-into-blog-posts-via-content-factory) and the [Chris Mechanic case study](https://dennisyu.com/how-chris-mechanic-grew-webmechanix/#content-factory-case-study). Respect a narrower assignment, including draft-only and read-only work.

**Find the recording → check existing work → finish the gaps → verify the result.**

1. **Produce.** Start in the existing inventory. Match publisher episode ID or video ID plus guest, company and date. Separate recording and release dates. Resolve mirrors, mentions and same-name guests before assigning one owner. Check rights separately for quoting, copying, editing, posting and contacting people. A guest appearance on another channel can support a link without granting clip rights.
2. **Process.** Name one reader decision. Check the transcript against the source. For each useful answer save the time link, exact in and out points, question, necessary qualification, edited asset and intended article heading. Listen through the end using a permitted review method or use an approved silent analysis. Check names, audio levels, cut boundaries and captions. For Chris, keep “We got lucky” with the sales story. His [30:48 pricing answer](https://www.youtube.com/watch?v=qp4FgybHuBQ&t=1848s) leads to a worked calculation including the founder’s labor.
3. **Post.** Improve the existing canonical page first. Use a real frame, a useful title, chapters and corrected captions. When supported, place a highlight reel near the top, each complete Short by the lesson it teaches, and the full interview with direct links. Include a reader exercise and dated, permitted visuals with alt text. Connect the video descriptions to the article, the reel to the full interview and each Short to its related video. Record omissions with reasons. Three Shorts worked for Chris. No fixed quota.
4. **Check the release.** Preserve originals, revision, rollback steps and capable owner. Have a second reviewer check the exact candidate. Use only the supported publisher and authorized visibility. Reopen the live destinations signed out at 1280 × 800 and 390 × 844. Check first screen, overflow, links, captions, images and each player. Mute and set volume to zero before playback, otherwise use silent evidence and mark playback untested. Check the lesson and direct links without JavaScript. Distinguish a playback start from complete audio review.
5. **Promote.** Search sent items and community posts by guest, company, URL and source ID. Thank contributors for a specific lesson and share a useful exercise only on authorized channels where absent. Read back actual sends and posts. Keep private messages, group details and analytics private. Use the existing 30- and 90-day checks for like-period discovery, viewing and qualified actions. Track results separately from delivery. Missing data stays unknown.

**Repeat safely and share the queue.** Start from the current authorized Master CSV and preserve its owner, source IDs, statuses, holds and history. Reconcile unfinished rows as well as new recordings. Do not create a second inventory. A CSV export with `#`, `Verified URL`, and `article_url` works with the bundled `scripts/interview_gaps.py`; optional columns are `Source ID`, `Release URL`, `Mention Type`, `Status`, `Final Owner`, `Producer Owner`, `Editor Owner`, `Clip Owner`, and `Proof`. Run `python3 scripts/interview_gaps.py < private-export.csv` from this skill directory. Its JSON contains row numbers, aggregate counts, assignment coverage, and duplicate row-number groups; it never prints URLs, IDs, guest names, claims, or proof contents, and never fetches, edits, or publishes. The scoreboard describes only supplied CSV cells: it is not proof of identity, rights, completion, a live destination, audience results, or a verified claim. Missing optional columns and empty cells remain unknown or unassigned, not zero work.

Use the publisher episode/video ID as the stable source key when available. Deduplicate by that ID, normalized source URL, and release URL, then manually resolve conflicts: mirrors can be one episode, one topic page can serve multiple recordings, and a URL change does not make a new source. Label each appearance `primary` only when the source itself carries the interview or substantive statement; use `contextual` for a guest appearance or mention that supports a link without turning it into praise, endorsement, client status, or clip permission. Keep quoting, reuse, editing, posting, and outreach rights as separate checks.

Split production into parallel lanes only after assigning a unique episode/source key and checking the existing owner and lock. The **producer** secures source/transcript and rights evidence; the **editor** verifies claims and prepares the canonical article delta; the **clip editor** selects and packages complete moments. Record each lane owner and handoff proof on the existing task. Assign one **final owner** to reconcile collisions, confirm all required proof, hold/release status, destination and final QA. Parallel lanes do not create parallel publication authority. Keep a per-claim ledger with claim text or a safe hash, source citation/timecode, attribution, qualification, reviewer, result (`supported`, `qualified`, `unverified`, or `removed`), and derivative destinations. A source or transcript reference alone is not a proof verdict.

For a new article or substantial update, use this public tutorial pattern: **reader problem → real interview moment with source link/timecode → verified lesson and limits → steps the reader can try → useful visual/caption and its provenance → related clips and canonical hub → next action**. Adapt it to the reader and actual interview; do not pad a page with a guest biography, invent outcomes, or copy the same article to multiple sites. For existing pages, capture the before/after delta and preserve useful established material. A release scoreboard should link to the existing task and record source key, canonical URL, lane owners, last checked UTC time, status, proof/review links, hold or blocker, next action, and separately observed 30/90-day results. Count only rows in the supplied scope; label missing or stale inputs, and never infer current live status from the sheet. Reopen the exact destination before claiming a page or derivative is live.

When the queue stalls, give feedback to the lane owner with the exact row/source key, missing artifact, expected format, and next action. Common fixes: duplicate IDs/URLs → resolve to one episode record; no article mapping → search the canonical site, source history and pending work before drafting; missing release URL → locate it and verify the destination; no owner/proof → keep held and assign the missing lane on the existing task; rights or identity unclear → preserve the hold and route to the authorized function. Do not nudge twice, reset an existing follow-up clock, or treat a tool-generated count as acceptance.

**Return one record.** For each applicable deliverable use `step | verified URL or artifact | checked date | status | evidence | blocker and owner | next action`. Distinguish unknown, prepared, held, already live, newly verified and inapplicable with reason. Never replay an uncertain send or upload. Finish independent work, retain the exact held candidate, and route only a decision beyond the team's authority to the owner. Keep dated screenshots and recovery references with the existing task. Use the [copyable brief](https://dennisyu.com/how-chris-mechanic-grew-webmechanix/#interview-checklist) on the next recording.

## Inputs
- One real raw recording (video or audio) plus a transcript. A clear phone recording can be sufficient; check intelligibility, rights and source provenance.
- The subject's positioning and proof (from `personal-brand-strategist` and `positive-mentions-harvester`).
- Your proof inventory — verified stories, appearances, praise, and evidence-bounded
  relationship terms. Rank records internally by Who / Where / What; do not use a
  recognizable name as borrowed status.
- Your canonical hub URLs, so nothing you publish competes with them.
- The existing entity/article inventory and its owners and holds. Identify the people, companies, concepts and products supported by the source, their SEO Tree parents, and any relevant current DIY and assistance paths. Reuse the inventory; do not start a second map.

Before processing, open the current [Article Guidelines](https://localservicespotlight.com/article-guidelines/) and the accepted [Nine Triangles reference](../nine-triangles/references/canonical-framework.md). Use Goals, Content, Targeting to choose the work; Learn, Do, Teach to capture the experience; Content, Checklist, Software to make the lesson repeatable; and Metrics, Analysis, Action to improve the next run. Keep the accepted triangle names and four factory stages intact.

## The factory line — Produce, Process, Post, Promote

Run the line in order. Each station feeds the next; skip one and the next breaks.

1. **Produce** — capture real source material: a recording, customer story, job,
   demonstration, review, or interview.
2. **Process** — transcribe, verify, and mine the source for claims, quotes, and complete
   proof moments: scene, meaning, person, true human beat, and compact receipt. Edit and
   atomize without inventing any part of them.
3. **Post** — assemble the one canonical hub and its channel-ready derivatives. Stage by
   default when publishing authority or checks are incomplete, or when a draft was requested.
   Otherwise publish cleared work within current explicit or standing authority.
4. **Promote** — rank proven organic performers and prepare Dollar-a-Day recommendations.
   Live spend, kill, scale, and audience changes require a scoped approval receipt.

This factory sits inside the six-phase Social Amplification Engine. Plumbing comes
before the line; accepted Goals and Targeting aim it; weekly MAA reads performance.
Older material uses Plumbing, Publish, Promote, Perform as a wrapper for that broader
system. It is not a second name for the factory assembly line.

## Where the other skills plug in
- **Plumbing** = `client-access-checklist` plus measurement contracts. Verify the actual publishing route and required measurement controls before release. Preserve analytics on the page. Follow any site-specific release requirements. Unavailable Search Console, GA4 or Tag Manager reports stay unknown. Verify performance tracking before optimizing or amplifying.
- **GCT** = the accepted business brief from `gct-screen`, with targeting last.
- **Factory** = the six per-recording steps below, inside the four factory stages.
- **Promote** = `dollar-a-day-strategist`, recommendations by default.
- **Perform** = the weekly `weekly-brand-maa` read.

## The assembly line — six steps per recording
1. **Capture** — record once. One Zoom interview or one 60-second conference clip is a month of raw material.
2. **Transcribe & mine** — pull the strongest quotes, claims, numbers, and complete
   story moments out of the transcript. Preserve the scene and human beat around a quote;
   a disembodied famous name is not a story.
3. **Canonical article delta** — improve the existing hub through `definitive-article-writer`. Create a new hub only when no owner exists and the source supports a distinct reader need; a new recording alone is not a new topic. Preserve useful prior experience, add verified new evidence, connect parent, siblings and supporting proof, and provide the DIY and current assistance paths where relevant. Its first 2–3 sentences connect a true source moment or finding to the reader's situation, why it matters and the useful action or lesson. Apply the shared specific-GCT opening review to the hub and adapt it to each derivative's actual reader and format.
4. **Atomize** — cut clips, reels/shorts, and social posts from the same recording. Keep complete, useful moments and channel fit. Record actual accepted yield rather than promising a fixed asset count per recording.
5. **Distribute** — prepare channel-specific packages for YouTube/Shorts, LinkedIn,
   Instagram, TikTok, X, Facebook, and email. Publish/send only under exact action
   authority. Each relevant asset links back to its hub through the channel's supported format; never create a competing page. Carry the approved claim, source and useful next step into each package. Verify the native permalink and actual media/text after posting; staging, sending to a publisher and public delivery are separate states.
6. **Boost recommendation** — prepare the $1/day test for proven winners
   (`dollar-a-day-strategist`). Do not spend without the exact approval scope.

## The org chart — worker, manager, architect
- **Worker function** — cuts clips, prepares channel packages, and reports against the checklist.
- **Manager** — runs the workflow, enforces the SOP, reviews QA before anything publishes.
- **Architect** — designs the system: sets the Goals in GCT, picks topics off the topic wheel, approves the definitive article, owns the standards.

If designing a system, write the repeatable instructions. If assigned an interview, own its execution and verification through the qualified functions. Capture and source verification need the subject's real experience; processing and distribution belong to qualified workers with the right inputs and authority. Write the SOP so another worker can repeat and check the result.

## First run — this week
1. Book one 30-minute Zoom where someone interviews YOU about your differentiation from step 1.
2. Run steps 2–5 on it; assign each step to an owner function with a deadline.
3. Stage the two strongest clips for a $1/day test. After a human approves the exact
   account, amount, and dates, read the MAA evidence at day 7. The agent recommends the
   decision; it does not autonomously spend, kill, or scale.

## Output
- One definitive article + a pack of clips, shorts, tweets, and ad-ready creative — all cross-linked to the hub.
- A written SOP per stage, so a worker runs the next recording without you.
- The source-backed delta applied to the existing entity inventory: canonical owner, related entities and proof, parent and useful sibling links, applicable DIY/assistance destinations, actual publication receipts and unresolved gaps. Do not copy private evidence into public articles or social posts.
- Cadence: capture monthly, atomize weekly, stage proven-winner tests, and review MAA
  weekly — adjust the system, not just the posts.

## For DealCon — agency owners & acquirers
**If you run an agency:** a productized content factory — pre-defined offers, the Apple/Tesla factory model — lets you sell a system instead of hours, charge premium for repeatable results, and hand a buyer an agency that runs without you.
**If you buy & sell companies:** install the factory in every acquisition post-close, so marketing stops being the founder's personal hustle and becomes transferable SOPs — that shows up directly in EBITDA and the exit multiple.
**Your edge:** name the one topic only you could talk about for 60 unscripted seconds. That's your first capture — schedule it this week.

## Run in a supported persistent-agent runtime
- **Loop to done:** one recording in, all six steps checked — the run is not done at the
  definitive article; loop until the clips are cut, channel packages are ready, every
  asset points back to the hub, and proven candidates are queued for
  `dollar-a-day-strategist`. External execution remains a separate approved state.
- **Self-verify:** QA each stage against its SOP before the next stage starts — a deviation that ships compounds downstream.
- **Compound through the master:** read the maintained hub URLs, entity inventory and per-stage SOPs at each run. Apply new experience there and propagate affected articles, training and channel assets. An agent's memory is a working cache, not the only source another worker needs.
- **Log and replay the loop:** write the run's meta article with source, recipe revision, execution ID, actual results and the next receiving function. Review supported lessons into the recipe or standard, then retest the affected output. Check that another operator can use the exact revision before claiming adoption. Inspect existing schedules before creating another one; a written cadence or handoff does not prove a recurring run fired.

See `boil-the-ocean.md` for the full operating principles.

## Notes — Dennis's method
- Capture a substantive interview once, produce useful audience-specific derivatives, then consider amplification only after real engagement and exact spending approval.
- Keep the original recording, approved claims, derivative artifacts and observed performance linked. The workflow alone does not establish a customer or revenue result.
- Feature the moment, not the recognizable name. A clip earns attention when it carries a
  useful scene, lesson, or true human beat. A recognizable guest does not transfer
  authority by proximity. Rank eligible proof internally by Who / Where / What, then tell
  it without status signaling.
- Standardize and productize. Custom work doesn't scale and doesn't sell; a factory does. Boil the ocean on the system once, then let workers run it forever.
- The factory is the Publish-and-Promote muscle behind your entity home (step 4) and Knowledge Panel plumbing (step 5) — corroboration at scale.

## Definitive article & pairings
- Reference: https://blitzmetrics.com/content-factory/ · https://dennisyu.com/topic-wheel/
- Pairs with: dollar-a-day-strategist → **content-factory** → definitive-article-writer → recursive-self-improvement-qa

## Operational lessons

These portable lessons describe checks and failure modes, not a report of a
particular account or client. Verify current vendor contracts before use.

- An incremental channel watcher should inventory the authorized upload source on its first run, retain a watermark and process only new items later. Reconcile deletions and failed items instead of assuming an empty feed means no work.

- Triage each recording against the caller's Goals, Content and Targeting before spending effort. Record SKIP, LIGHT, MODERATE or STRONG and the reason; use actual content evidence.

- Search the destination before writing. Enhance an existing canonical article when it owns the subject; do not create a competing page merely because a new recording arrived.

- If one recording legitimately serves a personal site and a company site, use distinct audiences and points of view with useful cross-links. Do not publish the same article twice.

- Run the content through the maintained writer and an independent reviewer, then stage or publish only under the task's exact authority. Account access does not grant publication authority.

Apply the maintained [Learn, Do, Teach method](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/docs/agent-setup/LEARN-DO-TEACH.md)
and [acceptance checks](https://github.com/dennisyu/local-service-spotlight-skills/blob/main/ACCEPTANCE.md).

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
