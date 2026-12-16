---
id: agent-skills
order: 1
title: Agent skills for evidence-first work
land: workshop
status: in daily use; published as-is from a personal vault
fields: [AI, SC]
one_line: Twelve SKILL.md procedures I run my agents on, from self-auditing research to tearing down a company from one URL.
open_questions:
  - Which of these would you actually install, and which read as too personal to reuse?
  - Does tripling (re-deriving every claim from primary sources) catch errors your current workflow misses?
  - Where do these conflict with how Claude Code, Cursor or Codex already behave?
dream_it: What procedure do you wish your agent followed that isn't here?
build_it: Install one, run it on a real task, and report what it caught or missed.
break_it: Which rule produces worse work than no rule at all?
looking_for:
  - Run reports from other harnesses
  - Ports to other skill formats
  - Skills of yours that pair with these
not_in_scope: Prompts that only change tone.
updated: 2026-11-17
---

# Agent skills for evidence-first work

These are the procedures my agents follow. Each folder is a `SKILL.md` with `name` and `description` front matter, so Claude Code can load it as a skill. Any other harness can read it as plain instructions.

| Skill | What it makes the agent do |
|---|---|
| [tripling](tripling/SKILL.md) | Re-derive every claim from primary sources, hunt the claims inherited without checking, and audit the verification tools themselves |
| [code-minimalism](code-minimalism/SKILL.md) | Climb a seven-rung ladder (does this need to exist? already here? stdlib?) before writing code. Adapted from ponytail, MIT; see [NOTICE](code-minimalism/NOTICE) |
| [reference-first-build](reference-first-build/SKILL.md) | Build a rendered surface from a reference and two written contracts, closing with an 11-item ship gate |
| [breakdown](breakdown/SKILL.md) | Tear down a company from one URL: marketing surface against shipped product, the production bundle, registry facts, absences as signal |
| [persona-construction](persona-construction/SKILL.md) | Build an AI persona from a character, claim by claim from source material, with a prompt kit and a fallback |
| [systems-thinking](systems-thinking/SKILL.md) | Map the system, the five-layer iceberg, Meadows leverage points, a bias audit |
| [feasibility-analysis](feasibility-analysis/SKILL.md) | Rate capital, technology and policy separately, then how they interact, before any go or no-go |
| [role-switch](role-switch/SKILL.md) | Lock the mode, whether Strategist, Executor or Critic, before a substantive task |
| [investigate-protocol](investigate-protocol/SKILL.md) | Root-cause a stalled problem before proposing fixes |
| [third-party-data](third-party-data/SKILL.md) | Metadata only, never contents, when someone else's files turn up |
| [structural-change](structural-change/SKILL.md) | Sweep every path-keyed surface before moving or renaming anything |
| [archive-triage](archive-triage/SKILL.md) | Build a manifest before any recursive scan of an old drive |

## Install (Claude Code)

```
cp -r lands/workshop/skills/tripling ~/.claude/skills/
```

## Read this first

- **These come from a personal vault.** Some mention files and skills that aren't published, such as **TRON**, my operator register (no completion claim without evidence), or a vault's `System/` folder. Treat those as pointers, not dependencies.
- **They are opinionated on purpose.** Every one of them prefers stopping to guessing.
