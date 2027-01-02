---
name: next-task
description: Choose a GitHub issue, PR review or follow-up, or rank several with --list [number]. Use --email to pick from Outlook’s Copilot folder, --issue or --pr to filter by type and --unassigned to include work with no assignees.
---

# Next Task

## Overview

Recommend the next action the user can take on GitHub. Selection is read-only.
Leave assignees, review requests, comments, approvals, project fields, branches
and files untouched. If the user already chose a task and wants it implemented
or a specific PR reviewed, skip selection.

## When to Use

- **`$next-task`** or **“What should I tackle next?”** Pick one task across
  assigned work, incoming review requests and the user's own PR follow-ups.
- **`$next-task --list [number]`** Rank up to 10 tasks by default. Accept any
  positive integer, including counts above 10. Ask for a positive integer if
  the supplied count is invalid. Flags and trailing filters are not counts.
- **`--email`** Pick only from GitHub notifications in Outlook’s Copilot
  folder. Combine with the other flags in any order. Leave messages and
  read state untouched. Never run mailbox cleanup during selection.
- **`--issue`** Recommend only work on issues.
- **`--pr`** Recommend only PR reviews, re-reviews, author follow-ups and,
  with `--email`, replies to direct questions on PRs.
  With both type flags or neither, include both types. Type filters work for
  single picks and lists, in any order with `--list [number]` and `--unassigned`.
- **`$next-task --unassigned`** Add issues and PRs with zero assignees to the
  same pool. Evaluate and rank them as if assigned to the user. Keep their
  actual ownership visible.
- **“Unassigned only”** searches only issues and PRs with zero assignees,
  even without the flag. **“Assigned to me only”** requires actual assignment.
- **“Reviews only”** includes first reviews and re-reviews. Exclude author
  follow-ups. Preserve type, area and time constraints on every search.

## Process

### 1. Establish scope

Use the GitHub connection or authenticated `gh` to resolve the viewer's login.
Respect any named repository, organization or GitHub Project. Otherwise,
with `--email`, include all repositories represented in Copilot. For a normal
GitHub search use the current checkout's upstream tracker, checking where a
fork takes contributions. Without a clear scope, search only the viewer's
personal queues across GitHub. Ask which backlog to include before searching
broadly for unassigned work.

### 2. Find candidates

**With `--email`** use the [read-only notification list](../cleanup-mailbox/references/github-notifications.md)
instead of the search queries below. Apply scope, type and ownership filters
within that list. Never fill gaps with unrelated GitHub results. If Outlook
is unavailable, report the gap and stop.

Keep open items where the viewer owes an action. Include direct questions
and requests for feedback even without assignment. Check the latest thread
and reviewed commit against the notification. Skip already answered requests
unless a new follow-up needs attention. A subscription alone doesn't qualify.
With `--unassigned`, also consider unclaimed work from the folder.
Proceed to step 3 with one candidate per item.

**Without `--email`**

Use [GitHub search](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests)
with `is:open`, the scope (`repo:OWNER/REPO`, `org:ORG` or
`project:OWNER/NUMBER`) and the user's filters. Run only the rows matching
the selected types (`is:issue`, `is:pr` or both) in parallel. Start with
about 30 results per query.

| Candidates | Additional filters |
| --- | --- |
| Assigned issues | `is:issue assignee:LOGIN` |
| Assigned PRs | `is:pr assignee:LOGIN` |
| Incoming reviews, including team requests | `is:pr review-requested:LOGIN` |
| Possible re-reviews after the author responds | `is:pr reviewed-by:LOGIN` |
| Feedback or fixes on the user's PRs | `is:pr author:LOGIN` |
| With `--unassigned` or an explicit request for unassigned issues | `is:issue no:assignee` |
| With `--unassigned` or an explicit request for unassigned PRs | `is:pr no:assignee` |

Keep the selected types on every page and fallback search. Inspect linked
items of either type for context and overlap, but never recommend an excluded
type to fill a short list.

Deduplicate by repository and number, retaining all matching roles. Check the
actual assignee list before including an item through `--unassigned`. Missing
metadata or an empty reviewer list cannot establish that. A review request can
qualify even when the author is assigned. Keep `assignee:LOGIN` and
`no:assignee` in separate queries.

Compare milestones, priorities, iteration, status and dependencies across
queues before reading threads. For large backlogs, search within each queue
for project priorities and scan older results with `sort:created-asc`. Keep
unlabeled work eligible. Verify the strongest candidates in batches. Replace
rejected candidates and paginate until the list is full or results run out.

### 3. Verify the next action

Read the current item, relevant discussion and project status. Confirm the
user can act now. Skip items on hold, claimed by someone else without an
invitation to help, or waiting solely on others. For “something new”, exclude
work the user already started.

**Answer a question from email**

For a direct question on an issue or PR, confirm the viewer still owes
the answer. Link the specific GitHub thread and identify what needs a
decision. Recommend the reply without posting it. For reviews only, skip
standalone questions.

**Work on an issue**

- Check `issue_dependencies_summary` from REST search. For missing or nonzero
  counts, inspect the [dependency endpoints](https://docs.github.com/en/rest/issues/issue-dependencies)
  under `repos/OWNER/REPO/issues/NUMBER/dependencies/`. Check `blocked_by` for
  prerequisites and `blocking` for work unlocked. Prefer a ready prerequisite
  or concrete child over a blocked issue or tracker.
- Check linked PRs and search open PRs by reference and distinctive terms.
  Verify coverage against the target branch and tests. Skip duplicates and
  completed fixes. If a PR covers the issue, consider its review or follow-up
  only if the PR independently qualifies. Keep a partial issue only for a
  distinct, actionable remainder.

**Review or follow up on a PR**

- Check the author, assignees, outstanding reviewer and team requests, draft
  state, current head, changed files, relevant diff, checks and conflicts.
  Read review decisions, unresolved threads and replies in commit order.
  Compare the last reviewed commit with the current head. Disregard dismissed
  reviews, resolved findings and feedback already addressed.
- **Review** another author's PR when the user or their team has a pending
  request. For PRs found through assignment or `--unassigned`, confirm an
  additional review would help. Respect requests reserved for someone else.
  Skip drafts unless feedback is invited.
- **Re-review** when the author requests another pass or new commits address
  the user's findings. Identify what changed. Skip already reviewed work with
  no new action and PRs waiting on the author to address feedback.
- **Follow up** on the user's own PR, including a draft, when a concrete
  response, fix, failing check or conflict needs their attention. Never
  suggest self-review. An unassigned PR by someone else is a potential review,
  never permission to take over their branch.
- Identify a specific review question, file, test or thread to start with.
  Skip PRs waiting only on CI or approval from someone else. Pending CI alone
  need not prevent a useful review.

Require a concrete outcome and verification step. Include setup, review or
implementation and checks in time estimates. If metadata is unavailable,
use discussion and code. Withhold a pick if missing evidence could change
readiness. Disclose coverage gaps.

### 4. Rank and explain

Rank eligible tasks together. Honor the user's goal, project
priorities and deadlines first. Give prerequisites and reviews the urgency of
work they directly unblock. Then weigh user impact, work unlocked, relevant
recent work and the smaller verifiable task. Apply the same criteria to
unassigned work. Avoid ranking by age, comments or reactions.

Give each task an action, linked `owner/repo#number` and title, reason to
act now and concrete first step. Mark unassigned picks.

- **Single pick.** Include how to verify success.
- **List.** Number distinct tasks best first. Count a linked issue and PR
  only once for the same action. Omit tasks that depend on completing
  another listed task first.
- **Short or empty list.** Explain exclusions or limited access. If nothing
  qualifies, say what was checked and the smallest step to unblock progress.

## Common Rationalizations

| Shortcut | Better check |
| --- | --- |
| “No assignee means nobody is working on it.” | Check claims, linked PRs and who owes the next response. |
| “Changes requested means I should review.” | Check whose feedback it is and whether the author has responded. |

## Red Flags

- A recent bot comment is the only evidence of urgency.
- A maintainer put the item on hold after it was marked ready.

## Verification

- [ ] Each recommendation is open, in scope and actionable by the viewer.
- [ ] With `--email`, every pick traces to a Copilot notification and mail is unchanged.
- [ ] Assignees, reviewer roles, blockers and overlapping work were checked.
- [ ] The list contains the requested number of distinct tasks or explains the shortfall.
- [ ] Each first step is supported by current evidence.
