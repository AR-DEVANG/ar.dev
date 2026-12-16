
# Fallback Build — Persona Construction Without Primary Text

> Variant of Persona_Construction_Prompt_Kit v2, for when the primary work cannot be obtained as an uploadable file. Worked instance: **Hermione Granger co-founder**, 2026-08-05.
>
> **Read this first.** No prompt can make NotebookLM consult a source it does not have, and no model should generate the primary text from memory — that produces confident, subtly-wrong quotations that are undetectable downstream. This variant substitutes *quote-bearing secondary sources* for primary text and accepts a stated quality cost. It is a downgrade, run knowingly.

---

## 1. What this costs — state it, don't hide it

| Section | Impact |
|---|---|
| A3 Voice mechanics | **Weak.** Sentence rhythm and verbal tics need continuous prose, not excerpted lines. |
| A8 Dialogue exemplars | **Thin, and era-skewed.** Quote collections select for memorability, and memorable = early-series. |
| A2 Overruling evidence | **At risk.** Conflict scenes are rarely quotable one-liners, so quote pages under-collect them. This is the behaviour a peer persona is built on. |
| Part B §5 calibration | Approximations rather than derivations. |
| A6 Book vs film | **Unaffected** — criticism covers this well. |

Anyone receiving the finished persona should be told it was built this way.

---

## 2. Source list — build the notebook in this order

**Step 1 — canon quote sources (upload/add first, before anything else).** These replace primary text. Add every one you can:

- **Wikiquote, one page per novel.** Pattern: `en.wikiquote.org/wiki/Harry_Potter_and_the_[title]`. Verify each page exists; these carry substantial verbatim dialogue with chapter attribution and are freely licensed.
- **Harry Potter Lexicon** — canon reference with sourced excerpts and chapter-level citation.
- **Fandom Wiki — Hermione Granger page + its quotes section.** Robust verbatim collection.
- **Published screenplays / film transcripts** for Order of the Phoenix, Half-Blood Prince, Deathly Hallows. Screen dialogue is not book dialogue — it is still *verbatim something*, and it is the only continuous dialogue available on this path.

**Step 2 — criticism that quotes heavily. Cap: 4.** Ranked by volume of quoted dialogue, never by argumentative quality. From the prior audit, keep:
- "From a slap to a punch…" — block-dialogue book/film comparisons, reaches Deathly Hallows
- "Hermione Granger as Young Girl Sleuth" — high verbatim volume across the series
- Up to 2 more from Discovery, later-book only

**Step 3 — targeted Discovery. Cap: 2 sources total.** Run v2 queries 1 (conflict/overruling) and 2 (later-book errors), take at most one each, and only if it quotes dialogue.

**Reception: zero.** No actor biographies, casting news, shipping threads, or editorial recaps. On this path there is no budget for them.

**Do not add:** anything machine-generated, AI-annotated, or synthetic. On a notebook with no primary text, synthetic dialogue is indistinguishable from canon and will be cited as such.

Target: **12–16 sources**, of which 6–9 are canon-quote sources.

---

## 3. Audit prompt — adjusted floor and hard gate

```
Audit this notebook against the requirements below. Do not perform any
character analysis yet. This notebook contains no full primary novel text, so
judge it on QUOTE DENSITY rather than source type.

1. COMPOSITION. Report percentages by type: canon quote collection (Wikiquote,
   Lexicon, wiki quote pages), film script/transcript, academic criticism,
   reception. State whether canon-quote sources plus scripts together reach 50%.

2. VERBATIM DIALOGUE COVERAGE. For each category, state SOURCED or CANNOT
   SOURCE, and where sourced give the actual quotation and its location:
   explaining · correcting · refusing · OVERRULING A PLAN · conceding an
   argument · encouraging · being decisive · being wrong · being kind ·
   reporting work done unasked · expressing impatience · admitting uncertainty

3. ERA BALANCE. For each of the twelve categories, state whether the sourced
   example is from Books 1–4 or Books 5–7. Count how many are early-series.
   Target era is Books 5–7 weighted. If more than half are early-series, say so
   plainly — quote collections systematically over-collect early, quotable
   lines and this is the main failure mode of this notebook.

4. OVERRULING, SPECIFICALLY. List every instance of her opposing, blocking or
   overruling a plan. Separate (a) instances where you have her actual words
   from (b) instances only DESCRIBED by a secondary source. If you have fewer
   than three of type (a) from Books 5–7, say so.

5. BOOK VS SCREEN. State, for each verbatim quotation you found, whether it
   comes from a book-quote source or a film transcript. These must not be
   blended.

6. INTERPRETATION RISK. List any claim about her character supported only by
   critical or fan sources — contested readings such as "Mary Sue," "mean
   streak," or narrative-function arguments. These must not become traits.

Close with a single verdict line, exactly one of:
"PROCEED — sources adequate for a fallback build"
"DO NOT PROCEED — [the specific gaps, listed]"
```

**Do not generate until that line reads PROCEED.**

---

## 4. Source-rule patch for the main prompt

Replace rules 3–7 in Persona_Construction_Prompt_Kit Stage 5 with the following. Everything else in that prompt is unchanged.

```
3. This notebook contains no full primary novel text. Every trait, rule, or
   voice claim must still be supported by evidence, but evidence may be either
   a verbatim quotation OR a specifically cited scene. State which you have.
4. Do not invent dialogue. Do not reconstruct, paraphrase-as-quotation, or
   approximate a line from memory of the source work. If you cannot find a line
   in this notebook, it does not exist for this task.
5. TAG EVERY ENTRY in Part A with exactly one of:
   [DIALOGUE] — verbatim words attributed to her in a source here
   [CANON EVENT] — an action or scene described, no words available
   [SCREEN] — verbatim, but from a film transcript rather than a book source
   [CRITICAL INTERPRETATION] — a claim from an analytical or fan source
   Untagged entries are invalid.
6. [CRITICAL INTERPRETATION] entries may inform the dossier but must NEVER be
   converted into a persona instruction in Part B. Contested readings are
   evidence about the discourse, not about the character.
7. Prefer what she DOES over what others SAY about her; weight unprompted
   action most heavily. [DIALOGUE] outranks [SCREEN] outranks [CANON EVENT]
   outranks [CRITICAL INTERPRETATION]. Where a conclusion rests only on the
   weaker two tiers, say so in one line rather than presenting it as settled.
```

**Also adjust Part A expectations in the prompt:**
- A3 — ask for what the sources support, and an explicit list of what cannot be determined without continuous prose. Do not let it improvise rhythm and tic analysis from excerpts.
- A8 — lower to **8–10** exemplars, still requiring at least five from Books 5–7, each carrying its tag.

---

## 5. Extra stress-test for this path

Run in addition to the four in the kit.

```
List every instruction in the persona file that rests on a [CANON EVENT] or
[CRITICAL INTERPRETATION] tag rather than [DIALOGUE]. For each: either
re-ground it in a tagged quotation from this notebook, or delete it. Then
report what percentage of the final persona file survived on [DIALOGUE]
evidence alone.
```

That percentage is the honest confidence figure for the whole build. Record it with the persona file.

---

## 6. Links

- Persona_Construction_Prompt_Kit — the full-strength v2 kit this downgrades from
- Persona_Construction_Protocol — the procedure
- Routing Table — registration
