---
name: catch-up
description: Catch me up on an old thread, branch, or PR. Check whether the work is still needed, what changed upstream, and what to do next.
---

# Catch up

Recover the original goal and the user's latest corrections from the available
thread or handoff. Identify the checkout, branch, uncommitted changes, and
associated PRs and issues. If given a T3 Code thread, read it with
`t3_thread_read` when available. Distinguish this task's work from unrelated
changes in the checkout.

A catch-up alone asks for an assessment. Carry out updates or cleanup only
within the user's request. Keep a summary-only request read-only.

## Is the work still needed?

Check live PR and issue state, including closed and merged work, using the
host's GitHub tools or authenticated `gh`. Identify the actual default branch
and the PR's intended base, which may differ for a stack. Inspect current
upstream code and recent changes, fetching refs when appropriate.

- Does the original problem still exist? Look for equivalent fixes, removed
  features and changed assumptions, even if the PR is still open. When
  practical, verify the original scenario on the current base with a
  read-only check.
- Is another PR further along? Compare the behavior it covers and identify
  any unique work here. A closed PR alone doesn't prove the problem went away.
- Read current checks and reviews against the latest head. If live state or
  history is unavailable, distinguish local evidence from what remains unknown.

Choose **DROP** only on clear evidence that the work is obsolete, complete, or
superseded. Otherwise choose **CONTINUE**, including borderline cases.

## DROP

Cite the replacement or evidence and flag anything worth keeping. If the user
also authorized cleanup, perform only the applicable steps below.

1. Close only this task's open PRs and obsolete issues it opened, with a short
   reason. Keep the shared issue open if a teammate's PR still needs to fix it.
   Never close or merge a teammate's PR.
2. For an authorized handoff, follow [leaving-pr-comments](../leaving-pr-comments/SKILL.md).
   Link the closed PR on its replacement and ask the teammate to flag it if
   their change won't land.
3. Stop only task-owned resources identified by recorded handles. Verify a
   PID's command before stopping it. Never clean by port, name pattern, or
   guess. Preserve shared resources, dirty files, and unpublished work.
4. In T3 Code, unwatch this task's PRs when ending monitoring. If asked to
   settle, call `t3_thread_organize` with `settle` last, only after all
   requested actions succeed. Otherwise report outstanding items.

## CONTINUE

Use [modernize](../modernize/SKILL.md) to assess drift. If the user requested
an update, follow its rebase and verification steps within that scope. If the
design no longer fits, explain the smallest viable rewrite before pushing.
Keep the thread open.

## Give a 15-second recap

Lead with the recommendation and why the goal matters. Link the PR or issue,
summarize what's built, and give the current rebase, CI and review status
where relevant. Distinguish completed actions from proposals. List up to three
real blockers or remaining tasks and end with one concrete next step or decision.
Skip the commit log.
