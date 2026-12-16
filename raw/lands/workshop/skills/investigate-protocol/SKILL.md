---
name: investigate-protocol
description: Devang Chawhan's root-cause procedure for problems whose cause is genuinely unclear — a blocker stalled past five days, two constraints that cannot both be true, a hypothesis that fails first pushback, or "why isn't X working" and "what's the actual problem here". Generates three competing hypotheses and tests them against evidence rather than collapsing early. Deliberately high-overhead: do NOT use for well-understood problems with known solutions. Invoked as a sub-step from sprint-protocol Gear 3/4 and from retro-protocol's stale-blocker flag.
---

# Skill Map — Investigate Protocol

> **Status.** Invoke when a problem resists an obvious solution — a stalled Effort, a feasibility gap that doesn't close, a strategic assumption that won't hold, or a blocker whose root cause is unclear. This is the knowledge-work equivalent of gstack's `/investigate` — systematic root-cause analysis, not surface-level troubleshooting.

---

## 1. When to invoke this skill

- A blocker has been active for > 5 days with no resolution
- A feasibility case reaches an internal contradiction (two constraints that can't both be true)
- Devang asks "why isn't X working?" or "what's the actual problem here?"
- A McKinsey case drill produces a hypothesis that doesn't survive first-level pushback
- A Trailr product decision is stuck because the underlying assumption is unclear

Do **not** invoke for well-understood problems with known solutions. This skill has overhead — use it only when the root cause is genuinely unclear.

---

## 2. The five-step investigation loop

### Step 1 — State the symptom precisely

One sentence. Not the diagnosis — the observable symptom.

Bad: "The Trailr co-founder search isn't working."
Good: "Three outreach messages to technical candidates in the past two weeks produced zero responses."

The more specific the symptom, the faster the investigation converges.

### Step 2 — Generate three hypotheses

Do not collapse to one hypothesis early — that is the primary failure mode of rushed analysis. Generate exactly three, covering different causal levels:

| Level | Focus | Example |
|---|---|---|
| **Surface** | The immediate, visible cause | Wrong outreach channel |
| **Structural** | A systemic constraint causing the symptom | The value proposition isn't legible to engineers |
| **Assumption** | A belief Devang holds that may be false | Assumes the target profile is active on LinkedIn |

Label each: `H1 (surface)`, `H2 (structural)`, `H3 (assumption)`.

### Step 3 — Test each hypothesis against evidence

For each hypothesis, apply the following test:

1. What evidence would confirm this hypothesis?
2. What evidence exists right now (in the vault, in data, in observable fact)?
3. Does the evidence confirm, refute, or remain silent on the hypothesis?

Do not fabricate evidence. If evidence is missing, flag it as `<ASSUMPTION: [basis]>` and note what data would resolve it.

### Step 4 — Identify the root cause

The root cause is the deepest hypothesis that survives evidence testing. Characteristics of a true root cause:

- Fixing it would prevent the symptom from recurring, not just resolve the current instance
- It is actionable — something can be done about it
- It is specific enough to generate a concrete intervention

State the root cause as: `Root cause: [specific, falsifiable claim].`

### Step 5 — Rank interventions by effort × impact

Propose 2–3 interventions. For each:

| Intervention | Effort (S/M/L) | Impact (Low/Med/High) | Reversible? |
|---|---|---|---|
| [Action] | S/M/L | Low/Med/High | Yes/No |

Default recommendation: highest-impact, lowest-effort, reversible action first. Irreversible actions (architecture changes, major pivots, resource commitments) require explicit confirmation before proceeding.

---

## 3. Domain-specific investigation patterns

### McKinsey case prep — hypothesis stuck

Common root causes: the case framework is misspecified (wrong issue tree), the quantitative anchor is missing, or the synthesis step is being skipped (jumping from data to recommendation without a "so what").

Probe: "What is the one number that, if you knew it, would resolve the case?" If Devang can't answer that, the issue tree is wrong.

### Trailr product/venture

Common root causes: value proposition is architecture-driven (what we can build) rather than user-driven (what breaks for them without this), or co-founder search is targeting the wrong profile.

Probe: "If a technical co-founder said no to this, what would their objection be?" Work backwards from the objection.

### Materials research (UHPC)

Common root causes: design-to-production gap (the specification exists but manufacturing capability doesn't), standards mismatch (DIN vs. ACI creates a compliance gap), or missing performance data for the specific application context.

Probe: "Which variable in this system is most sensitive to a 10% change in input?" If unknown, that's the investigation target. See German_Manufacturing_Standards_Protocol for standards benchmarking.

### Feasibility analysis

Common root causes: capital-technology-policy misalignment (one axis is solved but the others aren't), or the BOQ contains an undercosted assumption that cascades. See Feasibility_Analysis_Process — run it in parallel with this investigation.

---

## 4. Output format

```
Investigation Brief — [Problem title] — [Date]

Symptom: ___

H1 (surface): ___
  Evidence: ___
  Status: Confirmed / Refuted / Inconclusive

H2 (structural): ___
  Evidence: ___
  Status: Confirmed / Refuted / Inconclusive

H3 (assumption): ___
  Evidence: ___
  Status: Confirmed / Refuted / Inconclusive

Root cause: ___

Interventions:
1. [Action] — Effort: S/M/L — Impact: Low/Med/High — Reversible: Y/N
2. ___
3. ___

Recommended: #___
```

---

## 5. Links

- Sprint_Protocol — Investigation output becomes a Gear 2 (Plan) input
- Retro_Protocol — Stale blockers surfaced in retro trigger this skill
- Feasibility_Analysis_Process — Run in parallel for capital-technology-policy investigations
- German_Manufacturing_Standards_Protocol — For UHPC / Industrie 4.0 investigations
