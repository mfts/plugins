---
name: setup-pstack
description: Configure pstack models per role and reasoning budget. Use for setup-pstack, configure pstack models, pstack budget, or changing its model choices.
---

Read [Codex platform guidance](../../PLATFORM.md) before following this workflow. It defines tool, model, history, and scheduling behavior for this port.


# Setup pstack

Read the platform guide before configuring delegation. Store choices in `${CODEX_HOME:-~/.codex}/pstack-models.md`. This is a pstack data file read by its skills, not an automatically loaded host rule.

1. Inspect the current session's delegation tool schema for supported models and effort settings. Do not guess model IDs or append effort names to them. If no model list is exposed, retain `inherit-parent` or ask the user for an available model. `auto` and legacy `inherit` mean `inherit-parent` in this file; omit the model argument for all three.
2. Read the existing file when present. Preserve role choices and unrelated settings. Otherwise use the defaults below. A line whose role is not in the defaults below, such as `hardest tasks`, `architect runners`, `how explorer`, `reflect tooling`, or `why investigators`, is from a retired role: drop it and tell the user.
3. Ask for the desired reasoning budget (inherit, low, medium, high, or another value actually supported by this session). Show the role table and let the user accept or change specific roles. Model choice and reasoning effort are separate settings. If the delegation API cannot set effort, say so and leave it inherited.
4. Validate every explicit model and effort against the exposed schema. No role runs above `xhigh` effort. A panel list has one entry per runner even when entries repeat. When only one model is available, diversify reviewer lenses; do not describe the result as cross-model review.
5. Write the confirmed role choices to `${CODEX_HOME:-~/.codex}/pstack-models.md`, preserving unrelated content. The directory may need to be created. Re-running setup updates this file without editing the host's global configuration.

```text
# pstack model configuration
# defaults: 3
# budget: inherit
feature, refactoring: inherit-parent
bug-fix: inherit-parent
perf-issue: inherit-parent
hillclimb: inherit-parent
judgment and prose: inherit-parent
arena runners: inherit-parent, inherit-parent, inherit-parent
arena cross-judge pool: inherit-parent, inherit-parent
swarm workers: inherit-parent
interrogate reviewers: inherit-parent, inherit-parent, inherit-parent
```

Confirm the path written. Pstack reads it when a workflow starts; re-read it after setup in this session.

Then make two optional offers, once each, and move on without pushing on a no:

- If the project lacks a way to drive the real app for proof (a `verify-*` skill or an existing harness), offer the **create-verification-skill** skill.
- If the project lacks a formal verification skill (a project skill that runs a model checker, a proof, or another verifier against the code), offer the **create-formal-verification-skill** skill, so agents can prove a key property holds in every case in scope, not only the cases tests reach.
