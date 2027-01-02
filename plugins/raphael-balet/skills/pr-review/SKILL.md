---
name: pr-review
description: Review a branch or PR for merge readiness. Use --fix to fix confirmed blockers locally and independently review the patch, --comment to publish a GitHub review, or --approve to approve a ready PR.
---

# PR Review

## Overview

Lead with a verdict for the exact revision reviewed. Distinguish defects in the
change from pending GitHub requirements and gaps in the evidence.

## When to Use

- **“Is this ready to merge?”** Review in chat. Preserve the checkout and index.
- **`--fix` or “Make this mergeable.”** Fix confirmed blockers locally, rerun
  checks, and get an independent review of the final patch.
- **“Post the review.”** Use the [publishing rules](#6-publish-on-github) for
  explicit requests, `--comment`, or `--approve`.

Committing, pushing, and merging each require separate authorization.

## Process

### 1. Identify the revision

Resolve the target and base. From the request, issue, PR, and repository,
identify the intended outcome, supported workflows at risk, and explicit
exclusions. Keep local edits separate from the PR head.

Review the full diff from the merge base. For repeat reviews, reuse verified
coverage if the base branch SHA, merge base, and scope are unchanged and the
previously reviewed head is an ancestor of the current head. In that case,
focus all reviewers on changes since that head, affected consumers, and open
findings. Fall back to a full review when uncertain or explicitly requested.

For logic or behavior changes, use `mattpocock-skills:code-review` for independent,
parallel Standards and Spec reviews. Assign a third independent reviewer to
find regressions outside the diff. Have them follow changed data into unchanged
code and report which consumers they checked, concrete failures, and coverage
gaps. Give all three reviewers the exact diff, resolved base, originating
issue or spec, and the scope check below. If the spec is missing, check the
stated goal directly and note any gaps. This skill governs scope, questions,
and verdict.

#### Check for scope drift

Before investigating another edge case, proposing a fix, or repeating a
review, ask yourself **What could break, for whom, and how does the PR cause
or worsen it?** Apply the same question to each proposed fix and to reviewer
and bot suggestions.

- Continue for a project requirement or a concrete risk to a supported
  workflow, including rare inputs and newly exposed failures in unchanged
  code. Investigate credible security or data loss risks even from invalid input.
- If the link is unclear, check the relevant contract or caller. Stop that
  investigation if no concrete risk remains. Treat optional hardening for
  unsupported configurations, unrelated cleanup, and extra features as
  **non-blocking**. Mention useful follow-ups once. Exclude them from `--fix`
  and the merge decision.
- Finish once required checks, known failures, and affected workflows are
  accounted for. Reopen settled findings only on relevant changes or new evidence.

### 2. Test the change and check the PR

Run applicable repository checks on the current revision. Inspect scripts
and CI for coverage of changed files, including tests. If typed tests only
get transpiled, run the project's type checker with the config that includes
them. For example, in an npm project with TypeScript installed, build any
required dependencies, then run `npm exec -- tsc -p tsconfig.spec.json --noEmit`
if that config applies. Flag skipped checks and distinguish new failures from
baseline failures. Suggest adding a missing type check to CI when relevant.

On a full review, test the affected workflow end to end. For persisted data,
save, reload, edit again, and verify the second save. Test plausible failures
in isolation and compare with the base when practical.

For stateful changes, test the sequences the change can disrupt. Vary the
active item itself and a neighboring item separately. Where timing matters,
try the next action both before and after the pending update renders or
commits. Continue through a subsequent edit, reset, or model write. At each
step, check the expected state of each affected consumer. For UI selections,
check the model, native control, visible selection, and ARIA state together.
A pending choice may differ from the model until blur or submit.

On repeat reviews, replay earlier failures and check the behavior each fix
must preserve. When reusing prior coverage, limit new exploration to risks
raised by the changes or new evidence.

When a change expands accepted values, trace each newly supported form through
conversion and storage to every consumer in the repository. Check literal
comparisons, selectors, and other implicit contracts for reserved values.
For each special meaning, test a collision and a valid neighboring value
through the next operation that could overwrite or delete data.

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

#### Verify the final local patch

After editing, rerun the applicable checks from step 2. Include regression
tests for the original failures and the supported sequences each fix puts at risk.

Give a fresh, independent reviewer the combined fix diff against the reviewed
revision, including new files. Supply the original findings, intended behavior,
and scope check. Ask for a read-only review that traces affected consumers,
tries a plausible failure beyond the author's tests, and reports what they
checked, reproducible regressions, and gaps.

Verify findings against the base, reviewed revision, and patch. Fix confirmed
regressions within scope. After any further edits, rerun affected checks and
repeat independent review on the updated diff.

Declare the local fix complete only when the exact final patch has passed
independent review and applicable checks, with no confirmed blockers left.
If a required check or independent review is unavailable, report the local
fix as unverified and name the gap.

`--fix` alone keeps the review in chat. When combined with `--comment` or
`--approve`, base the GitHub verdict solely on the reviewed PR head. Report
unpublished fixes and their check results separately in chat.

### 4. Assess a split if scope grows

If a fix uncovers another issue, repeat the scope check before expanding the
patch. If confirmed blockers keep expanding the work or the combined fix is
too large to verify in one session, stop expanding it and assess a split in chat.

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
2. For both `--comment` and `--approve`, always apply `$i-have-adhd` to the
   review body and every inline comment, regardless of the GitHub event.
   Reuse its loaded instructions or read its installed `SKILL.md` directly
   (e.g. `~/.agents/skills/i-have-adhd/SKILL.md`) if it requires explicit
   invocation. If unavailable, keep the review in chat and name the missing
   skill. Keep writing instructions private.
3. Begin with **AI-assisted review.** Give the verdict and reviewed SHA,
   then the most important action, if any. Summarize checks for that SHA.
   Group related findings by fix, highest impact first, with at most five
   items per group. Preserve every verified blocker. Place new blockers
   inline where the diff permits. Number multi-step reproductions and give
   one concrete next step per fix. Put other findings in the body and label
   optional suggestions **non-blocking**.
4. Submit one review on that SHA using the event above.
5. On rejection, report the error without switching events. On timeout, check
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
- [ ] Each blocker names a violated requirement or a regression, its impact, and a safe next step.
- [ ] After fixes, report the changes, rerun checks, independent review of the final patch, and remaining blockers or gaps.
- [ ] Before posting, the body and every inline comment follow `$i-have-adhd` and cover all verified blockers.
- [ ] For publication, the review link confirms the intended event and SHA, or the error or uncertainty is explicit.
