---
name: file-pr
description: File a concise, problem-first pull request when the user asks to open, create or file a PR.
---

# File a PR

Identify the intended base and head, including forks and stacked branches.
Check for an existing PR for that pair before filing. Link the existing PR
and update it within scope instead of creating a duplicate. Inspect the full
diff from the merge base and working tree for unrelated changes or missing
work. Commit and publish only the requested work on its topic branch.

Follow the repository template and recent title conventions. Write a title
that describes the outcome and could serve as the commit message. Use numbers
only when measured.

Open with the problem in the user's terms, then explain how the change fixes
it. For example, “New threads ignored the user's worktree preference whenever
a worktree was already open. They now honor that preference every time.”

Include a short verification section with actual checks, reproduction results
or before/after evidence. Identify gaps, including when no tests were kept.
Preserve contributor credit. Where appropriate, end with the public model
and harness names that made the change, including any contributing agents.
Use only verified, shareable names. Check the title, body, quotes and
attachments for secrets or private details.

Use the host's PR tools or authenticated `gh pr create`. Open for review
unless the user or repository calls for a draft. If creation returns an
ambiguous error, check for an existing PR before retrying. Verify the URL,
target and published head and return the link.

If asked to monitor, continue with [babysit-pr](../babysit-pr/SKILL.md).
For requested follow-up comments use [leaving-pr-comments](../leaving-pr-comments/SKILL.md).
