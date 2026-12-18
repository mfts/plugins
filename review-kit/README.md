# review-kit

Two explicit review commands for Codex and Claude Code. Both hosts use the same reviewer rubrics.

| Codex | Claude Code | Review |
| --- | --- | --- |
| `$review-kit:review-security` | `/review-kit:review-security` | Checks the diff for security regressions and reports verified findings by severity. |
| `$review-kit:thermo-nuclear-code-quality-review` | `/review-kit:thermo-nuclear-code-quality-review` | Reviews maintainability, including branching, file growth and type boundaries. Ends with a verdict and blockers. |

Both skills take the same arguments:

```text
[PR link | PR number | branch | uncommitted] [--base <branch>] [--fix] [extra instructions]
```

- No arguments reviews the current branch against the merge-base with the default branch, including committed, staged, and unstaged changes.
- `uncommitted` reviews only the working tree.
- A PR or branch is reviewed in a matching checkout. The skill preserves local work and asks before stashing.
- `--fix` applies the findings and re-runs the review, up to three rounds, until it is clean. Nothing is committed.

## How a run proceeds

1. The skill tracks target selection, review, verification and reporting.
2. One reviewer per pass gathers its own diff. Claude Code uses the registered agent. Codex passes the [reviewer instructions](agents/) to a read-only delegate when supported. Both can follow the same rubric inline when delegation is unavailable.
3. The parent verifies each finding against the code before reporting it.
4. With `--fix`, the parent applies the fixes, runs relevant checks and repeats the review.

## Install

For a local install, substitute this checkout's absolute path for `mfts/plugins` below.

### Codex

```bash
codex plugin marketplace add mfts/plugins
codex plugin add review-kit@mftstack
```

If you already have the Git marketplace, refresh it with `codex plugin marketplace upgrade mftstack` before adding the plugin. Start a new task, then try `$review-kit:review-security uncommitted` or `$review-kit:thermo-nuclear-code-quality-review --base main`.

### Claude Code

```bash
claude plugin marketplace add mfts/plugins
claude plugin install review-kit@mftstack
```

To make the plugin available in every session of a repository, including remote sessions started from claude.ai, commit this to the repository's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "mftstack": {
      "source": { "source": "github", "repo": "mfts/plugins" }
    }
  },
  "enabledPlugins": {
    "review-kit@mftstack": true
  }
}
```

Restart Claude Code and run `/review-kit:review-security` or `/review-kit:thermo-nuclear-code-quality-review`.

## Origin

Ported from Cursor skills. In Cursor the security skill relied on the built-in `security-review` subagent and the quality skill on a parent that pre-collected the diff. Both hosts now use the same Markdown rubrics to gather and assess the diff.
