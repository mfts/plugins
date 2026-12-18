---
name: review-security
description: Review a branch, pull request or working tree for security regressions introduced by the diff. Use --fix to apply verified local fixes and re-review.
---

# Security review

Follow the [Codex review workflow](../workflow.md) using the
[security reviewer](../../agents/security-review.md) as the read-only rubric.

Verify the cited lines and the path from input to the affected operation.
Check whether existing controls already protect it. Drop unsubstantiated
findings. Report confirmed findings in a single table ordered by severity,
with columns Severity, Location (file:line), Finding. For a clean review say
`Security review found no issues`. Distinguish an empty diff from a clean one.

With `--fix`, address Critical and High findings and Medium findings with a
clear local remedy. Reuse existing controls and avoid speculative behavior
changes. Report what changed, the checks run and why any findings remain.
