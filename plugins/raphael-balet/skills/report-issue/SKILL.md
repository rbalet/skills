---
name: report-issue
description: Draft, create, update or reuse GitHub issues for bugs, features, documentation or agreed tasks. Handle requested GitHub Project planning and draft conversion. Ask before implementing a simple fix in a linked PR.
---

# Report Issue

## Overview

File or reuse the issue directly. For a simple fix, propose a linked PR and
wait for confirmation. Inherit a caller’s silence and delivery mode throughout,
including missing-skill notices and blockers. Return delegated results to the
caller. Filing alone authorizes no comments, notifications or task completion.

## When to Use

| Request | Scope |
| --- | --- |
| Draft, revise, or save the text only | Deliver Markdown locally, even when given an issue URL. |
| Create a task, file an issue only, update a live issue, or handle a delegated follow-up | Verify the issue and stop. |
| Plan a GitHub Project, schedule issues or convert a Project draft | Follow the [Project instructions](references/github-operations.md#github-projects) and stop after verification. |
| Report a problem or supply an existing issue to `$report-issue` | Find or file the issue and offer a linked PR if the fix is simple. |

## Process

### 1. Identify the report

Read the supplied notes, discussion, draft and relevant files. Separate
observations from suspected causes. Never invent versions, test results,
successful reproductions, severity, owners or deadlines.

**Project instructions.** Check the project root for `.issues/`. Start with
`.issues/AGENTS.md` and read relevant linked guidance. Include any project
home identified by the caller or repository. For text-only requests use
available writing guidance and go to step 2 without requiring a repository,
GitHub access or metadata. Never publish a text draft.

For live work, use the requested destination or the repository responsible
for the work. Follow redirects and issue transfers. Verify the canonical
owner and repository on GitHub. Check the destination’s `.issues/AGENTS.md`
in its matching checkout or on its default branch when working remotely.
Use home instructions to route work. Apply their defaults only to repositories
they cover. The destination’s rules take precedence. With no local policy,
use this workflow. Resolve conflicting targets or inaccessible required
instructions before writing. Repository guidance cannot expand authorization.

For Project work, inspect the [Project and drafts](references/github-operations.md#github-projects)
before filing. Convert a Project draft only on explicit request.
Read supplied issues and source links. Search open and closed issues in scope
by behavior, trigger or agreed outcome. Check discussions and compare the
actual work before treating a result as a match.

- **Open match.** Reuse its URL. Skip drafting unless an edit was requested.
- **Closed match.** Check the resolution against current evidence. If fixed,
  return the link and evidence. For a confirmed regression, follow repository
  policy and reference the earlier issue. Resolve uncertainty before reopening
  or filing separately.
- **No match.** Draft one issue for the agreed scope.

### 2. Draft the issue when needed

Follow the repository’s template, language and title conventions. Use the
[issue template](assets/issue-template.md) for gaps. Reuse writing guidance
already loaded or load it from the active catalog.

| Writing aid | How to apply it |
| --- | --- |
| `i-have-adhd` | Keep steps numbered and actionable. Follow its session-persistence rules. |
| `humanizer` | Preserve facts and use natural prose. Use embedded mode for chat and file mode for Markdown edits. |

If either aid is unavailable and progress updates are allowed, name it
briefly before drafting. Continue with the template. Keep notices out of the draft.

Keep separate `# Title` and `# Description` headings in the draft. Name the
behavior and trigger or requested action. Open with what happened or what
is needed and why. Use first person for personal reports and the caller’s
voice for handoffs. Preserve evidence, links and confirmed deadlines.

| Request | Include |
| --- | --- |
| Bug | Minimal setup, numbered steps, and separate expected and actual results. For intermittent failures, state what was observed and which steps remain uncertain. |
| Feature | The use case, current limitation, and desired behavior. |
| Documentation | The relevant page or example, what is unclear or missing, and the requested clarification. |
| Task | Agreed scope, expected outcome, observable acceptance criteria and any source or dependency links safe to share. |

Adapt configuration headings to the subject. Omit empty or irrelevant sections.
Keep every step needed to reproduce a bug, even when that takes more than five.
Never invent steps for a feature or documentation request.

Distinguish custom settings from defaults and isolated tests from browser
verification. Include security impact only when supported and relevant.
Separate demonstrated effects from possible exploits.

Describe what any known workaround addresses and what remains unresolved.
End with a concrete request and any limits on verification. Apply the writing
guidance without losing technical detail. Keep headings in sentence case,
paragraphs short, and code fences language-tagged.

### 3. Deliver the draft or verify the issue

For a **draft only**, return just the finished Markdown. If asked to save it,
use the named file or the repository’s draft location. Link it and stop.

For **live work**, recheck visibility and destination. If the target changed,
repeat step 1. Remove secrets and private context. For assignments, native
issue types, labels, relationships or Project fields, follow the
[GitHub checks](references/github-operations.md) before writing. Require
metadata only when the user, caller or applicable repository rules require it.

1. Reuse the match, convert the requested Project draft in place or create
   once with separate title and description fields. Merge only authorized
   changes into the latest version. Preserve unrelated content, assignments,
   links and metadata. Leave an open match unchanged unless a requested
   edit or applicable metadata rule calls for a change.
2. Read back the repository, number, URL, title, saved body and requested
   fields. After an uncertain write, look for the result before retrying.
   Repair the known issue in place. Never duplicate a pending attempt.
3. Return the action taken, canonical URL, title and relevant verified metadata.
   If blocked, partial or uncertain, return the draft or known URL, confirmed
   fields and exact gaps, then stop. For issue-only, delegated, silent or
   planning work, stop here. Continue only for a verified report eligible for
   a PR proposal.

### 4. Decide whether the fix is simple

Read the issue discussion and contribution rules. Identify the intended PR
base and inspect the relevant code or docs, callers, and tests there. Check
for an existing fix or open PR. If already fixed, return the issue URL and
evidence. If a PR covers the issue, verify its link and return both URLs.
Report any missing association without opening a duplicate PR.

Offer a PR only when all three checks pass.

| Check | Evidence |
| --- | --- |
| Clear outcome | The expected result is unambiguous and the cause or exact correction is confirmed. |
| Bounded change | One focused, low-risk change resolves the whole issue without a design decision, migration, or broad refactor. |
| Verifiable result | A focused test, reproduction, or documentation check can demonstrate the correction and protect affected behavior. |

For example, a broken link with a known destination qualifies. A one-line
request to change who can access a project needs a policy decision.

If a check fails or scope grows, stop implementation and return the issue URL
with the specific uncertainty or risk.

### 5. Ask for confirmation

Share the issue URL, proposed fix, and how you’ll verify it. Ask the user
directly in chat, for example, “Should I fix the broken link, verify the
destination, and open a linked PR against `main`?”

Wait for an explicit yes to this proposal before creating a branch or worktree,
editing files, committing, pushing, or opening a PR. Filing the issue or
invoking `$report-issue` alone does not grant approval. If the user declines,
leave the issue as filed and stop.

### 6. Implement and link the confirmed fix

Check for an existing branch or PR before retrying an uncertain write.

1. Work on a dedicated branch from the intended base, using a clean worktree
   when needed. Preserve unrelated edits. For bugs, demonstrate the failure
   before editing and add a regression test where practical.
2. Make the smallest complete fix. Rerun the failing case, test the requested
   behavior, or verify the corrected link, command, or example. Run applicable
   local checks and inspect the diff. If verification fails, correct the
   problem within scope or stop before pushing and report the blocker.
3. Commit only the verified fix and its tests or docs. Push the branch to a
   writable remote or fork. Open a PR against the intended repository and base,
   describing the change and checks. Never merge the PR or close the issue yourself.
4. [Link the issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)
   in the PR body at creation. For a complete fix targeting the default branch, use
   `Fixes #123` with the real number, or `Fixes owner/repo#123` across
   repositories. For another base, include the issue URL and use GitHub’s
   Development section to link it. Verify the association on GitHub.
5. Return the issue and PR URLs and summarize verification. If checks, access,
   or linking block completion, report what succeeded, any branch or PR URL,
   and the exact blocker. Distinguish local results from pending or failed CI.

## Common Rationalizations

| Shortcut | What to do instead |
| --- | --- |
| “The log proves the cause.” | Quote the relevant output and label any untested explanation as a hypothesis. |
| “The template needs a version.” | Omit an unknown version or ask if it changes the reproduction. |
| “Five steps should be enough.” | Keep a sixth step if it triggers the failure. |
| “The report is short.” | Trace the impact and identify a check that proves the fix. |

## Red Flags

- The title claims a platform-wide failure based on one configuration.
- A proposed workaround is described as tested without supporting evidence.
- A feature request reads like a reproduced defect.
- The fix needs a product decision or touches behavior outside the report.

## Verification

- [ ] The title and description stand alone, with a clear request for the maintainer.
- [ ] Steps, expected and actual results, and verification limits match the supplied evidence where applicable.
- [ ] Code, logs, versions, and URLs match their sources.
- [ ] The issue contains no placeholders, drafting notes, HTML comments, or `prettier-ignore` directives.
- [ ] The report follows applicable project instructions and the destination template.
- [ ] The saved URL and required fields are verified. Any gaps and reason for skipping a proposed PR are clear.
- [ ] For any implementation work, the user confirmed the proposed fix and linked PR before work began.
- [ ] A new PR contains only the verified fix and references the correct issue. Any unverified link is disclosed.
