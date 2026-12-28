# raphael-balet

A Codex plugin for Git and GitHub workflows.

## Install in Codex

```sh
codex plugin marketplace add rbalet/skills
codex plugin add raphael-balet@rbalet
```

Start a new Codex chat to use the skills.

| Skill | What it does |
| --- | --- |
| `$fix-merge-conflicts` | Resolve Git conflicts and verify the combined changes. |
| `$report-issue` | Draft a GitHub issue with a title, reproduction steps, and a concrete request. |
| `$pr` | Draft a pull request title and body with evidence and merge risks. |
| `$ready-to-be-merged` | Review a branch or pull request and identify merge blockers. |

Issue drafting can use the separately installed `i-have-adhd` and `humanizer` skills.

Merge reviews use `mattpocock-skills:code-review` and targeted regression tests for logic changes. They can also use `humanizer` for prose, `impeccable` for UI, and `mattpocock-skills:grilling` only for unresolved design decisions.
