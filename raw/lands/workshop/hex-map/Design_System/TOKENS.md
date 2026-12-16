---
ai-generated: true
created: 2026-09-29
governs: template.html
protocol: Reference_First_Build_Protocol v1.2, §3 step 3
status: derived. Inherited unchanged from ~/Dev/explorers-map/Design_System/TOKENS.md (PHILOSOPHY C2: "same as Explorer's Map"); departures listed below
---

# Tokens — Cohort Explorer's Map

**Inherited unchanged:** colour (paper, ink, line, edge, accent, fog, both themes), the region tint ramps `--t2* --t3* --ts* --tl*`, depth in form (L1 hatch, L2 light tint, L3 mid tint, L4 mid tint plus a dot), type (system sans and mono, 22/500 titles, mono 10.5/600 micro-labels), 5 px radius, hairline borders, no shadow, chrome positions.

**Region hues:** five in the same blue-to-magenta band, 32° apart: 180 Visual & Media GenAI, 212 LLMs & Agents, 244 Building Software, 276 Product & Venture, 308 Fields.

## Departures

| Token | Explorer's Map | Here | Why |
|---|---|---|---|
| One hex means | a slice of a domain's size | **one member** | PHILOSOPHY §1 |
| Map radius | fixed 13 | smallest N ≥ 12 with 3N(N+1)+1 ≥ 3.2 × hexes + 60, grown until every patch fits with a one-hex fog gap | cohort size is unknown |
| Region angles | 180/112/38/−34/−108 | 162/90/18/−54/−126 (72° apart) | five equal regions, not a lit middle-left |
| Domain seeds | tangent line per region | rows of 2, 3, 4… at 4.8 + 3.6·row hex-widths, ±(16 + 5·row)° | many more domains; members add their own |
| Empty domain | — | 3 dotted hexes in the region hue | "no one yet" |
| You | — | inner ink ring, 2 px | owner cue; the accent stays for search hits |
| Roads | project 6-4 dashed, topic 1-4 dotted | one kind, 6-4 dashed, width 1 + 0.4n (max 4), strongest 12 | PHILOSOPHY §2 |
| Far zoom | meta lines hide at `--inv` > 0.62 | also domain names hide at > 1.6; region labels move over their patches | phone full view |
| Toasts | — | bottom centre chrome card, 3.2 s | save confirmations |
