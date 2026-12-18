---
name: babysit-pr
description: Watch a GitHub pull request through CI and review when asked to monitor or babysit a PR, and address findings within the requested scope.
---

# Babysit PR

Check the live PR, base, current head, checks and unresolved reviews before
waiting. Recheck after each push or wake. Ignore stale failures from older
commits, but verify whether earlier unresolved feedback still applies.
For watch-only requests, report actionable events without changing the PR.

## Reviews and CI

- Verify each finding against the current code and distinguish regressions
  from flaky checks. Follow repository guidance for review bots.
- When fixes are requested, prove each narrow fix before pushing. Stop if the
  remedy would materially expand the PR. For authorized replies follow
  [leaving-pr-comments](../leaving-pr-comments/SKILL.md). Explain rejected
  findings with evidence and respect repository rules on resolving threads.
- Check the actual base for new overlapping changes, conflicts and branch
  protection requirements. If an update is needed and authorized, follow
  [modernize](../modernize/SKILL.md). If superseded, report why and stop.

## Wait for a change

Use one watcher per PR. Prefer the host's PR tools. In T3 Code handle current
issues first, then call `watch_pull_request` and end the turn. Call
`unwatch_pull_request` when done, blocked or handing back.

Outside T3 Code, if no native watcher is available, use
[pr-wait](scripts/pr-wait) from this skill's directory with authenticated
`gh` and Python 3.9+ on Unix. Pass a full URL so discovery doesn't depend on
the plugin checkout.

- `scripts/pr-wait <pr-url> --until green` waits for CI. Use when checks exist.
- `--until ready` also waits for Greptile or Macroscope and unresolved threads
  can block it. Only use where one of those bots reviews the head and CI runs.
- `--until any-change` wakes on a new event, including review activity.
  Use for outstanding reviews when checks are absent or complete.

Exit 0 means the selected condition was met or the PR merged. Exit 1 needs
attention and exit 2 indicates invalid input, an unreadable PR or another
watcher. Inspect the event and live state before deciding what to do. Never
start a second watcher or build a polling loop.

## Finish

Check live mergeability, required approvals, review decisions and required
checks on the latest head, including repository-specific gates the helper
cannot see. Report the PR link, evidence and remaining blockers. Merge only
when explicitly requested and all required gates pass.
