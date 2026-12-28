# Raphaël Balet’s Agent Skills

**Three Git and GitHub workflows for Codex.**

Turn notes into a GitHub issue, resolve conflicts without losing local edits, or check whether a pull request is ready to merge.

```text
        REPORT                  RESOLVE                 REVIEW
  ┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
  │  Notes + logs   │     │   Both sides    │     │  Diff + tests   │
  │        ↓        │     │        ↓        │     │        ↓        │
  │   Issue draft   │     │   Staged fix    │     │  Merge verdict  │
  └─────────────────┘     └─────────────────┘     └─────────────────┘
     $report-issue       $fix-merge-conflicts         $pr-review
```

## Choose a skill

| What you need | Skill | Example prompt |
| --- | --- | --- |
| Write up a bug or feature request | [`$report-issue`][issue] | `$report-issue Draft a bug report from the steps and logs above.` |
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

Start a new Codex chat after installation.

## PR review options

**`$pr-review` returns its verdict in chat by default.** To publish a GitHub review, use `--comment`, `--approve`, or explicitly ask to post it. You can omit the URL when the current branch has exactly one open PR.

```text
$pr-review <PR URL>
$pr-review --fix <PR URL>
$pr-review --comment <PR URL>
$pr-review --approve <PR URL>
```

`--fix` applies local fixes for confirmed blockers and reruns the relevant checks and regression tests. It leaves the working tree unchanged if there are no blockers. Committing, pushing, and merging each require separate authorization.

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

- [**Report Issue**][issue] uses the [issue template][template] to separate observations from suspected causes. You get a Markdown draft to review before publishing.
- [**Fix Merge Conflicts**][conflicts] compares the base and both changes, checks the combined behavior, and stages only the resolutions. Continuing the Git operation depends on what you requested.
- [**PR Review**][review] checks the diff, tests proposed fixes for regressions, and distinguishes code readiness from GitHub merge requirements.

<details>
<summary><strong>External skills and when they apply</strong></summary>

`$fix-merge-conflicts` runs on its own.

| Used by | External skill | When it applies |
| --- | --- | --- |
| `$pr-review` | [`mattpocock-skills:code-review`][mattpocock] | **Required** for logic or behavior changes. Checks project standards and requested behavior independently. |
| `$pr-review` | [`mattpocock-skills:grilling`][mattpocock] | Only for unresolved design decisions that could affect the verdict or fix. |
| `$pr-review` | [`mattpocock-skills:wayfinder`][mattpocock] | Assesses whether expanding fixes should be split. If explicit invocation is required, you get a prompt to run it. |
| `$pr-review` | [`impeccable`](https://github.com/pbakaus/impeccable#installation) | Optional for UI reviews. |
| `$pr-review`, `$report-issue` | [`humanizer`](https://github.com/blader/humanizer#codex) | Optional for reviewing prose and polishing issue drafts. |
| `$report-issue` | [`i-have-adhd`](https://github.com/ayghri/i-have-adhd/blob/main/INSTALL.md) | Optional for concise, numbered reproduction steps. |

If either writing skill is missing, `$report-issue` tells you and continues with the bundled template.

</details>

[issue]: plugins/raphael-balet/skills/report-issue/SKILL.md
[conflicts]: plugins/raphael-balet/skills/fix-merge-conflicts/SKILL.md
[review]: plugins/raphael-balet/skills/pr-review/SKILL.md
[template]: plugins/raphael-balet/skills/report-issue/assets/issue-template.md
[mattpocock]: https://github.com/mattpocock/skills
