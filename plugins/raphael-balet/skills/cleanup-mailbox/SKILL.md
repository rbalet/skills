---
name: cleanup-mailbox
description: Clean up GitHub notifications in Outlook’s Copilot folder. Move mail to Deleted Items when the user already answered on GitHub or the issue or PR is closed or merged. Use for mailbox cleanup or a preview.
---

# Cleanup Mailbox

## When to use

Use `$cleanup-mailbox` to clean up the signed-in user's Outlook **Copilot**
folder. A preview or a request to inspect mail leaves everything unchanged.
For task recommendations use `$next-task --email`.

## Process

1. Build the [read-only notification list](references/github-notifications.md).
   Finish paging before moving anything. Moving mail changes page offsets.
2. Apply both rules below unless the user requested a narrower cleanup.
   Count each Outlook message once, even when both rules apply.
3. Only move mail when the user requested cleanup or deletion. Use Outlook
   `move_email` with the original message ID and
   `destination_well_known_folder: "deleteditems"`. Never purge, change read
   state, send replies or modify GitHub.

### Closed or merged

Move all matched notifications for a currently closed issue or a closed or
merged PR, including commit and bot updates. A historical closure email
doesn't qualify a reopened item. A merged PR doesn't establish that its
linked issue is closed.

### Answered on GitHub

For an open item, compare each notification with the signed-in user's
subsequent GitHub activity. Inspect issue comments or the PR discussion,
including submitted reviews and inline replies. Match the original event by
comment ID, review thread, commit or content and use GitHub event times
when email delivery was delayed.

Move a message only if the user answered that specific request or reviewed
the notified revision. A later unrelated comment, reaction or prior review
is insufficient. Keep newer questions, unreviewed pushes and anything
ambiguous, even when other mail for the same PR qualifies.

## Verification

- [ ] Only matched messages from the original folder snapshot were targeted.
- [ ] Re-list Copilot after moves and compare IDs with the snapshot. Exclude
      arrivals from cleanup. If a move times out, check its outcome before
      retrying once. Stop on persistent failures and report uncertainty.
- [ ] Report confirmed moves, remaining mail and any access or verification
      gaps. For a preview, report what would move and why.
