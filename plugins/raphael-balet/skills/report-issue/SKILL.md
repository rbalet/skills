---
name: report-issue
description: Reports GitHub issues and asks for confirmation before implementing simple fixes in linked pull requests. Use when asked to report a bug, request a feature, propose a documentation change, or draft or revise an issue.
---

# Report Issue

## Overview

File or reuse the issue, then assess the work needed to resolve it. When the
fix is clear, low risk, and testable, ask the user to confirm the proposed
fix before starting work on a linked pull request.

## When to Use

| Request | Scope |
| --- | --- |
| Draft, revise, or save the text only | Deliver the Markdown without publishing or changing the implementation, even when given an issue URL. |
| File the issue only, or no PR | Stop after finding or filing the issue. |
| Report a problem on GitHub or supply an existing issue to `$report-issue` | Find or file the issue and offer a linked PR if the fix is simple. |

## Process

### 1. Identify the report

Read the supplied notes, conversation, existing draft, and relevant files.
Ask only for missing information that could materially change the report.
Separate observed results from suspected causes. Never invent versions, test
results, successful reproductions, severity, or affected platforms.

For a live report, identify the target repository from the request, issue URL,
or project context. Resolve any ambiguity before publishing. Read the supplied
issue or search for the same behavior and trigger before filing a new one.
Reuse a matching open issue without rewriting it and go to step 3. If a
previous report was closed, check the resolution against the current base.
If already fixed, return the evidence and link. For a confirmed regression,
follow the project's reporting rules and reference the earlier issue.

### 2. Draft the issue when needed

Read the [issue template](assets/issue-template.md) before drafting. Reuse
style guidance already loaded in the session or load it from the active catalog.

| Writing aid | How to apply it |
| --- | --- |
| `i-have-adhd` | Keep steps numbered and actionable. Follow its session-persistence rules. |
| `humanizer` | Preserve facts and use natural prose. Use embedded mode for chat and file mode for Markdown edits. |

If either aid is unavailable, name it in a brief progress update before
drafting. Continue with the template and keep the notice out of the final draft.

Keep separate `# Title` and `# Description` headings. Name the behavior and
trigger in the title. Open the description with what happened or what the
reporter needs and why it matters. Use “I” and “my” unless the user asks for
a team voice.

| Request | Include |
| --- | --- |
| Bug | Minimal setup, numbered steps, and separate expected and actual results. For intermittent failures, state what was observed and which steps remain uncertain. |
| Feature | The use case, current limitation, and desired behavior. |
| Documentation | The relevant page or example, what is unclear or missing, and the requested clarification. |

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

### 3. Deliver the draft or confirm the issue

- **Draft only.** Return just the finished Markdown. For a file request, use
  the named file or the repository’s issue or research-document location.
  Link the saved file and stop.
- **Live report.** Reuse the matching issue or file it once, mapping the title
  and description to GitHub’s separate fields. Verify the repository, number,
  and URL. If filing fails, return the draft and the blocker. Never invent an
  issue number. For an issue-only request, return the URL and stop.

After any uncertain GitHub write, check for the resulting issue, branch, or PR
before retrying. Retry only after confirming it was not created.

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
- [ ] For a live report, the issue URL is verified and the reason for any skipped PR is clear.
- [ ] For any implementation work, the user confirmed the proposed fix and linked PR before work began.
- [ ] A new PR contains only the verified fix and references the correct issue. Any unverified link is disclosed.
