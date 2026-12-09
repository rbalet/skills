---
name: fix-merge-conflicts
description: Resolve Git merge, rebase, cherry-pick, and stash-apply conflicts while preserving intended changes and unrelated local work. Use when asked to fix conflicts in a checkout or pull request.
---

# Fix Merge Conflicts

Resolve the behavior behind each conflict, then verify the combined result. Keep the change limited to conflict resolution and the integration fixes it requires.

## Establish the operation

- Read applicable repository instructions. Record the checkout path, branch or detached HEAD, commit, operation in progress, and staged, unstaged, and untracked changes before editing. Use `git status`, `git diff`, `git diff --cached`, and `git ls-files -u` to distinguish unresolved paths from already staged merge results and unrelated work.
- Inspect operation metadata through `git rev-parse --git-path`; linked worktrees may have a `.git` file rather than a directory. Identify the actual commits being merged or replayed. During a rebase, inspect `git rebase --show-current-patch` when useful.
- If no operation is active, identify the requested source and destination refs before starting one. Fetch relevant refs when needed and available; do not guess the target branch or replace a merge with a rebase. A conflict report from a pull request may require reproduction in a task worktree.
- Follow the repository's worktree rules. A new worktree does not inherit an unmerged index or an active sequencer. If isolation is required for an existing conflict, retain the original operation, inspect its index stages, resolve in the isolated worktree, and transfer only reviewed resolutions back after checking for concurrent edits. Do not abort or restart the operation merely to create isolation.

Proceed once the conflicting paths, operation, and unrelated work are accounted for. If there are no conflicts, report that result rather than starting an unrelated integration.

## Resolve intent

- Read each conflicted file, the base and both sides, and relevant callers, tests, and commit history. For an unmerged path, `git show ':1:path'`, `git show ':2:path'`, and `git show ':3:path'` expose the available base, ours, and theirs stages. Some stages are absent for additions or deletions.
- During a rebase, **ours** is the rebased destination so far and **theirs** is the commit being replayed. Determine identity from the operation and commit contents before selecting a side; never treat these labels as synonymous with the user's preferred branch.
- Preserve compatible intent from both sides, including nonconflicting changes elsewhere in the file. Resolve obsolete APIs or renamed symbols across affected callers and tests. Do not select a whole file or concatenate both blocks just to remove markers.
- For rename/delete and modify/delete conflicts, follow the intended final file layout and update references. Inspect binary assets and submodule commits explicitly; text markers cannot resolve them.
- Resolve source manifests first, then regenerate lockfiles and generated output with the repository's pinned tools. Preserve intended dependency versions and avoid unrelated upgrades. If the generator is unavailable, report the blocker rather than presenting hand-edited generated output as verified.
- If incompatible behavior remains undecidable after reading the code and history, ask one focused question describing the alternatives and their consequences. Continue resolving independent files while waiting.

## Verify and stage

- Review both the conflicted areas and the surrounding integration. Run the repository's required checks and focused tests for the combined behavior; marker removal alone does not establish correctness. Distinguish pre-existing failures from resolution failures.
- Search resolved paths for leftover conflict markers, checking matches against legitimate fixture or documentation content. Run `git diff --check` and, after staging, `git diff --cached --check`.
- Stage only the resolved paths with explicit path arguments, including intentional deletions. Avoid broad staging commands that capture unrelated work. If a conflicted file contains unrelated local edits, preserve those edits separately before staging the resolution.
- Require empty output from `git ls-files -u` before treating the index as resolved. Review the staged diff and final status against the recorded baseline; account for generated files, deletions, and any unexpected changes.

## Finish the requested operation

Continue an already authorized merge, rebase, or cherry-pick once its checks pass. Repeat resolution and verification if the next replayed commit conflicts. If the request is limited to editing conflicts, leave the reviewed resolutions staged and state the pending continuation. Stash application has no `--continue`; retain the stash until its contents are verified and removal is authorized.

Preserve existing authorization across turns. Conflict resolution alone does not authorize pushing, force-pushing, dropping commits, skipping conflicted commits, aborting the operation, or discarding local work. Avoid destructive recovery commands as shortcuts.

Report the resolved files, meaningful behavior choices, checks run, and whether the operation completed or awaits continuation. State any remaining conflicts, blocked checks, or decision needed from the user.
