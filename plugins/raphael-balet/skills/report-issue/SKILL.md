---
name: report-issue
description: Drafts or revises GitHub issues from notes, logs, or an existing report. Use when asked to write up a bug, request a feature, or propose a documentation change for maintainers.
---

# Report Issue

## Overview

Give maintainers enough evidence to understand the problem and a concrete
request they can act on. Write from the reporter’s perspective using “I” and
“my” unless the user asks for a team voice.

## When to Use

- Turn observations, logs, or a minimal example into a bug report.
- Describe a use case for a feature or documentation request.
- Revise an existing issue draft in chat or a Markdown file.

Drafting alone does not authorize publishing the issue or changing the implementation.

## Process

### 1. Gather the evidence

Read the supplied notes, conversation, existing draft, and relevant files.
Ask only for missing information that could materially change the report.
Separate observed results from suspected causes. Never invent versions, test
results, successful reproductions, severity, or affected platforms.

Read the [issue template](assets/issue-template.md) before drafting. Reuse
style guidance already loaded in the session or load it from the active catalog.

| Writing aid | How to apply it |
| --- | --- |
| `i-have-adhd` | Keep steps numbered and actionable. Follow its session-persistence rules. |
| `humanizer` | Preserve facts and use natural prose. Use embedded mode for chat and file mode for Markdown edits. |

If either aid is unavailable, name it in a brief progress update before
drafting. Continue with the template and keep the notice out of the final draft.

### 2. Choose the structure

Keep separate `# Title` and `# Description` headings. Name the behavior and
trigger in the title. Open the description with what happened or what the
reporter needs and why it matters.

| Request | Include |
| --- | --- |
| Bug | Minimal setup, numbered steps someone can follow, then separate expected and actual results. |
| Feature | The use case, current limitation, and desired behavior. |
| Documentation | The relevant page or example, what is unclear or missing, and the requested clarification. |

Adapt configuration headings to the subject. Omit empty or irrelevant sections.
Keep every step needed to reproduce a bug, even when that takes more than five.
Never invent steps for a feature or documentation request.

### 3. State the impact and request

Distinguish custom settings from defaults and isolated tests from browser
verification. Include security impact only when supported and relevant.
Separate demonstrated effects from possible exploits.

Describe what any known workaround addresses and what remains unresolved.
End with a concrete request and any limits on verification. Apply the writing
guidance without losing technical detail. Keep headings in sentence case,
paragraphs short, and code fences language-tagged.

### 4. Deliver the draft

Return only the finished Markdown issue in chat, without a preamble, critique,
or closing offer. For a file request, update the named file or use the
repository’s existing issue or research-document location. Link the saved
file in a short handoff.

## Common Rationalizations

| Shortcut | What to do instead |
| --- | --- |
| “The log proves the cause.” | Quote the relevant output and label any untested explanation as a hypothesis. |
| “The template needs a version.” | Omit an unknown version or ask if it changes the reproduction. |
| “Five steps should be enough.” | Keep a sixth step if it triggers the failure. |

## Red Flags

- The title claims a platform-wide failure based on one configuration.
- A proposed workaround is described as tested without supporting evidence.
- A feature request reads like a reproduced defect.

## Verification

- [ ] The title and description stand alone, with a clear request for the maintainer.
- [ ] Steps, expected and actual results, and verification limits match the supplied evidence where applicable.
- [ ] Code, logs, versions, and URLs match their sources.
- [ ] The issue contains no placeholders, drafting notes, HTML comments, or `prettier-ignore` directives.
