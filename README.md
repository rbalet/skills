# Raphaël Balet’s Agent Skills

**Five workflows for Git, GitHub and Outlook in Codex.**

Choose your next issue or PR review, clear handled GitHub notifications from Outlook, report a problem, resolve conflicts without losing local edits, or check whether a pull request is ready to merge.

```text
      PICK                CLEAN UP              REPORT              RESOLVE              REVIEW
┌────────────────┐  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐
│  Issues + PRs  │  │  Copilot mail  │  │  Notes + logs  │  │   Both sides   │  │  Diff + tests  │
│       ↓        │  │       ↓        │  │       ↓        │  │       ↓        │  │       ↓        │
│   Next task    │  │ Deleted Items  │  │  Issue (+ PR)  │  │   Staged fix   │  │ Merge verdict  │
└────────────────┘  └────────────────┘  └────────────────┘  └────────────────┘  └────────────────┘
    $next-task       $cleanup-mailbox      $report-issue    $fix-merge-conflicts    $pr-review
```

## Choose a skill

| What you need | Skill | Example prompt |
| --- | --- | --- |
| Choose what to work on | [`$next-task`][next] | `$next-task --list 5 --unassigned` |
| Clean up GitHub notifications in Outlook | [`$cleanup-mailbox`][cleanup] | `$cleanup-mailbox` |
| Report a problem | [`$report-issue`][issue] | `$report-issue The installation guide links to a missing page. The new page is docs/setup.md.` |
| Resolve a Git conflict | [`$fix-merge-conflicts`][conflicts] | `$fix-merge-conflicts Resolve this rebase and leave the fixes staged.` |
| Decide whether to merge | [`$pr-review`][review] | `$pr-review Is this branch ready to merge into main?` |

## Quick start

```sh
codex plugin marketplace add rbalet/skills
codex plugin add raphael-balet@rbalet
```

For reviews of logic or behavior changes, also install [Matt Pocock’s skills][mattpocock] for the required `code-review` workflow.

```sh
codex plugin marketplace add mattpocock/skills
codex plugin add mattpocock-skills@mattpocock
```

To publish GitHub reviews, also install [`i-have-adhd`][adhd].

Start a new Codex chat after installation.

## Choosing the next task

`$next-task` ranks your assigned issues and PRs, incoming review requests, and follow-ups on your own PRs. It checks what changed since your last review and who needs to act next. It searches the current repository unless you name a repository, organization, or GitHub Project. Outside a repository, it starts with your personal work across GitHub.

Use `--issue` for issues only or `--pr` for PR reviews, re-reviews and follow-ups on your own PRs. Both flags together or neither give a mixed result. These filters work with a single pick or a list.

Add `--unassigned` to give issues and PRs with no assignees the same weight as your assignments. A PR can have a requested reviewer even when it has no assignee. The skill checks for active contributors and labels unassigned picks. It never assigns work or posts a review.

Use `--email` to rank only GitHub work from Outlook’s **Copilot** folder across repositories. You can narrow the scope by naming a repository, organization or project. Direct questions count even without assignment. Mail stays untouched.

| Prompt | Result |
| --- | --- |
| `$next-task` | One recommendation with a way to verify success |
| `$next-task --list` | Up to 10 tasks in priority order |
| `$next-task --email --pr --list 3` | Up to 3 PRs needing your attention from Copilot mail |
| `$next-task --list --issue --unassigned` | Up to 10 assigned or unassigned issues |
| `$next-task --pr --list 5 --unassigned` | Up to 5 PRs to review, re-review or follow up on |
| `$next-task --unassigned` | One pick from your work and unassigned tasks |
| `$next-task --list 5 --unassigned on ngx-formly/ngx-formly` | Up to 5 tasks from both groups in that repository |
| `$next-task --unassigned --list 3 reviews only` | Up to 3 PRs to review, including unassigned PRs |
| `$next-task --list 5 unassigned only` | Up to 5 tasks with no assignees |
| `$next-task --list 5 assigned to me only` | Up to 5 tasks explicitly assigned to you |

Each recommendation includes a link, why it matters now, and a first step. Use `--list [number]` with any positive integer to set the count. If fewer tasks are ready, the skill explains why. The search leaves GitHub and your checkout unchanged.

## Cleaning up Copilot mail

Connect Outlook Email and GitHub for both mailbox workflows. Run `$cleanup-mailbox` to move GitHub notifications in **Copilot** to **Deleted Items** for closed issues and closed or merged PRs. For open threads, it moves only messages you already answered or reviewed on GitHub. New questions, unreviewed updates and uncertain matches stay in place.

Use `$cleanup-mailbox preview` to see what would move without changing mail.

## Issue reports and linked PRs

`$report-issue` finds or files the issue, then checks whether the fix is clear, low risk, and easy to verify. You can also give it an existing issue URL.

For a simple fix, Codex shows the issue link, proposed change, and verification plan. **It waits for your confirmation before starting the PR.** If you decline, the issue stays open and your checkout stays untouched.

Once you confirm, Codex creates a branch, implements and verifies the fix, pushes it, and opens a linked PR. You get both URLs. For a complete fix targeting the default branch, [GitHub closes the issue on merge](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue). The skill never merges the PR.

If the fix needs a design decision, checks fail, or access is missing, you get the issue or draft and a short explanation.

Ask for **a draft only** to keep the report local, or **the issue only** to file it without attempting a PR. Delegated tasks and GitHub Project planning also stop after verification.

### Repository instructions

Put project-specific issue guidance in `.issues/AGENTS.md` at the repository root. Link any additional instructions from there. For example, describe where to file work, how to choose a type or assignee, and how to schedule roadmap items. In a multi-repository project, identify which repositories share those defaults.

`$report-issue` reads the home guidance for routing and checks the destination’s own instructions and issue templates. Without custom instructions it works directly on GitHub, including repositories with no issue types or required assignees. See the [GitHub checks](plugins/raphael-balet/skills/report-issue/references/github-operations.md) for optional verification and Project operations.

## PR review options

**`$pr-review` returns its verdict in chat by default.** To publish a GitHub review, use `--comment`, `--approve`, or explicitly ask to post it. You can omit the URL when the current branch has exactly one open PR.

```text
$pr-review <PR URL>
$pr-review --fix <PR URL>
$pr-review --comment <PR URL>
$pr-review --approve <PR URL>
```

`--fix` applies local fixes for confirmed blockers and reruns the relevant checks. For stateful changes, it tests how the next action affects the result. A fresh reviewer checks the final patch for regressions, including cases the original tests missed. If independent review is unavailable, the local fix is reported as unverified.

Without confirmed blockers, the working tree stays unchanged. Committing, pushing, and merging each require separate authorization.

You can combine `--fix` with either publishing flag. The GitHub review reflects the PR head. Local fixes are reported separately in chat.

| Review result | `--comment` | `--approve` |
| --- | --- | --- |
| Confirmed blocker | Request changes | Request changes |
| Essential evidence missing | Comment | Comment |
| Waiting for required CI or thread resolution | Comment | Comment |
| Only required approvals pending | Comment | Approve |
| Ready to merge | Comment | Approve |

A confirmed blocker takes precedence. Only threads that the repository requires you to resolve can hold up a merge. `--approve` authorizes approval without another prompt.

## How the skills work

Each skill follows [Addy Osmani’s skill structure](https://github.com/addyosmani/agent-skills/blob/main/docs/skill-anatomy.md). It explains when to use it, walks through the task, flags common mistakes, and ends with a verification checklist.

- [**Next Task**][next] checks issues and PRs for blockers, active contributors, outstanding reviews, and existing fixes. It weighs project priorities, user impact, and work each task would unblock.
- [**Cleanup Mailbox**][cleanup] checks current GitHub status, replies and reviews before moving individual Outlook messages.
- [**Report Issue**][issue] uses the [issue template][template] to separate observations from suspected causes and checks for existing issues and PRs before creating new ones.
- [**Fix Merge Conflicts**][conflicts] compares the base and both changes, checks the combined behavior, and stages only the resolutions. Continuing the Git operation depends on what you requested.
- [**PR Review**][review] checks the diff, tests proposed fixes for regressions, and distinguishes code readiness from GitHub merge requirements.

<details>
<summary><strong>External skills and when they apply</strong></summary>

`$next-task`, `$cleanup-mailbox` and `$fix-merge-conflicts` run without external skills.

| Used by | External skill | When it applies |
| --- | --- | --- |
| `$pr-review` | [`mattpocock-skills:code-review`][mattpocock] | **Required** for logic or behavior changes. Checks project standards and requested behavior independently. |
| `$pr-review` | [`i-have-adhd`][adhd] | **Required** for the review body and inline comments when publishing with `--comment` or `--approve`. If unavailable, the review stays in chat. |
| `$pr-review` | [`mattpocock-skills:grilling`][mattpocock] | Only for unresolved design decisions that could affect the verdict or fix. |
| `$pr-review` | [`mattpocock-skills:wayfinder`][mattpocock] | Assesses whether expanding fixes should be split. If explicit invocation is required, you get a prompt to run it. |
| `$pr-review` | [`impeccable`](https://github.com/pbakaus/impeccable#installation) | Optional for UI reviews. |
| `$pr-review`, `$report-issue` | [`humanizer`](https://github.com/blader/humanizer#codex) | Optional for reviewing prose and polishing issue drafts. |
| `$report-issue` | [`i-have-adhd`][adhd] | Optional for concise, numbered reproduction steps. |

If either writing skill is missing, `$report-issue` tells you and continues with the bundled template.

</details>

[next]: plugins/raphael-balet/skills/next-task/SKILL.md
[cleanup]: plugins/raphael-balet/skills/cleanup-mailbox/SKILL.md
[issue]: plugins/raphael-balet/skills/report-issue/SKILL.md
[conflicts]: plugins/raphael-balet/skills/fix-merge-conflicts/SKILL.md
[review]: plugins/raphael-balet/skills/pr-review/SKILL.md
[adhd]: https://github.com/ayghri/i-have-adhd/blob/main/INSTALL.md
[template]: plugins/raphael-balet/skills/report-issue/assets/issue-template.md
[mattpocock]: https://github.com/mattpocock/skills
