---
name: modernize
description: Reassess an aging PR or branch against its intended base and rebase it when requested. Use for modernize or bring this PR up to date.
---

# Modernize

## Check intent and drift

Identify the intended base and head repositories and refs, including forks
and stacked branches. Read the goal, reviews and full diff. For an update,
fetch both tips, record the old head SHA and merge base, and check for local
commits missing from the PR or remote work missing locally. Preserve both.
For assessment alone, stop after choosing a disposition.

Inspect changes since divergence, including related merged and open PRs.
Did the problem disappear? Did APIs, types, schemas, ownership boundaries or
paths change? Would landing this restore deliberately removed behavior or create
two competing solutions? A clean rebase alone can't answer these questions.

## Choose a disposition

- **CLOSE** if superseded or obsolete. Show evidence and stop without closing.
- **REWORK** if the goal holds but the design no longer fits. Explain the
  smallest viable rewrite and stop before pushing unless rework was requested.
- **MODERNIZE** if the goal and design fit. Proceed with the requested update.

## Update and verify

1. Work on the task branch. If the checkout is dirty or in use, isolate the
   committed work in a disposable checkout. Leave the user's files and active
   branch untouched. Never rewrite a default or unrelated branch.
2. Rebase onto the fetched base. Preserve newer invariants when resolving
   conflicts. Reassess if a conflict reveals a design change.
3. Inspect `git range-diff <old-merge-base>..<old-head> <new-base>..HEAD` and
   the final diff against the base. Explain dropped or changed patches and run
   focused checks. Stop on unexplained drift or failed verification.
4. Keep local-only updates local. When updating a published PR is authorized,
   target its verified head remote and branch explicitly. For rewritten history
   use `git push --force-with-lease=refs/heads/<branch>:<old-remote-sha> <remote> HEAD:refs/heads/<branch>`.
   If the lease fails, inspect concurrent changes before proceeding. Never
   bypass the lease. Verify the published head and refresh checks.

Report the disposition, PR link when present, meaningful upstream changes,
rebase and push status, checks and remaining gaps. Modernizing alone does
not include merging, closing, retargeting or commenting.
