---
name: pr-review
description: Assess whether a branch or pull request is ready to merge, or address merge blockers when asked. Use --comment to publish a GitHub review or --approve to automatically approve a ready PR.
---

# PR Review

A readiness question calls for a review in chat. Preserve the checkout and index.
If asked to make the change mergeable, fix only confirmed blockers and recheck
the result. Committing, pushing, and merging each need separate authorization.

## Review the change

- Identify the target and base from the request, PR, or repository. Review the
  full diff from the merge base against the stated goal and applicable project
  requirements. Keep local edits separate from the PR head.
- For logic or behavior changes, use `mattpocock-skills:code-review` for
  independent, parallel Standards and Spec reviews. Pass the exact diff,
  resolved base, and originating issue or spec. If no spec is available,
  check the stated goal directly and note any gaps. Keep the review scope,
  questions, and final verdict governed by `pr-review`. Code smells
  alone are non-blocking.
- Run applicable repository checks. Trace changed behavior through callers
  and run targeted regression tests for both the changed paths and existing
  behavior at risk. On repeat reviews, replay earlier failures and check
  the behavior the fixes had to preserve. Where coverage is missing, test
  plausible failures in isolation and compare with the base when practical.
- For a PR, check conflicts, required reviews, and CI for the reviewed SHA
  when accessible. Distinguish code readiness from GitHub merge eligibility.
- Check the PR description against repository requirements and the diff.
  Flag missing required details or misleading claims.
- Read all pages of reviews, unresolved threads, replies, and general comments,
  including edited bot summaries. Verify concerns against the reviewed SHA.
  Classify feedback as outstanding, addressed, or informational. Apply the
  same blocker criteria to everyone.
- Treat open threads as merge gates only when repository rules require it.
  Resolve each thread once you verify the PR head fixes its concern.
- Use `humanizer` for prose and `impeccable` for UI when requested or when they
  would resolve a concrete concern. A missing optional skill has no bearing
  on the verdict.
- Use `mattpocock-skills:grilling` only for unresolved design decisions.
  Ask only about decisions that could change the verdict or fix and that
  the available evidence cannot settle.

## Check each proposed fix

Before reporting or fixing each bug, trace the smallest plausible fix
through affected callers as if it were part of the diff. For the failing
case and supported cases at risk, compare what the base did, what the
reviewed revision does, and what the fix would change. Check overlapping
fixes together.

If the fix breaks another case, refine it and check again. Test the failing
and preserved cases in isolation when practical. After an authorized edit,
rerun those tests against the actual change. Keep risks introduced only by
a proposed fix separate from blockers in the reviewed revision.

## Decide whether to split

If fixes keep exposing new changes or the combined fix is too large to
verify in one session, stop expanding it and assess the split in chat.

1. Use `mattpocock-skills:wayfinder` for the split decision only. Identify
   the minimum change that meets the goal, what can ship separately, and
   which decisions remain open. Recommend keeping or splitting the issue
   and explain why.
2. If Wayfinder requires explicit invocation, make that assessment directly
   and include a ready-to-run `$mattpocock-skills:wayfinder` prompt with
   the goal, evidence, and open decisions. Creating tracker issues requires
   separate authorization.

When asked or when independent changes would be easier to review or revert,
suggest an order for the split. Keep tests and required docs with each
change. Splitting is optional.

## Give a concise verdict

Lead with the verdict and identify the branch or PR and revision reviewed.

- **Ready to merge** when the evidence supports merging and required checks
  have passed. Qualify a local verdict if remote eligibility is unknown.
  If only CI, approval, or required thread resolution remains, say
  **Code looks ready, merge pending** and name what must clear.
- **Not ready** for a defect the change introduces or worsens with a clear
  impact, a merge conflict, or a confirmed failure to meet a requirement.
- **Cannot verify yet** when essential evidence is missing and no blocker is
  confirmed. Name the smallest check or decision needed to finish.

For each blocker, give the triggering case, impact, file and line when
available, and smallest safe fix or unresolved decision. For bugs, name
the behavior to preserve and how to test it. Summarize meaningful checks
and gaps. Keep the tone factual and proportionate. Skip speculative concerns,
style preferences, and unrelated pre-existing issues. Include optional
suggestions only when useful and label them non-blocking.

## Publish on GitHub

Post only when the user invokes `--comment`, `--approve`, or explicitly asks
to publish. `--approve` includes `--comment` and authorizes automatic approval
without another prompt. It never authorizes merging. Use the supplied PR or
the current branch's unique open PR. If unclear, give the review in chat and
ask for the URL.

Recheck the PR head before posting. If it moved, review the new changes,
refresh affected checks, and reassess the verdict. Choose one event for
the reviewed SHA.

- **Not ready** with a confirmed blocker → **Request changes** (`REQUEST_CHANGES`),
  even with `--approve`.
- With `--approve` → **Approve** (`APPROVE`) for **Ready to merge**, or for
  **Code looks ready, merge pending** when only required approvals remain.
- Otherwise → **Comment** (`COMMENT`), including when required CI or thread
  resolution is pending or the verdict is **Cannot verify yet**.

Check existing threads and reviews for duplicates. Reuse only an equivalent,
still-active review by the same account on the same SHA with the intended
state. A prior comment cannot substitute for approval or a request for changes.
Reference existing findings instead of reposting them.

Submit one review on the reviewed SHA. If GitHub rejects the selected event,
report the error in chat without switching events.

Begin with **AI-assisted review.** Include the verdict and relevant
checks for that SHA only. Place new verified blockers inline where the diff
permits. Keep other findings in the body and label optional suggestions
separately. If submission times out, check for an existing review before
retrying. If uncertain, stop and report the uncertainty. Return the review link
or the posting error with the assessment in chat.
