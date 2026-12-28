---
name: pr-review
description: Review a branch or PR for merge readiness. Use --fix to fix confirmed blockers and rerun checks, --comment to publish a GitHub review, or --approve to approve a ready PR.
---

# PR Review

## Overview

Lead with a verdict for the exact revision reviewed. Distinguish defects in the
change from pending GitHub requirements and gaps in the evidence.

## When to Use

- **“Is this ready to merge?”** Review in chat. Preserve the checkout and index.
- **`--fix` or “Make this mergeable.”** Fix confirmed blockers locally and rerun checks.
- **“Post the review.”** Use the [publishing rules](#6-publish-on-github) for
  explicit requests, `--comment`, or `--approve`.

Committing, pushing, and merging each require separate authorization.

## Process

### 1. Identify the revision

Resolve the target, base, and goal from the request, PR, and repository.
Review the full diff from the merge base against the goal and project
requirements. Keep local edits separate from the PR head.

For logic or behavior changes, use `mattpocock-skills:code-review` for independent,
parallel Standards and Spec reviews. Supply the exact diff, resolved base,
and originating issue or spec. If the spec is missing, check the stated goal
directly and note any gaps. This skill governs scope, questions, and verdict.

### 2. Test the change and check the PR

Run applicable repository checks. Trace changed behavior through callers and
test both the changed paths and existing behavior at risk. On repeat reviews,
replay earlier failures and verify the behavior each fix needed to preserve.
For coverage gaps, test plausible failures in isolation and compare with the
base when practical.

For a PR, check the following when accessible.

| Evidence | What to verify |
| --- | --- |
| Merge requirements | Check conflicts, required reviews, and CI for the reviewed SHA. Treat unresolved threads as merge gates only when repository rules require it. |
| Description | Compare claims and required details against the diff and repository rules. Flag omissions or misleading claims. |
| Feedback | Read every page of reviews, unresolved threads, replies, and general comments, including edited bot summaries. |

Check each concern against the reviewed SHA using the same standard for every
author. Classify it as outstanding, addressed, or informational. Resolve a
thread once you verify the PR head fixes its concern.

Use `humanizer` for prose and `impeccable` for UI when requested or when they
would resolve a concrete concern. Missing optional skills do not affect the
verdict. Use `mattpocock-skills:grilling` only for unresolved design decisions
that could change the verdict or fix and that the evidence cannot settle.

### 3. Check each proposed fix

Before reporting or fixing a bug, trace the smallest plausible fix through
affected callers. Compare **base → reviewed revision → proposed fix** for
both the failing case and the supported cases at risk. Check overlapping
fixes together.

If a fix breaks another case, refine it and check again. Test the failing and
preserved cases in isolation when practical. Keep risks introduced by a
proposed fix separate from defects in the reviewed revision.

With `--fix` or an explicit fix request, fix only confirmed blockers. Make
the smallest safe edits against the reviewed revision and preserve unrelated
work. If there are no confirmed blockers, leave the checkout unchanged.

After editing, rerun the applicable repository checks and targeted regression
tests for the original failures and supported cases at risk. Reassess the
result and report what changed, which checks passed, failed or could not run,
and any remaining blockers.

`--fix` alone keeps the review in chat. When combined with `--comment` or
`--approve`, base the GitHub verdict solely on the reviewed PR head. Report
unpublished fixes and their check results separately in chat.

### 4. Assess a split if scope grows

If fixes keep exposing new changes or the combined fix is too large to verify
in one session, stop expanding it. Assess the split in chat.

- Use `mattpocock-skills:wayfinder` for this decision only. Identify the smallest
  change that meets the goal, what can ship separately, and any open decisions.
  Recommend keeping or splitting the issue and explain why.
- If Wayfinder requires explicit invocation, assess the split directly and give
  a ready-to-run `$mattpocock-skills:wayfinder` prompt with the goal, evidence,
  and open decisions.

Suggest an order when asked or when separate changes would be easier to review
or revert. Keep tests and required docs with each change. Splitting is optional.
Creating tracker issues requires separate authorization.

### 5. Give the verdict

Lead with the verdict, branch or PR, and reviewed SHA. Qualify local findings
when remote eligibility is unknown. Choose the first matching row. Pending
CI, approvals, or thread resolution alone are not confirmed failures.

| Verdict | Evidence |
| --- | --- |
| **Not ready** | A merge conflict, a confirmed failure to meet a project requirement, or a defect the change introduces or worsens with clear impact. |
| **Cannot verify yet** | Evidence needed to assess the change is missing. Name the smallest check or decision needed. |
| **Code looks ready, merge pending** | Only required CI, approvals, or thread resolution remain. Say which. |
| **Ready to merge** | The evidence supports merging and required checks have passed. |

For each blocker, give the trigger, impact, file and line when available, and
smallest safe fix or unresolved decision. For bugs, name the behavior to
preserve and how to test it. Summarize meaningful checks and gaps. Keep the
tone factual. Omit speculation, style preferences, and unrelated pre-existing
issues. Label useful optional suggestions **non-blocking**.

### 6. Publish on GitHub

Skip this step unless the user requests publication. Use the supplied PR or
the current branch’s unique open PR. If ambiguous, return the review in chat
and ask for the URL.

Recheck the head before posting. If it moved, review the new changes, refresh
affected checks, and reassess. If you cannot confirm or review the new head,
keep the assessment in chat and explain the gap. Publish only on a reviewed SHA.

Treat an explicit request to post as `--comment`. The `--approve` flag includes
`--comment` and authorizes automatic approval without another prompt.

| Result on the reviewed SHA | `--comment` | `--approve` |
| --- | --- | --- |
| Not ready | `REQUEST_CHANGES` | `REQUEST_CHANGES` |
| Cannot verify yet | `COMMENT` | `COMMENT` |
| Merge pending on required CI or thread resolution | `COMMENT` | `COMMENT` |
| Merge pending on required approvals alone | `COMMENT` | `APPROVE` |
| Ready to merge | `COMMENT` | `APPROVE` |

1. Check existing threads and reviews. If the same account already has an
   equivalent active review on the same SHA with the intended event, return
   its link and stop. Reference existing findings instead of repeating them.
2. Otherwise submit one review on that SHA. Begin with **AI-assisted review.**
   Include the verdict and relevant checks for that revision only. Place new
   verified blockers inline where the diff permits. Put other findings in the
   body and label optional suggestions separately.
3. On rejection, report the error without switching events. On timeout, check
   whether GitHub recorded the review before retrying. If uncertain, stop and
   report that uncertainty. Return the review link or error with the assessment.

## Common Rationalizations

| Shortcut | What to check instead |
| --- | --- |
| “CI passed, so the fix works.” | Exercise the original failure and the neighboring case most likely to regress. |
| “The bot marked it critical.” | Trace the claim through the current callers and guards. A code smell alone is non-blocking. |
| “I already commented on this commit.” | A comment cannot substitute for an approval or request for changes. |

## Red Flags

- The PR verdict relies on tests of local edits or a different SHA.
- A blocker describes a flaw in a proposed fix that the PR does not contain.
- An optional thread is the only reason given for withholding a ready verdict.

## Verification

- [ ] The verdict names the reviewed revision, checks run, and any missing evidence.
- [ ] Each blocker has a concrete impact and a safe next step.
- [ ] After fixes, report rerun checks, failures, and any remaining blockers.
- [ ] For publication, the review link confirms the intended event and SHA, or the error or uncertainty is explicit.
