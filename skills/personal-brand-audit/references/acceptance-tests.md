# Acceptance tests and receipt

Run these against the final evidence ledger, rendered PDF, action register, and staged
delivery package. A check that was not run is **UNTESTED**, not passed.

## 1. Scope, identity, and evidence

- [ ] The shared [audit run contract](audit-run-contract.md) was pinned. The base
  audit proceeded from existing evidence; relevant GCT clarification is optional.
  Supplied, inferred and UNKNOWN fields are distinct, confirm/edit/continue is
  available, and skipped answers produce conditional priorities without lowering
  reputation or blocking the base audit. Revised findings retain the base revision
  and explain what changed.

- [ ] The subject is qualified by current company/role and at least two independent identity
  attributes; excluded namesakes are listed.
- [ ] Every substantive PDF claim, chart value, score, quote, and relationship edge points to
  an evidence ID.
- [ ] Every evidence ID resolves to an exact URL or authorized private record locator with
  title/publisher, event/publication date when known, capture timestamp, and source class.
- [ ] `OBSERVED`, `INFERRED`, and `UNKNOWN` are used according to the ledger tests. Every
  inference names its supporting IDs.
- [ ] No UNKNOWN is rendered as zero, failure, an empty chart bar, or a definitive absence.
- [ ] Public self-claims are not described as independent verification.
- [ ] Contradictory titles, dates, counts, pricing, roles, or results are grouped and visible;
  unresolved conflicts are not silently normalized.
- [ ] Search coverage lists names, aliases, handles, languages, markets, sources, date window,
  blocks, and timeouts.
- [ ] The canonical [LSS Knowledge Graph
  Explorer](https://localservicespotlight.com/knowledge-graph-explorer/) was queried for the
  resolved subject, relevant company/employer, and every ranked public-association entity used
  in the report; the receipt records exact queries, capture time, candidates, and failures.
- [ ] The ledger records
  `graph_object_status=RESOLVED | AMBIGUOUS | NO_SAFE_OBJECT_RETURNED | UNKNOWN` and a separate
  `kgmid=<identifier> | UNKNOWN`; any resolved KGMID passes the two-independent-attribute
  identity gate. Human-facing display labels map explicitly to those enums, and a no-result is
  not described as proof that no panel exists.
- [ ] A normal Google name/name-plus-role query was checked separately from Explorer and forced
  `?kgmid=` links. Its
  `normal_google_panel_status=VISIBLE | NOT_VISIBLE_IN_THIS_CHECK | UNKNOWN` records query,
  date/timezone, locale/language, approximate location, device/surface, signed-in and
  personalization state, and screenshot/response locator.
- [ ] `owner_claim_status` is `UNKNOWN` unless the authorized owner-side Google claim dashboard,
  a screenshot/export from that dashboard, or a Google claim receipt proves `CLAIMED` or
  `NOT_CLAIMED`; Explorer defaults and public panel controls are not treated as owner-dashboard
  proof.

## 2. Connections, consent, and privacy

- [ ] Every “top connection” has dated public association evidence or direct user-confirmed
  private evidence.
- [ ] Every ranked public-association person or organization uses the same
  `graph_object_status`/`kgmid` enums as the subject, with dated association evidence and
  association-safe wording; the graph result is not presented as friendship, endorsement,
  relationship depth, or permission.
- [ ] Association type and relationship depth are separate; event co-presence, a follow, a
  tag, or a group photo never becomes friendship, endorsement, or warm access.
- [ ] Permission to quote, reuse a photo, name a private client, or contact a person is explicit
  or marked UNKNOWN/consent required.
- [ ] No private phone, email, home address, credential, token, attendee list, or unnecessary
  message text appears in the public artifact.
- [ ] Security-sensitive public exposure is routed privately and not reproduced as brand copy.
- [ ] Every non-public source records data classification, owner, export scope, redaction
  decision, restricted locator, retention/deletion date, and final disposition; restricted or
  security-sensitive fields do not appear in public artifacts.

## 3. Score and analysis integrity

- [ ] The selected exam family, rubric ID/version/hash and coverage are pinned.
  Run `scripts/audit_report_contract.py` against the approved manifest/report.
  Evaluate the pass line before display rounding; never renormalize missing
  required rows. Use no invented Singapore weights or blended scores.
- [ ] Shared corrections name every final dependent artifact. Batch validation
  checks current hashes and fact revisions, rejects retired claims, and binds
  fresh PDF extraction to the exact final PDF. Render/source review is separate.

- [ ] Every retired or self-sourced claim is listed as `retired_text` in the batch
  shared-fact ledger, and `scripts/audit_report_contract.py --batch` passes on the exact final
  files. When the report must quote a retired line in order to retire it, the artifact declares
  a counted `retired_quote_allowance` with a reason, and the reviewer confirms that each quote is
  framed as retired. The batch receipt lists every allowed quote.
- [ ] The receipt names the Brand Authority rubric version, and every numeric row cites both
  its evidence IDs and the exact anchor or documented interpolation that produced the score.
- [ ] All ten Brand Authority rows were checked and the headline equals their arithmetic sum,
  or the result says INCOMPLETE with a known subtotal and no pass verdict.
- [ ] The 80/100 pass line is unchanged.
- [ ] Brand Authority, SEO, Website QA, GEO, reputation, and social metrics remain separate;
  no blended “overall score” was invented.
- [ ] The top proof is sorted by the published 30-point authority dimensions, and any buy-box
  score is visibly provisional when the buy box is UNKNOWN.
- [ ] Page 1 contains four evidence-backed headline facts and stands alone; page 2 contains
  five to eight non-obvious findings that lead to decisions, not generic praise or a biography
  recap.
- [ ] The exact opening is saved with its revision. A reviewer quotes the words establishing
  the reader's situation, reason to care, useful decision/outcome and supporting evidence or
  mechanism. The audit delivers that promise. A short paragraph or readability score alone
  cannot pass meaning; unchecked fields remain UNKNOWN. Later pages lead with their takeaway.
- [ ] Recommendations distinguish a proof gap, a findability gap, a consistency gap, a
  measurement gap, and an access gap.
- [ ] Every live model/search observation records prompt, product/provider, model/version when
  surfaced, query mode, time/timezone, locale/language, account and personalization state,
  response/screenshot locator, citations, and failures or refusals.

## 4. Exact PDF and visual QA

- [ ] The rendered PDF has exactly **20 pages** according to a PDF parser, not a source-file
  page estimate.
- [ ] Pages 1, 2, and 20 satisfy their invariant contracts; a coverage crosswalk maps every
  default page requirement to actual pages 1–20, with no uncovered requirement or padding.
- [ ] All 20 pages were rendered to images and visually inspected at normal desktop/print size;
  record the montage/contact-sheet path and reviewer.
- [ ] Pages 1, 2, 7, the mapped agent-install page, and 20 received full-size spot checks; any defect triggered review of
  all affected pages.
- [ ] Every page contains a meaningful approved real photo, source screenshot, data chart, or
  evidence-backed diagram with caption/evidence IDs.
- [ ] Every embedded screenshot and photo was cropped or redacted of private fields (family
  members, home address, personal contacts, anything on the brief's do-not-print list) before
  use, and was OCR-checked against that list; text checks do not read pixels. A page-1 Google
  panel screenshot leaked private family names this way on 2026-11-11.
- [ ] No clipped text, overflow, accidental blank page, tiny unreadable type, broken glyph,
  low-resolution hero, obscured face, or chart legend mismatch appears.
- [ ] Required fonts are embedded, hyperlinks are present, no page is empty/near-empty, and
  repeated-text or overflow checks identify no accidental duplication.
- [ ] Color contrast, reading order, table headers, link labels, page numbers, and status
  distinctions remain understandable without color alone.
- [ ] No placeholder copy, generic stock proof, invented portrait, invented quote, or fabricated
  chart value appears.
- [ ] Before any image counts as a real photograph of the subject or their work, its embedded
  provenance was read with `scripts/image_provenance.py`. A `GENERATED_LABELLED` result (a C2PA
  generator manifest or an IPTC `trainedAlgorithmicMedia` / `compositeWithTrainedAlgorithmicMedia`
  source type) means the image may appear only as evidence of a problem, never as proof of what a
  person looks like or did. `NO_LABEL_FOUND` is not proof of a real photo; the source record,
  permission and a human look still decide.

- [ ] The file name, title, subject, research cutoff, version, and confidentiality label agree.

## 5. Links, QR, and installability

- [ ] All eight routed skills are present in the named account/runtime at the recorded
  marketplace version. If not, the artifact says PARTIAL, missing lanes are UNKNOWN/HOLD,
  and no complete-audit claim is made. A topical-bundle install alone is not a pass.
- [ ] Every external and `sameAs` link was requested anonymously. Record HTTP status, redirect
  chain, final URL, title/entity match, and check time; authentication-block responses are
  labelled rather than guessed.
- [ ] The QR on the mapped agent-install page decodes from the rendered PDF—not only the source—to exactly
  `https://localservicespotlight.com/install/`.
- [ ] Neither `/skills/`, a legacy ZIP page, nor a model-specific local path is presented as
  the install rail.
- [ ] The full printed HTTPS link appears beside the QR and resolves anonymously to the intended
  installation guide without a 404 or cross-entity mismatch.
- [ ] The anonymous install guide names
  `https://github.com/dennisyu/local-service-spotlight-skills`, the
  `lss-everything` bundle, and the same released version and master-skill count as
  `.claude-plugin/marketplace.json`. A reachable but stale guide fails.
- [ ] `scripts/check_install_guide.py` returns `MATCHES` at delivery time; a `STALE` result is
  recorded in the receipt with the guide's and the manifest's versions.
- [ ] The agent diagram names the eight routed skills exactly and describes input, output,
  human gate, and handoff for each.
- [ ] The receipt says only AVAILABLE, INSTALLED, ENABLED, TESTED, SCHEDULED, or OBSERVED when
  that exact state has evidence for a named account/runtime and version.

## 6. Action plan and business impact

- [ ] Every 7/30/60/90-day item has action ID, evidence IDs, owning function, routed skill,
  dependency, exact destination, due date, human gate, acceptance test, and current state.
- [ ] No action is merely “post more,” “build awareness,” “improve SEO,” or another activity
  without an outcome and observable test.
- [ ] The plan uses real source material through Produce → Process → Post → Promote.
- [ ] Dollar-a-Day items begin with proven organic evidence and are STAGED unless the exact
  account, amount, dates, audience, creative, metric, and human approval are recorded.
- [ ] Company/partner recommendations name mutual customer value, each side’s contribution,
  owner, risk, success metric, and consent boundary.
- [ ] Measurement follows the chain from published asset to qualified visit/lead/call to sale or
  another agreed business outcome; content volume is not the headline result.

## 7. Authority and state closeout

- [ ] Outside-in and credentialed findings are separate, with access scope and capture date.
- [ ] Research/drafting authority was not treated as approval to send, publish, spend, install,
  grant access, edit profiles, or use relationships.
- [ ] The receipt separately records RESEARCHED, DRAFTED, GENERATED, RENDERED, REVIEWED,
  STAGED, APPROVED, SENT/PUBLISHED, DELIVERED, RECEIVED, INSTALLED, ENABLED, TESTED,
  SCHEDULED, and OBSERVED as applicable.
- [ ] A fresh-context reviewer tried to refute identity, strongest claims, arithmetic, top
  connections, QR decoding, and visual integrity. Record the reviewer, time, failures, and
  corrections.
- [ ] The final handoff names remaining UNKNOWNs, who can resolve them, and the exact next
  evidence or decision required.

## Receipt template

```text
Subject:
Audit version / research cutoff:
Evidence ledger path or URL:
Rendered PDF path or URL:
Action register path or URL:
PDF parser / page count:
Rendered-page montage:
QR decoded value:
Install URL anonymous status / final URL / checked at:
Outside-in coverage:
Credentialed coverage:
LSS Knowledge Graph Explorer queries / captured at:
Graph object status (RESOLVED / AMBIGUOUS / NO_SAFE_OBJECT_RETURNED / UNKNOWN) / separate KGMID:
Normal Google panel status / query / date / locale / location / personalization:
Owner claim status / owner-dashboard or Google claim-receipt proof locator / UNKNOWN:
Ranked public-association entity graph outcomes:
Independent reviewer / context / reviewed at:
Tests passed:
Tests failed:
Tests untested and why:
Corrections made after review:
Work-product state:
Delivery/publication state:
Agent lifecycle state and named account/version:
Remaining UNKNOWNs / owner / next evidence:
```

The receipt proves only the states it names. A passing local suite does not prove delivery,
publication, installation, enablement, or a scheduled run.
