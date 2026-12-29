# GitHub operations

## Before writing

Check how to set and read back the required fields. Reuse valid checks from
the caller for the same repository and session. Prefer the GitHub connector.
For missing fields use a permitted authenticated CLI, API or signed-in browser.
Read access alone cannot prove write permission. Never probe with mutations.

- **Assignment.** Verify requested or agreed logins against assignable users.
  Presenting a topic or writing a report does not establish ownership. Preserve
  existing assignees unless a change is requested. Use a documented triage
  fallback only where it applies and distinguish it from an agreed owner.
- **Type and labels.** Check the destination’s live type catalog and existing
  labels. [Issue types](https://docs.github.com/en/rest/orgs/issue-types)
  use the destination organization’s name or ID for the type. A label or
  title prefix cannot verify the native field. Leave organization settings alone.
- **Links.** Explain related work with full URLs or `owner/repo#number`.
  Set native parent, sub-issue and blocking links only for established
  relationships within scope. Check the direction. Shared words alone
  are insufficient.

If a required field cannot be set and verified, retain the draft or known URL
and identify the missing operation. Report gaps in requested fields.
If an authorized write partially succeeds, reconcile the same record before
retrying. Never recreate it to recover missing metadata.

## GitHub Projects

Use this section only for requested Project work. A local text draft stays
local. Create a Project draft or convert one only on explicit request.

1. Identify the exact Project and view. Resolve ambiguity before writing.
   Inspect filters, existing issues and drafts, field definitions and priority
   options. Compare scope, item IDs and links before creating anything.
   Record current values, including blanks.
2. Link the verified issue once. For a conversion, check repository visibility
   and preserve the draft body, links, assignees and Project fields. Resolve
   any equivalent issue first. Convert the existing item in place and verify
   the resulting issue. For a Project draft alone, verify the item and its
   fields in the view, then stop without creating a repository issue.
3. Apply requested scheduling and priority using the Project’s actual fields
   and repository guidance. Preserve unrelated values and distinguish
   planning targets from confirmed deadlines.
4. Reload the view. Compare the item, visibility, link, dates and priority
   against the intended changes and preserved values. Reconcile any uncertain
   write by item ID. Return the verified link and any remaining gaps.

## Optional read-only verification

Read back saved fields in GitHub or use the [helper](../scripts/verify_issue.py)
with Python 3 and authenticated `gh` from the skill directory.

```sh
python3 scripts/verify_issue.py "$issue_url" --title "$title" --body-file "$body" \
  --type "$native_type" --assignee "$login"
```

Only the GitHub.com issue URL is required. Pass the exact submitted body,
including its final newline. Repeat `--assignee` for each required login.
Use full issue URLs for `--parent`, `--sub-issue`, `--blocks` and `--blocked-by`.
Extra assignees and relationships are allowed. Check labels separately.

For Projects with **Start date**, **End date** and **Priority**, supply all
four options together. Use the Project URL without a view suffix, ISO dates,
the exact priority option and `unset` for an expected blank.

```sh
python3 scripts/verify_issue.py "$issue_url" --project "$project_url" \
  --start-date unset --end-date 2027-01-07 --priority P1
```

Exit 0 verifies the supplied expectations only. Exit 1 reports gaps. Investigate
missing or mismatched values and retry unverified reads before making repairs.
Exit 2 means invalid input. Check other fields and view visibility directly.
