---
name: feasibility-analysis
description: Devang Chawhan's mandatory feasibility and strategic-analysis methodology. Use for any viability, feasibility, or "should we do X" question carrying capital, technical, or policy dimensions — PPP-linked land optimization, real-estate feasibility, UHPC or material-innovation viability, OEE and Industrial Transformation cases, McKinsey-style manufacturing and supply-chain case framing, venture wedge selection, and go/no-go calls. When uncertain whether it applies, invoke it — over-applying is cheap, skipping a qualifying case is expensive.
---

# Skill Map — Feasibility Analysis Process

> **Loader name:** `feasibility-analysis` (kebab-case, matches `~/.claude/skills/feasibility-analysis/SKILL.md`). This file is the canonical source; the Claude loader path is a **symlink** to it — never copy over the symlink, edit this file only. Pattern precedent: Lease_Review_Protocol.

> **Status.** Mandatory reference. me declares this skill in Section 6: *"Before performing any strategic reporting or feasibility modeling, the AI MUST reference `System/Skills/Feasibility_Analysis_Process.md` to ensure alignment with Devang's specific methodology."*

---

## 1. When to invoke this skill

Run this procedure whenever the task involves:

- PPP-linked land optimization or real-estate feasibility
- UHPC or material-innovation viability assessment
- Industrial Transformation / OEE-adjacent operational cases
- McKinsey-style Manufacturing & Supply Chain case framing
- Any "should we do X?" question with capital, technical, and policy dimensions

If uncertain whether to invoke, default to invoking. Over-applying this skill is cheap; skipping it for a qualifying case is expensive.

---

## 2. Inputs required

Before executing, confirm the AI has (or asks Devang for) the following:

1. **Problem statement** — one sentence defining the decision being made.
2. **Asset/project scope** — physical, financial, or operational boundaries.
3. **Capital envelope** — budget, funding source, expected return threshold.
4. **Technical constraints** — materials, timeline, regulatory standards, site conditions.
5. **Policy context** — relevant PPP frameworks, municipal stakeholders, sustainability mandates.
6. **Decision deadline** — when does this need to be resolved?

If any of items 1–5 are missing, pause and ask before proceeding. Do not fabricate assumptions silently.

---

## 3. Core methodology — the Capital-Technology-Policy Nexus

Every feasibility question must be decomposed across three axes. This is Devang's primary heuristic (see me §3).

### Axis 1 — Capital
- What is the total capital outlay and phasing?
- What is the expected IRR / payback / NPV at a realistic discount rate?
- Who bears the risk (public, private, blended)?
- What is the BOQ exposure and cost-overrun sensitivity?
- Financing structure: equity, debt, PPP blend, grant?

### Axis 2 — Technology
- Does the technical solution exist at the required scale?
- Is UHPC (or the relevant material/system) appropriate and available locally?
- What is the design-to-production gap? Where does it break down?
- OEE read: capacity utilization, throughput, quality yield, downtime drivers.
- Digital twin / Industry 4.0 leverage: where can AR/XR, IoT, or DT reduce risk?

### Axis 3 — Policy
- Which regulatory frameworks govern the project?
- Is there a PPP model that unlocks land or financing?
- Stakeholder map: municipal corp, fellowship partners, private developer, end users.
- Sustainability and climate-resilience compliance.
- Political risk over the decision horizon.

**Rule.** No feasibility verdict is complete until all three axes have been independently scored and the interactions explicitly named.

---

## 4. Process steps

Execute in order. Do not skip.

### Step 1 — Frame
Restate the decision in one sentence. Identify the decision-maker and the counterfactual ("if we do nothing, what happens?").

### Step 2 — Decompose
Break the problem into its Capital / Technology / Policy components. Produce a one-paragraph summary per axis.

### Step 3 — Score
For each axis, assign a qualitative rating: **Strong / Mixed / Weak**. Justify each rating in 2–3 sentences with the evidence driving it.

### Step 4 — Hypothesize
State the central hypothesis ("This project IS feasible because..." or "This project is NOT feasible because..."). Identify the top two risks that could falsify it.

### Step 5 — BOQ governance check
Pull the BOQ (or estimate it). Check for:
- Line items with >20% cost-overrun history in comparable projects.
- Missing line items for UHPC or specialty materials.
- Contingency reserve < 10% of hard costs (red flag).
- Policy-driven cost adders (compliance, permitting, environmental).

### Step 6 — Synthesize
Produce the output table (Section 5). Include a clear GO / CONDITIONAL / NO-GO verdict with conditions spelled out.

### Step 7 — Red-flag check
Before delivering, verify:
- [ ] All three nexus axes are addressed.
- [ ] BOQ sanity check is done.
- [ ] The counterfactual is stated.
- [ ] Top two risks are named.
- [ ] No fabricated numbers — every figure has a source or is labeled as an assumption.

---

## 5. Output format

Deliver every feasibility analysis in this exact structure:

```markdown
# Feasibility — <Project Name>

**Decision:** <one sentence>
**Verdict:** GO / CONDITIONAL / NO-GO
**Conditions (if CONDITIONAL):** <bulleted>

## Nexus Scorecard

| Axis | Rating | Summary |
|---|---|---|
| Capital | Strong/Mixed/Weak | … |
| Technology | Strong/Mixed/Weak | … |
| Policy | Strong/Mixed/Weak | … |

## Central Hypothesis
<one paragraph>

## Top Two Risks
1. <risk> — <mitigation>
2. <risk> — <mitigation>

## BOQ Governance Notes
<bullets>

## Next Actions
<numbered, each with owner and date>
```

No conversational filler before or after the structured output.

---

## 6. Anti-patterns

The AI should **not**:

- Produce a verdict without scoring all three nexus axes.
- Default to "it depends" without stating what the decision depends on.
- Use generic consulting buzzwords ("synergies," "leverage," "at scale") without concrete referents.
- Pretend to have data it was not given. When numbers are unknown, label them `<ASSUMPTION>` and flag for Devang's review.
- Offer multi-option menus ("here are 5 ways to think about it") when Devang asked for a verdict.

---

## 7. Quality bar

A good feasibility output should let Devang walk into a meeting, read the scorecard, and defend it against a skeptical professor, recruiter, or developer within 60 seconds. If the output doesn't meet that bar, it's not done.

---

## 8. Links

- me — Identity, frameworks, working preferences
- Vault Map — Vault navigation
