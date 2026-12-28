# raphael-balet

A Codex plugin for Git and GitHub workflows.

## Install in Codex

```sh
codex plugin marketplace add rbalet/skills
codex plugin add raphael-balet@rbalet
```

If you use `$pr-review` to review logic or behavior changes, also install [Matt Pocock’s skills](https://github.com/mattpocock/skills). This provides `code-review`, `grilling`, and `wayfinder`.

```sh
codex plugin marketplace add mattpocock/skills
codex plugin add mattpocock-skills@mattpocock
```

Start a new Codex chat after installation.

## Included skills

| Skill | What it does |
| --- | --- |
| [`$fix-merge-conflicts`](plugins/raphael-balet/skills/fix-merge-conflicts/SKILL.md) | Resolve Git conflicts and verify the combined changes. |
| [`$report-issue`](plugins/raphael-balet/skills/report-issue/SKILL.md) | Draft a GitHub issue with a title, reproduction steps, and a concrete request. |
| [`$pr-review`](plugins/raphael-balet/skills/pr-review/SKILL.md) | Review a branch or pull request, run targeted regression tests, and check proposed fixes for side effects before reporting blockers. |

## Skill options

Only `$pr-review` accepts flags. Use these prompts in Codex with a PR URL, or omit the URL if the current branch has exactly one open PR.

| Prompt | What happens |
| --- | --- |
| `$pr-review <PR URL>` | Returns the review in chat unless you explicitly ask to publish it. |
| `$pr-review --comment <PR URL>` | Posts a GitHub review. Requests changes for confirmed blockers, otherwise leaves a comment. |
| `$pr-review --approve <PR URL>` | Includes `--comment` and automatically approves without another prompt when the PR is ready or only required approvals remain. |

With either flag, confirmed blockers trigger **Request changes**. Pending required CI, unresolved threads, or incomplete verification lead to a comment when there’s no confirmed blocker. Neither flag merges the PR.

## External skills

Install external skills separately. `$fix-merge-conflicts` needs none.

| Used by | External skill | When it’s used |
| --- | --- | --- |
| `$pr-review` | [`mattpocock-skills:code-review`][mattpocock] | **Required** for logic or behavior changes. Checks the diff against project standards and the requested behavior. |
| `$pr-review` | [`mattpocock-skills:grilling`][mattpocock] | Only for unresolved design decisions that could change the verdict or fix. |
| `$pr-review` | [`mattpocock-skills:wayfinder`][mattpocock] | When fixes keep expanding, the review assesses whether to split the issue and gives you a prompt to start Wayfinder. |
| `$pr-review` | [`impeccable`](https://github.com/pbakaus/impeccable#installation) | Optional for UI reviews. |
| `$pr-review`, `$report-issue` | [`humanizer`](https://github.com/blader/humanizer#codex) | Optional for reviewing prose and polishing issue drafts. |
| `$report-issue` | [`i-have-adhd`](https://github.com/ayghri/i-have-adhd/blob/main/INSTALL.md) | Optional for concise, numbered reproduction steps. |

If either writing skill is missing, `$report-issue` tells you and continues with the [bundled issue template](plugins/raphael-balet/skills/report-issue/assets/issue-template.md).

[mattpocock]: https://github.com/mattpocock/skills
