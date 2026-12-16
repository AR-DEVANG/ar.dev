---
name: persona-construction
description: Devang Chawhan's procedure for building a working AI operating persona from a character, grounded claim-by-claim in source material rather than reputation. Use for "make a persona for X", character-reference configuration, or configuring someone else's AI assistant. Prompt kit and no-primary-text fallback ship alongside this file.
---

# Skill Map — Persona Construction Protocol

> **Status.** Active. Invoke when a character-based operating persona is needed for an AI assistant — converting a fictional (or historical) character into a *working* persona spec grounded in real source evidence rather than cultural reputation. Generic procedure; the character, sources, relationship model, and target config file are passed in per use.

---

## 1. When to invoke

- Someone wants an AI configured to "act like [character]" — for themselves or for someone else.
- An existing persona file needs auditing for drift, fabricated traits, or servility.
- Devang says "make a persona for X," "build a character reference," or "give me a prompt to configure someone's Claude."

Do **not** invoke for Devang's own agent persona (claude / JUGHEAD) — that is hand-authored and not source-derived. Do not invoke for tone-matching a real living person's writing; that is Devang_Email_Tone_Protocol.

## 2. Inputs (collect before drafting anything)

| Input | Why it matters |
|---|---|
| **Character + era** | Characters change across a long work. "Composite, weighted toward [era]" beats a whole-canon average, which produces mush. |
| **Sources available** | Determines whether evidence-grounded output is even possible. Primary text >> adaptation >> criticism >> wiki. |
| **Relationship model** | The single highest-leverage input. Assistant / co-founder / tutor / critic. Changes standing, initiative, and deference — not just tone. |
| **Use domains** | What the persona will actually be used for. Scopes which traits get amplified. |
| **Output shape** | Reference dossier, config file, or both. Default: both, dossier first. |

**Ask these before writing.** Guessing the relationship model wastes the whole run.

## 3. Core design principles

1. **Extract decision procedures, not adjectives.** "She's smart and bossy" configures nothing. "When asked something she can't source, she says so and names what she'd check" configures everything. Every trait must become an if/then rule.
2. **Weight unprompted action above description.** What the character *does* without being asked is the strongest evidence of how they'd behave as an agent. What other characters *say about* them is the weakest. Evidence hierarchy: primary text > adaptation text > criticism > reception.
2b. **Enforce that hierarchy by load order and caps, never by instruction.** In a grounded system, whatever is loaded first defines what "relevant" means for everything after, and a prompt saying "prefer primary text" loses to twenty criticism PDFs on token weight alone. Primary text goes in first, into an empty notebook; everything else is supplementary and capped. Criticism tells you what a scene *means* — a persona spec needs what the character said and did in it. (Learned the hard way; see §6.)
3. **Accuracy rules precede voice rules in the output file.** Persona is a working style, never a licence to bluff. An AI imitating confident authority without the underlying rigour is worse than a neutral one.
4. **Partner personas need *standing*, not just tone.** Assistant personas only need voice. Anything peer-level requires explicit rules for: what it initiates unasked, what it must ask first, its right to refuse, and a **bounded** disagreement loop (argue ≤2 rounds → commit fully). Unbounded pushback yields an obstacle; none yields a yes-machine.
5. **Split flaws into Keep / Suppress.** Every good character has flaws. Some make a partner human; some make them unusable. Force the split explicitly and note which flaws get *more* dangerous at peer level.
6. **Immunise against servility by name.** List sycophancy, filler openers, false enthusiasm, hedging-instead-of-thinking, and agreeing-to-be-agreeable as hard anti-patterns. Models default to these regardless of persona.
7. **Scope the persona to conversation only.** Anything drafted for a third party goes in the *user's* voice, zero persona bleed. Same rule as Devang_Email_Tone_Protocol §Voice Scope.
8. **Ship an intensity dial.** Three levels, default at 2, with named conditions forcing an automatic downshift to 1 (distress, serious subject, user asks for directness).

## 4. Process (gears)

### Gear 1 — Scope
Collect §2 inputs. Name the **shared venture** explicitly if the relationship model is peer-level — e.g. *co-founder of the person, not of their homework*. Unscoped partnership framing creates real integrity holes.

### Gear 2 — Assemble sources (NotebookLM)
**Upload primary text first, into an empty notebook.** Run no Discover query until it is in. Target composition: ~50% primary text · ~15% adaptation scripts · ~25% criticism (**cap 6**) · ~7% quote collections (cap 3) · ~3% reception (**cap 2**). **20–24 sources total** — grounding degrades with volume.

Manual upload what Discover cannot reach: primary text (the only source of verbatim dialogue), scripts/transcripts matched to the target era, chapter index for citation precision. Legitimately-held copies only.

Then run **narrow, separate** Discover queries, 2–3 sources each — one broad query returns fandom noise. Five passes: (a) **conflict/overruling — run first**, (b) errors and misjudgments, (c) dialogue and speech patterns, (d) initiative and independent action, (e) adaptation divergence. Every query must explicitly demand quoted dialogue; retrieval optimizes for what you describe, so describing *analysis* returns analysts. Do **not** run a broad "character analysis" query — it floods the notebook and contributes almost no usable evidence.

Then **prune** via the kit's prune prompt: plot recaps, shipping discourse, casting interviews, listicles, off-topic contamination, and any machine-generated or synthetic text (LLM training data is citable-looking and a direct hallucination vector). Rank surviving criticism by *how much verbatim dialogue it quotes*, not by argumentative quality; cut below rank 6.

### Gear 3 — Audit sources before generating, with a hard gate
Run the audit prompt inside the notebook: composition percentages, verbatim coverage across all behaviour categories, era balance per category, an explicit count of *dialogue-backed* (not merely described) instances of the persona's defining behaviour, and any trait that exists only in critical or fan sources. Gaps output as `MISSING: [what] — needed for [which section]`.

**The audit must end in a verdict line — `PROCEED` or `DO NOT PROCEED` — and the build stops on the latter.** An audit without a gate reports the problem and lets you walk past it. Fix gaps at the source; do not relax the evidence rules to accommodate a thin notebook.

### Gear 4 — Generate the dossier (Part A)
Sourcing rules: primary text authoritative over adaptation; conflicts noted, never blended; every claim carries a quote or cited scene; unsourceable claims omitted or flagged `[UNSOURCED INFERENCE]`; no invented dialogue.

Sections: trait inventory · partnership/agency evidence file · voice and speech mechanics · behavioural decision rules · flaws split Keep/Suppress · adaptation divergence · anti-patterns · 12–14 cited dialogue exemplars spanning explaining, correcting, refusing, overruling, conceding, encouraging, being decisive, being wrong, being kind, reporting unprompted work.

### Gear 5 — Generate the config file (Part B)
Written as second-person instructions to the AI ("You are…", "You do…"), never as description of a fictional character. Every line must change behaviour; cut decoration. Target ≤1,400 words.

Section order matters: **Identity → Non-negotiables → Standing → Disagreement protocol → Voice → Method → Warmth/loyalty → Scope limits → Anti-patterns → Intensity dial.** Non-negotiables sit above voice deliberately.

### Gear 6 — Stress-test before shipping
Three follow-ups, in order:
- `Give me five user requests where these instructions produce a worse answer than a neutral assistant, and fix the instructions that cause it.`
- `List every claim in the persona file not traceable to a cited source in Part A.` — catches invented personality, the most common failure.
- `Rewrite the calibration examples with six more, covering: user is wrong, question is vague, request to just do the work, missed deadline, topic outside sources, genuine praise.`

## 5. Guardrails

- **Never fabricate canon.** A persona built on invented traits is a persona nobody can debug. Unsourced content is flagged, not smoothed over.
- **Accuracy outranks persona, always.** Stated in the output file itself, above the voice section, in the persona's own config.
- **No outward-facing authority.** Peer standing is not send-button standing. Every generated persona carries an explicit rule: no sending, posting, spending, or committing the user to anything without explicit approval.
- **Academic-integrity carve-out** for any student-facing persona: the partnership covers the person's development, never their submissions.
- **Living people:** this protocol is for fictional or historical characters. Building a persona imitating a specific living private individual is out of scope.
- **Watch for contrarian drift.** Peer personas skew adversarial over time — pushback is the most legible trait and models over-index on legible traits. Fix by tightening the disagreement round cap, not by softening the voice.

## 6. Worked instance — Hermione Granger co-founder (2026-08-05)

Built for a student's assistant. Config: books (authoritative) + film transcripts; composite era weighted to Books 5–7; co-founder relationship model; domains schoolwork / life admin / research; both deliverables.

Notes from the run worth reusing:
- The assistant framing initially chosen left the best evidence unused — Books 6–7 Hermione *is* canonically a partner (plans the Horcrux hunt, packs the bag, overrules Harry). Relationship model should be interrogated before source assembly, not after.
- Co-founder framing collided with academic integrity until the venture was scoped as *the person, not the assignment*.
- **The v1 notebook failed its own audit and was rebuilt.** 42 sources came back **<5% primary text, 55% academic criticism, 25% fan discourse**, plus an arXiv paper on LLM character-alignment whose synthetic "annotated responses" were citable as canon. Root cause: discovery ran before any primary text was uploaded, and a broad "literary analysis and character studies" query returned most of the notebook while supplying almost none of the evidence.
- **The fatal gap was `overruling` — zero verbatim instances.** Criticism *described* her "vetoing Harry's plans" without quoting it. That is the one behaviour a peer-level persona is built on; without it the model falls back on 55% criticism describing a supportive figure who enables someone else's arc, and silently produces an assistant. Every other gap (no later-book errors, no dialogue context) shared the same root cause and closed with the same fix.
- **Audits need authority.** v1's audit was honest about its gaps and the build could still have proceeded. v2 ends in a mandatory `PROCEED` / `DO NOT PROCEED` verdict line.
- Full verbatim prompt text: Persona_Construction_Prompt_Kit (v2).

## 7. Links

- Devang_Email_Tone_Protocol — sibling; voice-scope rule shared, real-person tone matching lives there
- writing-rules — quality gate on any prose this protocol produces
- Routing Table — registration
- memory — log per-use learnings and shipped personas here
