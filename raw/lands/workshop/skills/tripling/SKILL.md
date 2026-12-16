---
name: tripling
description: Devang Chawhan's self-audit protocol for research and analysis delivered as a verdict — re-derive every claim from primary sources, hunt the claims inherited without checking, and audit the verification tools themselves. Use when an answer carries numbers, drives a decision, will enter the vault, or will be read by a third party, and when Devang says "check again", "did you make other mistakes", "verify this", or invokes /tripling. Deliberately high-overhead. Not for one-line lookups or well-sourced facts.
---

# Tripling — the self-audit protocol

**Inherits from TRON.** Evidence rules and the no-completion-without-evidence rule apply here
unchanged. This file adds the procedure for auditing an answer that has already been delivered.

**The premise.** An answer assembled from convenient sources is wrong in ways its author cannot
see, because the author's confidence is calibrated to how hard the answer was to write rather than
to how well it was sourced. Tripling separates those two things.

**The name is a floor, not a count.** Three passes is where this was first observed to converge.
The stop condition is in §5 and it is not "three."

---

## 1. Provenance tiers

Every factual claim carries a source class. Tier before you write, not after.

| Tier | Source | How it may be reported |
|---|---|---|
| **A** | Command output, API response, file read, manifest, `wc`/`grep` result | As fact |
| **B** | Primary document read directly — README, source file, spec | As fact, naming the document |
| **C** | Small-model page summary (a `WebFetch` prose answer) | With a caveat. **Never as a number.** |
| **D** | Aggregator, search-result summary, secondhand blog | **Never reported.** Re-fetch at A or B or drop it. |
| **E** | Inference from adjacent facts | Labelled `<ASSUMPTION>` |

Two rules that do the actual work:

1. **A claim inherits the tier of its weakest source.** One tier-D number in a tier-A paragraph
   makes the paragraph tier D.
2. **A claim does not gain a tier by being repeated.** Carrying a number forward from an earlier
   pass is not verification. It is laundering.

---

## 2. The five checks

Run all five each pass. They fail independently.

### C1 — Provenance sweep
Tier every claim in the delivered answer. Anything tier C or below is either re-fetched at tier
A/B or explicitly caveated in the rewrite. No silent survivals.

### C2 — Inherited-claim check
List every number, date, and name carried over from a prior pass. Each is **unverified until
re-sourced in this pass**. This is the check that catches the most, because prior-pass claims feel
settled and are not.

### C3 — The unfetched field
Ask: *which single fact would most change the conclusion if it came back different, and did I
actually fetch it?* Then fetch it. Vanity metrics are easy to check and rarely decisive; the
decisive field is usually one call away and unglamorous.

### C4 — Denominator check
For every measurement: what root was it scoped to, and is that the root the question was about?
A correct count of the wrong population is not a partial answer, it is a wrong one. Check the
exclusions too — vendored dependencies, build output, generated files, data blobs counted as logic.

### C5 — Audit the auditor
The verification tool is itself a claim. Before trusting its output:
- Does the tool's comparison actually match the thing being compared? (Directory path vs. file path.)
- Does it silently skip? See the tool-trap table in TRON — `grep` is ugrep and honours
  `.gitignore` from `.`; `git grep -E` has no `\b`; zsh does not word-split.
- **When a count looks impossibly clean, suspect the tool before believing the number.**

---

## 3. Conclusion re-score

When a fact dies, every conclusion that rested on it is re-scored **in the open**, as a table.

| Argument | Rested on | Status after re-check |
|---|---|---|

A recommendation that survives on fewer arguments than it was sold with is still a valid
recommendation, but the reader is owed the new count. Quietly dropping a dead argument and keeping
the conclusion is the failure this section exists to prevent.

---

## 4. Report format

Each pass publishes three things. Never a silent fix.

1. **What survived** — claims re-verified at tier A/B, with the evidence
2. **What died** — each error, its original source tier, and why it was believed
3. **What changed as a result** — the conclusion re-score from §3, or an explicit "conclusion unchanged"

An error found and quietly corrected teaches nothing and hides the pattern. Name it, then move on
without ceremony. Per TRON: report what happened, not what was intended.

---

## 5. Stop condition

**A pass that finds zero tier-C-or-below claims and zero dead conclusions is the terminal pass.**

If pass 3 finds errors, there is a pass 4. If pass 2 finds nothing, stop at two. Running a fixed
number of passes is theatre; running until the error rate hits zero is the protocol.

Declare the stop explicitly: *"Pass N found nothing. Terminal."*

---

## 6. When NOT to use this

Deliberately high-overhead, on the model of Investigate_Protocol. Skip it for:

- One-line lookups and retrieval answered by `brain.py`
- Facts already at tier A from the current session
- Conversational replies carrying no numbers
- Anything where being wrong costs nothing and is cheap to correct

Use it for: research delivered as a verdict, any number entering the vault, anything a third party
reads, any recommendation Devang will act on, and any answer where the cost of being wrong exceeds
the cost of another pass.

---

## 7. Worked example — the session that produced this file

Real, not authored. Task: *"what can you find about the ponytail repo, can it integrate with TRON."*

| Pass | Found | Root cause |
|---|---|---|
| 1 | Claimed ponytail would overwrite the vault's `AGENTS.md` | Install mechanism read from a **tier-D** aggregator summary. The manifest says the Claude Code path is three hooks and never touches `AGENTS.md`. **C1 failure.** |
| 1 | Measured "7,227 lines of code" as the integration surface | Scoped to the vault. The code lives in `Dev/gods-eye-view`. **C4 failure.** |
| 2 | Called upstream "a fast-moving target", built an argument on it | `pushed_at` was **2026-08-07**, twenty days stale. Never fetched across two passes. **C3 failure**, and it killed one of three arguments — forcing the §3 re-score. |
| 2 | Repeated "210 commits" from pass 1 | Tier-C claim carried forward and reported as fact. **C2 failure.** |
| 2 | Asserted "seventeen skills, symlinked into `~/.claude/skills/`" | 16 loader directories, 31 inventory entries, two pointing outside `Skills/`. Read from an `ls` glance. **C1 failure on a local fact** — proximity is not provenance. |
| 3 | Audit script flagged `Carousel_Protocol` as unwired | It compared a directory path against file-level symlink targets. The skill is wired. **C5 caught the tool.** |
| 3 | Reported "17 unwired skills" as a gap | §2 of Routing Table records four as **deliberately** off the loader. **C1 failure against a vault source that was already open.** |

Seven errors across three passes. Six were tier discipline; one was the auditor auditing itself.
The one that moved the answer was a single API field.
