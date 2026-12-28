---
name: ready-to-be-merged
description: Assess whether a branch or pull request is ready to merge, or address merge blockers when asked. Use --comment to publish a GitHub review.
---

# Ready to be merged

A readiness question calls for a review in chat. Preserve the checkout and index.
If asked to make the change mergeable, fix only confirmed blockers and recheck
the result. Committing, pushing, and merging each need separate authorization.

## Review the change

- Identify the target and base from the request, PR, or repository. Review the
  full diff from the merge base against the stated goal and applicable project
  requirements. Keep local edits separate from the PR head.
- Trace changed behavior through relevant callers and tests. Run applicable
  repository checks and choose additional verification to match the risk.
  For a PR, check conflicts, required reviews, and CI for the reviewed SHA
  when accessible. Distinguish code readiness from GitHub merge eligibility.
- Use a specialist review when requested or when it would resolve a concrete
  concern. Options include `humanizer` for prose, `impeccable` for UI, and
  `grilling` for open design decisions. A missing optional skill has no bearing
  on the verdict. Ask only when the answer could change the verdict or fix
  and the available evidence cannot settle it.

## Give a concise verdict

Lead with the verdict and identify the branch or PR and revision reviewed.

- **Ready to merge** when the evidence supports merging and required checks
  have passed. Qualify a local verdict if remote eligibility is unknown.
  If only CI or approval is pending, say **Code looks ready, merge pending**
  and name what must clear.
- **Not ready** for a defect the change introduces or worsens with a clear
  impact, a merge conflict, or a confirmed failure to meet a requirement.
- **Cannot verify yet** when essential evidence is missing and no blocker is
  confirmed. Name the smallest check or decision needed to finish.

For each blocker, give the triggering case, impact, file and line when
available, and smallest fix. Summarize meaningful checks and gaps. Keep the
tone factual and proportionate. Skip speculative concerns, style preferences,
and unrelated pre-existing issues. Include optional suggestions only when
useful and label them non-blocking.

Discuss splitting when asked or when independent changes would be easier to
review or revert separately. Suggest what to move and any ordering, keeping
tests and required docs with their change. Splitting is optional.

## Publish on GitHub

Post only for `--comment` or an explicit request to publish. Use the supplied PR
or the current branch's unique open PR. If unclear, give the review in chat and
ask for the URL.

Recheck the PR head before posting. If it moved, review the new changes and
refresh affected checks. Check existing threads and reviews for duplicates.
Reuse an equivalent review link for the same SHA.

Submit one `COMMENT` review on the reviewed SHA.
Begin with **AI-assisted review.** Include the verdict and relevant
checks for that SHA only. Place new verified blockers inline where the diff
permits. Keep other findings in the body and label optional suggestions
separately. If submission times out, check for an existing review before
retrying. If uncertain, stop and report the uncertainty. Return the review link
or the posting error with the assessment in chat.
