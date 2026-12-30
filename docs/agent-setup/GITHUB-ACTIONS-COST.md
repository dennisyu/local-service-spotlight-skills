# How to cut GitHub Actions costs without cutting checks

![Dennis Yu teaching on the Affiliate World Dubai main stage](img/dennis-yu-affiliate-world-dubai.jpg)

If you get a GitHub Actions allowance warning, don't start by buying a bigger plan or turning off tests. Find out which runs you're paying for and which ones give you an answer you still need.

In our audit, we found two sets of successful pull-request checks on the same commit. That's worth investigating, but it doesn't tell us why both sets ran, whether they overlapped, or how much money we can save. The optimization below is a pilot method, not a claim that we have already lowered our bill.

## Learn: Compare the bill with the work

1. Open GitHub's billing usage and filter to **Actions**. Write down the period, repository, runner type, gross usage and actual billed amount. Runner usage and dollars billed are different, especially when a plan includes some minutes.
2. In Actions usage metrics, rank workflows by runner minutes, not run count. For the top two, inspect run IDs, commit SHAs, event types, attempt numbers and durations. Separate PR updates, push checks, schedules, redeployments and intentional reruns. A PR and a post-merge build on related code can both be necessary.
3. For one candidate, record what must stay true: the current commit gets a result, a known bad change still fails, and scheduled or post-merge checks aren't interrupted. Keep permissions, runner platforms and required check names unchanged during this test.

[GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) · [Required checks and skipped workflows](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)

## Do: Make one small, reversible change

Start with a single, read-only PR validation workflow. Test a concurrency group unique to that workflow and PR number. Keep reruns and every other event out of the PR group by assigning them distinct keys. Don't copy this onto deployment, migration, publishing or queue-draining jobs: there may be work those jobs must finish exactly once, even if a later run starts.

GitHub concurrency is not a guarantee of commit ordering. Seeing an older run canceled once does not prove the newest head always wins. In a draft PR or test repository, try successive commits in quick bursts, two separate PRs, a reopen, and a rerun of an older commit while a newer commit is being checked. Read the result attached to the newest head, not the badge on the workflow page. Use a clean fixture and a known-bad fixture. Verify independent scheduled, manual and push paths where the candidate supports them. If the current result is canceled, missing or stale, stop and revert. [GitHub's concurrency documentation](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency)

Do not change path filters just to lower the bill: a skipped workflow can leave a required check pending. Don't replace a full diff or an OS-specific test with a shortcut unless you prove equivalent coverage separately.

## Teach: Show cost, speed and coverage together

Compare like-for-like workloads before and after. Use Actions minutes attributed to PR validation divided by comparable merged PRs, and measure time from the last push to the last required check succeeding. Track median and 95th-percentile time so a faster average doesn't hide slower outliers. Reconcile these with the actual billing export; don't treat a prorated forecast as a credit or a realized saving.

Use this scorecard on a real change:

| Measure | Baseline | Pilot | Decision |
|---|---|---|---|
| Runner minutes per comparable merged PR | Record | Record | Lower |
| Median and 95th-percentile time to green | Record | Record | Neither gets worse; look for improvement |
| Latest head gets required result; bad fixture fails | Verify | Verify | No misses |
| Other PRs, reruns and scheduled/manual/push runs unaffected | Verify | Verify | No interference |
| Billing export | Read billed amount | Reconcile at close | Report realized savings separately |

**For agents:** Return the time windows, exact test revisions, the outcome for each fixture, minutes, and the keep/revert decision. Mark each item observed, estimated or unverified. Keep account exports, secrets and private run links in the authorized workspace. Do not change billing, permissions or required checks to manufacture a saving.

This is [Learn, Do, Teach](LEARN-DO-TEACH.md) and Content → Checklist → Software in practice: explain the tradeoff, give people a checklist they can use, and verify the behavior in a workflow before relying on it.
