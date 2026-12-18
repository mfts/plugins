# mftstack

mfts' plugin marketplace for Claude Code and Codex.

| Plugin | Host | Source | Marketplace |
| --- | --- | --- | --- |
| pstack | Codex | [plugins/pstack](plugins/pstack/) | [.agents/plugins/marketplace.json](.agents/plugins/marketplace.json) |
| pstack | Claude Code | [pstack-claude](pstack-claude/) | [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json) |
| tstack | Codex and Claude Code | [plugins/tstack](plugins/tstack/) | [Codex](.agents/plugins/marketplace.json) · [Claude Code](.claude-plugin/marketplace.json) |
| review-kit | Codex and Claude Code | [review-kit](review-kit/) | [Codex](.agents/plugins/marketplace.json) · [Claude Code](.claude-plugin/marketplace.json) |

pstack is ported from [Lauren Tan's pstack](https://github.com/cursor/plugins/tree/main/pstack). Both ports track upstream **0.15.51** and preserve its MIT license.

review-kit provides security and maintainability reviews with an optional `--fix` loop. See its [README](review-kit/README.md) for commands, arguments and remote-session setup.

## Install

The marketplace ID is `mftstack`. The GitHub source remains `mfts/plugins`. For local testing, replace `mfts/plugins` below with the absolute path to this checkout. Install only the plugins you want.

If you used the previous ID, remove the old marketplace registration, add the source again and reinstall your plugins under `@mftstack`. Update any marketplace keys and plugin IDs in shared settings too.

### Codex

```bash
codex plugin marketplace add mfts/plugins
codex plugin add tstack@mftstack
codex plugin add pstack@mftstack
codex plugin add review-kit@mftstack
```

Start a new task and invoke `$catch-up`, `$setup-pstack`, `$poteto-mode` or `$review-kit:review-security`. Packaging follows the [official OpenAI plugin documentation](https://developers.openai.com/plugins/build/plugins).

### Claude Code

```bash
claude plugin marketplace add mfts/plugins
claude plugin install tstack@mftstack
claude plugin install pstack@mftstack
claude plugin install review-kit@mftstack
```

Restart Claude Code, then invoke `/tstack:catch-up`, `/pstack:setup-pstack`, `/pstack:poteto-mode` or `/review-kit:review-security`.

To update an installed plugin, refresh the marketplace first.

```bash
claude plugin marketplace update mftstack
claude plugin update tstack@mftstack
```

## tstack

This port of [Theo Browne's tstack](https://github.com/t3dotgg/tstack) shares one skill tree across both hosts. It tracks the [recorded upstream commit](plugins/tstack/UPSTREAM.json) and retains the [MIT license](plugins/tstack/LICENSE).

| Skill | When to use it |
| --- | --- |
| [catch-up](plugins/tstack/skills/catch-up/SKILL.md) | Revisit an old thread and decide whether the work still matters. |
| [modernize](plugins/tstack/skills/modernize/SKILL.md) | Check whether a branch still fits the codebase before rebasing. |
| [takeover](plugins/tstack/skills/takeover/SKILL.md) | Finish someone else's work while preserving authorship. |
| [file-pr](plugins/tstack/skills/file-pr/SKILL.md) | Open a PR that explains the problem, fix and verification. |
| [babysit-pr](plugins/tstack/skills/babysit-pr/SKILL.md) | Monitor CI and reviews and address requested findings. |
| [leaving-pr-comments](plugins/tstack/skills/leaving-pr-comments/SKILL.md) | Format GitHub replies with agent attribution. |

A plain `catch-up` recommends **DROP** or **CONTINUE**. Include any actions you want in the request, such as “Catch me up and rebase the branch locally if the fix still fits.” For a recap of the current conversation since your last message, use pstack's `ketchup`.

Live PR checks use the host's GitHub tools or authenticated `gh`. Outside T3 Code, the bundled [pr-wait](plugins/tstack/skills/babysit-pr/scripts/pr-wait) fallback requires authenticated `gh` and Python 3.9+ on Unix. It stores watcher state in `~/.local/state/pr-wait/`.

Validate the shared package after edits.

```bash
claude plugin validate ./plugins/tstack
python3 scripts/validate-tstack.py
```

## Validating review-kit

```bash
claude plugin validate ./review-kit
python3 scripts/validate-review-kit.py
```

## Updating pstack

Both plugin trees are generated. Keep host adaptations in `scripts/pstack/` and the transformation in `scripts/sync-pstack.py`.

```bash
git clone https://github.com/cursor/plugins.git /tmp/cursor-plugins
python3 scripts/sync-pstack.py /tmp/cursor-plugins
python3 scripts/sync-pstack.py /tmp/cursor-plugins --check
python3 scripts/validate-pstack.py
```

The sync script requires a clean upstream pstack tree, records its commit and version in each `UPSTREAM.json`, preserves executable modes, and removes stale generated files. Commit any local work before regenerating; direct edits to generated plugin files will be replaced. Review host-specific changes when upstream adds new APIs. The Codex catalog is maintained separately using the plugin-creator marketplace tools.

The watch-pr helper tests require Bun:

```bash
cd plugins/pstack/skills/poteto-mode/scripts
bun install --frozen-lockfile
bun test watch-pr
bun run typecheck
```

The ports leave out each skill's `scripts/test/` suite and fixtures. Run statechart's tests from the upstream checkout instead; they need Node 22.18 or later, plus TLC and Lean through `mise`:

```bash
cd /tmp/cursor-plugins/pstack/skills/statechart/scripts
npm install --no-save fast-check@4.5.3
npm test
```

See each port's `PLATFORM.md` for runtime dependencies and capabilities requiring additional integrations. Installation creates no live automation or messages.
