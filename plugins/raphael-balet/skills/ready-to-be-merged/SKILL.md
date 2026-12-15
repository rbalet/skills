---
name: ready-to-be-merged
description: Assess whether a branch or pull request is ready to merge. Distinguish blockers from optional follow-ups and recommend whether to split the PR. Use for merge-readiness checks and requests to make an existing change ready for merge. With --comment, publish an AI-assisted GitHub review.
---

# Ready to be merged

Review the actual change and give an evidence-backed merge verdict. A readiness
question requests review; apply fixes only when the user also requests them.
Report in chat by default. Passing `--comment` explicitly authorizes posting
the review to GitHub in the same invocation. An explicit request to post also
suffices. Committing, pushing, and merging require their own authorization.

## Establish the candidate

- Read the applicable repository instructions and the change's issue or spec.
  Resolve the intended base from the user's request, then the PR metadata or
  repository evidence. Ask only when the target remains ambiguous.
- Record the branch, head SHA, base SHA, and working-tree/index state. Compare
  the candidate with its merge base. Account separately for local changes that
  are absent from the PR; report exactly which version the review covers.
- Check for an unfinished merge or rebase, unresolved paths, conflict markers,
  and diff errors. These block readiness; continue independent review where
  useful and identify checks that require a resolved candidate.
- Inspect current PR checks, mergeability, and required reviews when accessible.
  Associate CI evidence with the reviewed SHA. Missing results are unverified,
  not passing. Keep local readiness distinct from remote merge eligibility.

## Assess scope and whether to split

Establish the intended outcome from the user's request, PR description, and
linked issue or spec. Review the entire diff. A regression the PR introduces or
worsens can block the merge even outside the stated goal. So can an unmet
requirement that applies to this change.

Treat suggestions from any review that would expand the scope as **non-blocking
follow-ups**. Explain the benefit of each proposal, such as fixing an unrelated
pre-existing issue. These suggestions never count as errors or affect the verdict.
A general request to make the PR mergeable does not authorize implementing them.

Always recommend **keep together** or **split** and briefly explain why. Look for
changes that reviewers could assess, test, or revert independently. Keep each
behavior with its tests and required docs. Size alone is a weak reason to split.
When splitting would help, name what stays in this PR, what moves to each
smaller PR, and any merge order. The recommendation itself is non-blocking.

## Route by what changed

Classify by behavior and content, not file extension. A component can contain
prose, presentation, and logic. Apply every relevant row to mixed changes; cover
generated output through its source and generation checks.

| Change | Skill | Review focus |
| --- | --- | --- |
| Documentation and prose | `humanizer` | Clear, natural writing that preserves meaning. Check technical claims and links against their sources separately; prose quality alone does not establish correctness. |
| UI and UX | `impeccable` | Use its audit workflow for implementation quality. Include critique when hierarchy, navigation, or the interaction design changes. Inspect affected flows, accessibility, responsive layouts, and relevant loading, empty, error, and disabled states. |
| Logic and behavior | `grill-me` | Stress-test the changed decisions and assumptions against requirements, callers, and tests. Cover applicable boundaries such as authorization, validation, persistence, concurrency, and failure recovery. |

Resolve each selected skill from the active catalog and read its `SKILL.md`.
`grill-me` is a compatibility entry for Matt Pocock's `grilling`; load `grilling`
directly when the alias is not exposed. Resolve names at runtime rather than
pinning a plugin cache version. If a required skill is unavailable, report that
review gap and continue the other applicable reviews.

Use Humanizer's embedded workflow to prepare proposed wording during review.
Keep the reviewed checkout and index intact, including when a supporting skill
normally edits files or saves reports. Use an isolated worktree for checks or
artifacts that would change repository files, following its local workflow.

For logic, first answer factual questions from code, specs, tests, and existing
user decisions. Apply the grilling decision tree only to the changed behavior.
Bring the user concrete unresolved decisions with recommended answers, following
the skill's question rounds. Reuse settled decisions; do not invent questions
when the evidence already establishes the intended behavior. Grilling supplements
code review and tests; it does not replace either.

## Verify and report

Run the repository's required checks appropriate to this change. Use targeted
behavior tests for logic and browser evidence for visible changes. Documentation
alone needs prose, formatting, and factual/link review unless the repository
requires more. Record passed, failed, and skipped checks with reasons. When fixes
are authorized, verify the final diff and refresh evidence affected by the fixes.

Lead with one verdict:

- **Ready to merge:** applicable reviews and required checks passed for the
  reviewed version, with no unresolved blockers and confirmed merge eligibility.
- **Not ready:** a defect introduced or worsened by the change, a conflict,
  a failed requirement, or an unresolved decision essential to the change
  blocks the merge.
- **Cannot verify yet:** required evidence or review coverage is unavailable,
  without a confirmed blocker. State what is needed to finish.

Name the reviewed branch/PR and revision. List actionable blockers with file/line
links, user impact, and the smallest next step. Give the split recommendation
and list optional follow-ups, including wording or visual polish, separately
from blockers. Summarize the selected skills and checks actually completed.
End with remaining verification gaps and material risks.

## Publish with `--comment`

Run `$ready-to-be-merged --comment <GitHub PR URL>`. With no URL, use the
current branch's open PR if it resolves unambiguously. If the target is missing
or ambiguous, report the assessment in chat and ask for the PR URL.

- Before posting, confirm the PR's head SHA still matches the reviewed head.
  If it moved, review the intervening changes and refresh affected checks.
  Publish only findings and evidence that apply to the PR.
- Submit one GitHub pull request review with the `COMMENT` event, anchored to
  the reviewed head SHA. Start the body with **AI-assisted review using Codex.**
  Include the verdict, checks, and split recommendation even when there are no
  findings. Keep optional follow-ups in a separate, clearly non-blocking section
  of the review body. Attach each new, verified blocker inline on the relevant
  diff line. Put blockers without a valid diff line in the review body.
- Check existing reviews and threads to avoid duplicate findings. If an
  equivalent review already exists for this SHA, return its link. If submission
  times out, check GitHub before retrying. Return the published review link in
  chat, or report the posting error and keep the assessment available there.
