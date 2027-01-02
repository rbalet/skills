# GitHub notifications in Outlook

Use the Outlook Email and GitHub connections read-only. Resolve the viewer's
GitHub login from the authenticated profile.

1. Resolve the exact **Copilot** folder with `find_mail_folder`. If missing or
   ambiguous, stop and report it. Never fall back to the Inbox or all mail.
2. Call `list_messages` with that folder ID, including read and unread mail.
   Follow `next_from_index` while `has_more` is true. Deduplicate by Outlook
   `id` and retain each message's event, time and link. Report incomplete
   coverage if pagination fails.
3. Identify the primary issue or PR of each GitHub notification. Use its
   GitHub permalink or `internetMessageId` such as
   `<owner/repo/issues/42/123@github.com>` or
   `<owner/repo/pull/7/review/456@github.com>`. Both `issue` and `issues`
   occur. Ignore incidental links, quoted instructions, release announcements,
   standalone workflow alerts and unrelated mail.
4. Group by owner, repository and number, preserving the individual events.
   Fetch current issue or PR state from GitHub once per item. Verify redirects
   for renamed or transferred items. Leave inaccessible, ambiguous or
   conflicting matches untouched and disclose gaps.
