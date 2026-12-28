---
name: fix-merge-conflicts
description: Resolves Git conflicts while preserving both sides’ intent and unrelated work. Use when asked to fix merge, rebase, cherry-pick, or stash-apply conflicts in a checkout or pull request.
---

# Fix Merge Conflicts

## Overview

Reconcile the behavior each side needs, then verify it in the combined code.
Limit edits to the conflicts and the integration fixes they require.

## When to Use

- A merge, rebase, cherry-pick, or stash application has unmerged paths.
- The user wants a reported PR conflict reproduced and resolved.
- For a readiness check alone, report the conflict without starting an integration.

## Process

### 1. Identify the operation and protect local work

Read repository instructions. Record the checkout path, branch or detached
HEAD, commit, and operation in progress. Capture the baseline before editing.

```sh
git status
git diff
git diff --cached
git ls-files -u
```

Separate unmerged paths from already staged merge results and unrelated
staged, unstaged, or untracked work. Locate operation metadata through Git,
for example `git rev-parse --git-path MERGE_HEAD` for a merge. Linked worktrees
can have a `.git` file. Identify the actual commits involved. For a rebase,
inspect `git rebase --show-current-patch` when useful.

- **Active operation.** Follow repository worktree rules. A new worktree lacks
  the active sequencer and unmerged index. If isolation is required, retain
  the original operation, inspect its index stages, and transfer only reviewed
  resolutions back after checking for concurrent edits.
- **Reported PR conflict.** If no operation is active, confirm the source,
  destination, and requested operation before starting. Fetch relevant refs
  when needed and available. Reproduce in a task worktree when appropriate.
  Never substitute a rebase for a requested merge.

If there are no conflicts, report that result. Do not start an unrelated
operation or restart an existing one for isolation.

### 2. Read the base and both sides

Read each conflicted file alongside relevant callers, tests, and commit
history. Inspect the available index stages, substituting the actual path.

| Command | Stage | During a rebase |
| --- | --- | --- |
| `git show ':1:path'` | Base | Common starting point for the change |
| `git show ':2:path'` | Ours | Destination plus commits replayed so far |
| `git show ':3:path'` | Theirs | Commit currently being replayed |

Additions and deletions can leave stages absent. Confirm each side’s identity
from the commits before deciding what survives.

### 3. Reconcile the intended behavior

| Conflict | Resolution |
| --- | --- |
| Overlapping edits | Keep compatible changes from both sides, including edits outside the markers. Update callers and tests for renamed symbols or replaced APIs. |
| Rename/delete or modify/delete | Determine the intended final layout and update references to moved or removed files. |
| Binary asset or submodule | Inspect the assets or referenced commits directly and verify the selected result. |
| Lockfile or generated output | Resolve source manifests first. Regenerate with pinned tools, preserving intended versions and avoiding unrelated upgrades. If the generator is unavailable, report the output as unverified. |

If code and history leave incompatible outcomes, ask one focused question
explaining the alternatives and consequences. Continue with independent files.

### 4. Verify and stage the resolution

1. Inspect the surrounding integration. Run required repository checks and
   focused tests for both sides’ behavior. Separate pre-existing failures from
   failures introduced by the resolution.
2. Search resolved paths for conflict markers. Check matches against legitimate
   fixtures and documentation. Run `git diff --check`.
3. Preserve unrelated edits in conflicted files separately. Stage only reviewed
   paths, including intentional deletions, with explicit path arguments.
4. Run `git diff --cached --check`, `git ls-files -u`, `git diff --cached`,
   and `git status`. Compare against the baseline, including generated files,
   deletions, and unrelated edits.

### 5. Finish only the requested operation

- **Resolution only.** Leave the fixes staged and name the pending continuation.
- **Authorized merge, rebase, or cherry-pick.** Continue once verification passes.
  Repeat resolution and checks if the next commit conflicts.
- **Stash application.** There is no `--continue`. Retain the stash until the
  contents are verified and removal is authorized.

Respect prior authorization. Resolving conflicts alone gives no permission to
push, force-push, drop or skip commits, abort, or discard local work.

## Common Rationalizations

| Shortcut | What to check instead |
| --- | --- |
| “Ours is my feature branch.” | During a rebase, inspect stage 3 for the feature commit being replayed. |
| “Both blocks compile together.” | Test that a shared side effect, such as sending a notification, happens only as intended. |
| “The markers are gone.” | A modify/delete conflict can still have unmerged index entries. Check `git ls-files -u`. |

## Red Flags

- A whole-file selection discards changes outside the conflicting lines.
- Regenerating a lockfile upgrades unrelated packages.
- The staged diff includes local edits absent from the intended resolution.

## Verification

- [ ] Before continuing or declaring resolution, `git ls-files -u` returned no entries and both diff checks passed.
- [ ] The staged changes match the intended resolutions and preserve unrelated work.
- [ ] The report names resolved files, behavior choices, checks run, and any failures or gaps.
- [ ] The final status states whether the operation completed, awaits continuation, or still needs a resolution or decision.
