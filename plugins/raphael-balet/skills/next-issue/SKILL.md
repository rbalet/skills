---
name: next-issue
description: Search GitHub for work the user can start now. Use when asked which issue to tackle next, what fits a time budget, or how to prioritize a shortlist. Recommend one issue by default. Use --list [number] for a ranked list (default 10).
---

# Next Issue

## Overview

Recommend open GitHub issues the user can start now. Selection is read-only.
Leave assignments, comments, project fields, branches, and files untouched
unless the user separately requests action.

## When to Use

- **`$next-issue`** or **“What should I tackle next?”** Return one recommendation.
- **`$next-issue --list [number]`** or a request for a ranked list. Default to
  10 issues. An explicit positive integer sets the count, even above 10.
  For an invalid count, ask for a positive integer. Treat trailing filters
  such as `--list assigned to me` as search constraints.
- **“Find a frontend bug I can fix in an hour.”** Keep the area, issue type,
  and time budget throughout the search, including verification time.
- If the user already chose an issue and wants it implemented, skip selection.

## Process

### 1. Establish scope

Use the repository, organization, or GitHub Project the user named. Otherwise
use the current checkout’s issue tracker. For a fork, check where contributions
are tracked. With no clear repository, search only the signed-in user’s open
assignments across GitHub. If none fit, ask which backlog to search.

Use the GitHub connection or authenticated `gh`. Resolve the viewer’s GitHub
login before filtering by ownership. Apply hard constraints like “assigned to
me only” on every pass. For “something new”, exclude work already underway.

### 2. Search summaries first

Start with [GitHub issue search](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests).
Combine `is:issue is:open` with the scope (`repo:OWNER/REPO`, `org:ORG`,
`project:OWNER/NUMBER`, or `assignee:LOGIN`) and requested filters.
Start with one page of about 30 results. A small backlog needs one search.

For a larger backlog, run relevant searches in parallel within scope.
Use separate queries so unassigned issues can compete with assigned work.

| Look for | Filter or source |
| --- | --- |
| Work the user owns | `assignee:LOGIN` |
| Current commitments | Active iteration or project priority, `milestone:"NAME"`, or `label:"NAME"` using the repository’s actual priority labels |
| Available work | `no:assignee sort:created-asc` to include older issues that recent updates can bury |

Use the project’s own definitions of ready and urgent. Keep unlabeled work
eligible. Deduplicate by repository and number. Compare titles, owners,
priority, milestones, status, and dependency counts before reading threads.
Verify the strongest candidates in batches. Count only distinct issues that
pass step 3. Replace rejected candidates from the remaining results. Continue
through available pages within scope until the list is full or results run out.

### 3. Verify that work can start

Read each contender’s current issue, relevant comments, and project status.
Check the relevant files or tests on the target branch when needed to confirm
scope, continued relevance, or a time estimate.

- **Ownership.** Skip work claimed by someone else unless help is invited.
  An unassigned issue can still have an active contributor.
- **Dependencies.** Reuse `issue_dependencies_summary` from REST search.
  For nonzero or missing counts, check the relevant [GitHub dependencies](https://docs.github.com/en/rest/issues/issue-dependencies)
  under `repos/OWNER/REPO/issues/NUMBER/dependencies/`. The `blocked_by`
  endpoint lists prerequisites. The `blocking` endpoint lists work this
  issue can unlock. Skip work waiting on a dependency, decision, or external
  action. Consider the prerequisite itself if in scope.
- **Overlap.** Check linked PRs and search open PRs by issue reference and
  distinctive terms. Verify coverage before skipping a candidate. A mention
  alone proves little. Skip duplicates, fixes already on the target branch,
  and work covered by an active PR. For partial fixes, identify the remaining
  independent task. If the user’s own PR needs changes, suggest continuing
  it when that fits the request.
- **Readiness.** Require a concrete outcome and a way to check it. For a
  tracker, prefer a ready child issue. For a time limit, include setup and
  tests and flag uncertainty instead of promising a duration. If metadata
  is unavailable, use the discussion and code. Withhold a pick if a missing
  check could change whether the user can start.

### 4. Choose and explain

Honor the user’s goal first. Prefer explicit project priorities and deadlines.
Give a prerequisite the urgency of the work it directly unblocks. Then compare
demonstrated user impact and other work unlocked. Break ties with the user’s
existing commitments, relevant recent work, and the smaller verifiable change.
When priority data is absent, rely on impact and feasibility. Avoid scoring
by age, comment count, or reactions.

- **Single pick.** Link `owner/repo#number` and the title. Explain **why now**,
  give one **first step**, and say how to verify success.
- **Ranked list.** Number the issues in priority order, best pick first.
  Give each a linked `owner/repo#number` and title, a brief reason, and a
  concrete first step. If fewer qualify, return only those and explain the
  shortfall. Omit issues that require completing another listed issue first.

If nothing qualifies, state what was checked and the smallest action that
would unblock progress. Distinguish an empty search from limited coverage,
missing access, or an unavailable check. Never invent a recommendation.

## Common Rationalizations

| Shortcut | Better check |
| --- | --- |
| “It’s the highest priority.” | If it depends on another open issue, see whether the user can clear that prerequisite today. |
| “It’s tagged easy.” | Check which callers, tests, and setup the change actually needs. |

## Red Flags

- A recent bot comment is the only evidence of urgency.
- An issue marked ready has a later maintainer comment putting it on hold.

## Verification

- [ ] Every linked recommendation is open, in scope, and fits the user’s constraints.
- [ ] The list contains the requested number of distinct issues or explains the shortfall.
- [ ] Ownership, blockers, and overlapping work were checked or specific gaps disclosed.
- [ ] The evidence supports each recommendation and first step.
