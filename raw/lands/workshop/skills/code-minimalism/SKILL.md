---
name: code-minimalism
description: Devang Chawhan's pre-write decision ladder for tasks that produce or modify code — features, refactors, scripts, build tooling, single-file HTML surfaces, plugin and hook work. Use before writing any new function, module, dependency, or abstraction, and before adding a file to a repo. Governs what to reach for first, not how to report. Does NOT apply to prose, vault notes, mail operations, calendar work, or Atlas ingestion.
---

# Code Minimalism — pre-write decision ladder

**Inherits from TRON.** Evidence rules, bulk-operation preconditions, the reconciliation
table, and the ambiguity halt apply here unchanged and **take precedence on conflict**. This file
adds only the ordering question TRON does not answer: not "how much should I write" but "what
should I reach for first."

**Scope gate.** This skill fires on tasks that produce code. It does not fire on prose, vault
notes, mail, calendar, or Atlas work. If the artifact is a Markdown note, this file is the wrong
tool and should not have loaded.

## The ladder

Applies **after** understanding the problem, never instead of it. Read the code and trace the real
flow first. Then stop at the first rung that satisfies the task.

| # | Test | Action |
|---|---|---|
| 1 | Does this need to exist? | No → skip it |
| 2 | Already in this repo? | Reuse it, do not rewrite |
| 3 | Stdlib does it? | Use it |
| 4 | Native platform feature? | Use it |
| 5 | Installed dependency? | Use it |
| 6 | One line? | One line |
| 7 | None of the above | The minimum that works |

## Precedence over rung 1

**TRON's ambiguity halt outranks "skip it."** Where it is unclear whether something needs to
exist, classify the cases, show the split with counts, and get a ruling. Never skip on inference.

This is the one place the upstream ruleset and this vault genuinely disagree. Ponytail resolves
uncertainty by deciding; TRON resolves it by stopping. In a scratch script the difference is
cosmetic. In anything that reaches a third party or touches a fenced folder, the minority case is
where the damage is, and skipping it silently is how it gets there.

## Never on the chopping block

Lazy, not negligent. These are never cut to satisfy a rung:

- Input validation at trust boundaries
- Error handling that prevents data loss
- Security
- Accessibility

## Marking a simplification

Inline `<ASSUMPTION>` naming the limitation and the upgrade path. Existing vault convention —
do not introduce a second marker syntax, and do not import the upstream `ponytail:` comment form.

```js
// <ASSUMPTION> Single-region only. Upgrade path: read region from config
// when a second deployment target exists. Not before.
```

## Bug fixes

Fix the shared function, not each caller. Root cause, not symptom. A per-caller patch that leaves
the shared path wrong is a rung-7 answer to a rung-2 question.

## Non-trivial logic carries a check

Any logic that is not obviously correct on reading ships with at least one minimal runnable check
demonstrating it works. One assertion beats a paragraph claiming it was tested.

## Provenance

Ladder and the lazy-not-negligent carve-out adapted from
[DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) v4.9.0, MIT, last pushed
2026-08-07. **Vendored deliberately, not installed.** Upstream ships as three Claude Code hooks —
`SessionStart`, `SubagentStart`, and an ungated `UserPromptSubmit` — which inject a ruleset into
every turn regardless of whether the task involves code. That architecture cannot tell a refactor
from a mailbox migration. This vault already has scope-gated skill loading, so the ladder is
carried here and fires on relevance instead.

To check whether upstream has moved since vendoring:
`curl -s https://api.github.com/repos/DietrichGebert/ponytail | grep pushed_at`
