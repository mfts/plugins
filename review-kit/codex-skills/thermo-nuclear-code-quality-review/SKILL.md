---
name: thermo-nuclear-code-quality-review
description: Run a strict maintainability audit of a branch, pull request or working tree. Review abstractions, branching, type boundaries and file growth. Use --fix for verified refactors and re-review.
---

# Thermo-nuclear code quality review

Follow the [Codex review workflow](../workflow.md) using the
[maintainability reviewer](../../agents/thermo-nuclear-code-quality-review.md)
as the read-only rubric.

Verify each cited line, new branch, existing helper and file-size claim.
Count a missing side of an added or deleted file as zero lines. For a rename,
compare the old path to the new path. Check that each simplification
preserves behavior. Present the
confirmed findings in rubric order with location, problem and remedy.
Retain the verdict and list of blockers. Report an empty diff separately.

With `--fix`, address blockers first. Preserve behavior, remove unnecessary
complexity and reuse existing helpers. If a change fails checks and cannot
be corrected, undo only your own failed edit. Report the changes, checks,
before and after counts for files near 1,000 lines, final verdict and
remaining findings.
