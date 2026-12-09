---
name: report-issue
description: Draft or revise a GitHub issue with a separate title and description, reproducible steps, expected and actual behavior, and a clear request. Use for /report-issue, issue drafts, bug reports, feature requests, or turning findings into a maintainer-ready issue.
---

# Report issue

Create a self-contained issue a maintainer can understand and act on. Write from the
reporter's perspective using "I" and "my", unless the user explicitly requests a team voice.

## Load before drafting

Resolve the following style skills from the active skill catalog. Reuse guidance
already loaded in this conversation.

- Read `i-have-adhd` for concise, actionable writing and numbered steps.
  Follow its session-persistence rules.
- Read `humanizer` for natural prose and factual fidelity. Use embedded mode for
  chat output and file mode for Markdown edits.
- Read [the issue template](assets/issue-template.md) for the approved structure.

If a style skill is unavailable, briefly report that limitation and continue
with the issue template.

## Workflow

1. Gather the supplied notes, existing draft, and relevant evidence. Reuse facts already
   established in the conversation. Inspect referenced local files when needed; ask only
   for missing information that would materially change the report.
2. Write a specific title naming the behavior and triggering condition. Keep the separate
   `# Title` and `# Description` headings. Open the description with the observed problem
   or requested improvement and enough context to understand it.
3. Fill the template with supported facts. Keep reproduction steps executable and
   numbered. State expected and actual behavior separately. Adapt configuration headings
   to the subject, and omit irrelevant or empty sections. For feature or documentation
   requests, describe the use case and desired change without inventing reproduction steps.
4. Apply the two style skills without discarding the issue structure or technical detail.
   Keep paragraphs short, headings in sentence case, and lists small where practical.
   Preserve every step needed to reproduce the issue even when that takes more than five.
   Finish the draft with a concrete request to the maintainer and any verification limits.
5. Check the final text against the evidence, then return or save only the finished issue.
   Remove template placeholders, drafting notes, HTML comments, and `prettier-ignore`
   directives. Use language-tagged code fences and preserve code, logs, versions, and URLs
   accurately. Do not add a preamble, critique, or closing offer to the issue itself.

## Evidence and scope

Distinguish observed results from suspected causes. Never invent versions, test results,
reproduction success, severity, or affected platforms. Keep meaningful uncertainty visible.

Include security impact only when relevant and supported. Separate custom configuration
from library defaults, isolated tests from browser verification, and a demonstrated effect
from a possible exploit. Describe what a workaround addresses and what remains unverified.

Drafting an issue does not authorize publishing it or changing the implementation. When
asked for a Markdown file, update the named file or use the repository's existing issue or
research-document location. Link the saved file in a short handoff. Otherwise return the
issue as Markdown in the conversation.
