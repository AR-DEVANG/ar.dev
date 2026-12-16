---
name: reference-first-build
description: Devang Chawhan's protocol for building, rebuilding, or materially restyling a rendered surface — a site, board, dashboard, scroll-story, or standalone HTML artifact. Gates the build on two authored contract files (PHILOSOPHY, CONTENT) and derives the other two (TOKENS, BUILD_BRIEF) from the reference rather than writing them first, mandates one self-contained HTML file with zero remote requests at runtime, and closes with an 11-item ship gate reported as a table with actual results. NOT for copy edits or data-layer changes to an existing surface — those go through CONTENT.md and a rebuild. Never deploys, publishes, or registers a domain; that stays Devang's action.
---

# Skill Map — Reference-First Build Protocol

> **What this is.** The procedure for building any visual web surface in this vault — portfolio, board, cockpit, one-off study — from a written brief and a live reference, in a single self-contained HTML file, with a verification gate that runs before anything is called done.
>
> **What this is not.** A licence to make things move. Motion policy lives in the target surface's own `PHILOSOPHY.md` and this skill never overrides it. Ported from a craft source (DesignCode 2026 — Three.js Websites with Claude Opus 5); the craft is borrowed, the taste is not.

---

## 1. When to invoke

Trigger when the task is to build, rebuild, or materially restyle a **rendered surface**: a site, a board, a dashboard, a scroll-story, a standalone HTML artifact.

Do **not** trigger for copy edits, content changes, or data-layer work on an existing surface — those go through the surface's `CONTENT.md` and a rebuild, not through this.

If the surface has no `PHILOSOPHY.md` or `CONTENT.md`, **those are the first deliverable and the build
waits.** `TOKENS.md` and `BUILD_BRIEF.md` are produced *during* §3 and their absence is not a blocker — see §2a.

**What has not changed:** building and never documenting is still the failure this protocol exists to
prevent. Derived is not optional. A surface that shipped without a `BUILD_BRIEF.md` cannot be rebuilt by
anyone but the person who built it.

---

## 2. The contract files — two are authored, two are derived

Every surface gets a folder of four contract files. Change the files, not the prompt. **They are not all
written at the same time, and v1.1 of this protocol was wrong to say they were** — see §2a.

| File | Answers | Origin | Gate? |
|---|---|---|---|
| `PHILOSOPHY.md` | What this is allowed to look like, and what is banned | **Authored by Devang, before anything** | 🔒 **Build waits** |
| `CONTENT.md` | Every word on the surface, sourced, non-fabricated | **Authored by Devang, before anything** | 🔒 **Build waits** |
| `TOKENS.md` | Exact values — type scale, colour, spacing, motion timing | **Extracted from the reference**, then reconciled against PHILOSOPHY | Written during §3, not before |
| `BUILD_BRIEF.md` | Structure, motion language, constraints, and the ship gate | **Derived from the reference and the first recreation** — the super prompt | Written during §3, not before |

`BUILD_BRIEF.md` is the port of `kage/PROMPT.md`. It must be portable: someone with the four files and
no chat history can rebuild the surface. **It is an output of the reference pass, not an input to it.**

### 2a. Why this changed — derive the *how*, author the *what* and the *whether*

v1.1 required all four files before any build. The full transcript of the source, retrieved 2026-08-25,
says the opposite in the author's own words:

> *"It used to be that I had to describe, oh, I want this landing page with this serif typography and
> all that stuff. **You don't need to do any of that anymore. That stage comes a little later after the
> mood boarding process.**"* — DesignCode 2026 — Three.js Websites with Claude Opus 5, 16:08

His brief is **derived**, and he has a name for it: *"you turn a video or you turn your URL into a super
prompt... it's going to describe the entire website. And because it's a description, then you can ask
the AI to change the brand."* (32:11)

**The distinction that governs this section: a brief written before the reference is a description; a
brief derived from the reference is a super prompt.** A description is a lossy paraphrase of a look the
author has not yet seen. See A reference held at full fidelity beats a target described in words.

**But only two of the four move.** `PHILOSOPHY.md` is *taste* — deriving it from someone else's site
imports their taste, which is the one thing this protocol says is not borrowed. `CONTENT.md` is *fact* —
Devang's own words, numbers and claims — and deriving those from a reference is fabrication, banned by
writing-rules and by the safety rules outright. **Those two stay authored and stay gates. There is
no version of "derived" that reaches them.**

---

## 3. Reference intake and derivation — the six steps, in order

`PHILOSOPHY.md` and `CONTENT.md` exist before step 1. Nothing else does.

1. **Take a live URL, not a screenshot.** The point of a reference is its *behaviour* — scroll rhythm,
   easing, when things enter, what stays pinned. A still image loses the only part worth studying.
   Video beats stills for the same reason; the source's agent downloads and dissects recordings frame
   by frame rather than reading a summary of them.
2. **Recreate it first, in eight words.** The source's entire opening prompt:
   > *"Recreate this in a single HTML file. Self-verify until it's perfect."*

   Do not describe the target. **The recreation is the mood board**, and it is throwaway.
3. **Extract `TOKENS.md` from what is on screen** — measured type scale, sampled colour, real spacing
   and timing — **not from an adjective.** "Clean, minimal, lots of whitespace" is the failure mode this
   step exists to prevent. Then reconcile every extracted value against `PHILOSOPHY.md`; where they
   conflict, PHILOSOPHY wins and the conflict is recorded, not silently resolved.
4. **Derive `BUILD_BRIEF.md` from the recreation** — structure, motion language, constraints, ship gate.
   This is the super prompt. It should be complete enough that changing one line in it changes the
   surface on the next rebuild.
5. **Name what is borrowed and what is rejected.** One line each, in the brief. A reference copied
   wholesale produces a study, not a surface.
6. **Mold, and keep molding.** *"Your job is to mold it and to only use that as a reference as an
   inspiration, and obviously credit it."* (28:18) The source's own shipped result is **roughly 10%
   like its inspiration** — he took a Japanese scene and made it three-dimensional. **Recognisability
   is the failure condition**, not the finish line.

**Never borrow copy, marks, or imagery.** Structure and motion only. Anything else is someone else's asset.

### 3a. Run the build at high reasoning effort

The source names effort as his single biggest quality lever — *"I'm always using at extra... I tried
using it at medium, it was definitely not as good"* — with the stated mechanism being research time and
patience rather than intelligence. The build filmed on camera runs **past 44 minutes without
finishing.** Budget for that; a build that returns in ninety seconds has not looked at the reference.
See Reasoning Effort as a Design Lever, including what is still unmeasured about the claim.

---

## 4. Build constraints — non-negotiable in this vault

- **One self-contained HTML file.** Inline CSS and JS. No build step, no package manager, no framework.
- **No remote requests at runtime.** No CDN scripts, no remote fonts, no analytics, no trackers. Vendor any library locally. This is not a preference — every surface here is either private, GitHub-Pages-hosted, or shipped to another person's laptop, and a remote font is a request log.
- **Relative paths only.** Everything must work under a repository subpath.
- **System font stack unless `TOKENS.md` says otherwise.** Zero font loading is a feature.
- **Reduced motion is a first-class path**, not a disabled one: `prefers-reduced-motion: reduce` must preserve the complete reading experience.
- **Assets under 1 MB**, per the standing rule on shared repos. Binaries are permanent.

---

## 5. Save what worked as a skill

The compounding move from the source, and the reason this protocol exists at all: **when an effect or a decision works, it gets written down as a reusable unit — not left in an HTML file to be re-derived.**

- Effects, motion patterns, and layout systems go to `System/Skills/Web_Craft/<name>.md` — one file, frontmatter + workflow + the working snippet.
- Anything that turns out to be a *procedure* rather than an effect gets promoted to a full `System/Skills/` protocol and registered in Routing Table §2.
- Precedent for the format if a deeper library is ever wanted: `MengTo/Skills`, MIT, 123 skills, `<category>/<skill-name>/SKILL.md`. Same shape as this folder, so it can be borrowed from without conversion.

**Do not seed this folder with skills that have not actually shipped once.** A library of untested effects is decoration.

---

## 6. Ship gate — run every item, report failures, do not self-award a pass

Ported from `kage/PROMPT.md` and extended for this vault. Nothing is "done" until every line is checked and the result is stated.

| # | Check | Pass condition |
|---|---|---|
| 1 | Desktop render | Renders at ≥1280px with no horizontal scroll |
| 2 | Mobile render | Renders at **390 × 844** with no horizontal scroll and no clipped type |
| 3 | Asset 404s | Every referenced asset returns 200 |
| 4 | Script parse | Every inline script parses; zero syntax errors |
| 5 | Console | Browser console is clean — no errors, no warnings from our own code |
| 6 | Interaction | One complete scroll pass and one full navigation click-through, driven, not assumed |
| 7 | Reduced motion | With `prefers-reduced-motion: reduce`, all content is readable and nothing is hidden |
| 8 | Dark mode | Both schemes rendered and checked, if the surface declares both |
| 9 | Remote requests | **Zero** outbound requests in the network panel |
| 10 | Leak check | No emails, phone numbers, IDs, client material, or personal legal detail in the source — the file is public the moment it deploys |
| 11 | Fact check | Every number and claim traces to `CONTENT.md`, which traces to me. Stale numbers are a failure, not a rounding error |

**Report the gate as a table with actual results.** "Verified" without the table is not verification.

---

## 7. History and publishing

- Every study is a commit. Studies live in their Effort folder; failed studies are kept, not deleted — the diff is the lesson.
- Publishing is Devang's action, always. This protocol builds and verifies; it never deploys, never registers a domain, never pushes to a public remote.
- On deploy: add the surface to the Presence Register per Identity OS — Blueprint, and log it in sync-log.

---

## 8. Anti-patterns

- **Motion that performs instead of confirming.** If an animation would still be there with the content removed, remove the animation.
- **Building a 3D scene on a surface whose brief bans parallax.** The craft belongs on project pieces, not on a business card.
- **Restyling in the prompt.** If the look changed, a contract file changed first. Otherwise the next rebuild silently reverts it.
- **Describing the target instead of holding it.** Writing "warm, editorial, generous whitespace" into a brief before a reference exists is the v1.1 failure. Adjectives are what is left after the reference has been thrown away — extract first, name second.
- **Shipping a study.** The reference recreation is scaffolding. The moment it is recognisable as the reference, it is not finished.
- **Numbers that were true once.** Any figure on a public surface has a verification date or it does not go on the surface.

---

## 9. Version history

**v1.2 — 2026-08-26.** Sequence corrected on Devang's ruling. `TOKENS.md` and `BUILD_BRIEF.md` moved from
pre-build gates to derived artifacts; `PHILOSOPHY.md` and `CONTENT.md` unchanged and still gates. §3
rewritten as six ordered steps, §3a added on reasoning effort, one anti-pattern added.

**Why it took three months to catch:** v1.1 was ported on 2026-08-16 from this video's *description and
chapter list only* — the transcript endpoint returned HTTP 200 with an empty body and the failure was
recorded as "transcripts are unretrievable." A chapter list carries the *what* and not the *when*, and
the sequence was the whole disagreement. Transcript retrieved 2026-08-25; see
YouTube Transcript Retrieval.

**Not applied retroactively.** `Work/Act_4_Consulting_Instruments/AR_DEV_Website/` was built under v1.1 across three sessions on
2026-08-25, with a hand-authored `TOKENS.md` whose type and contrast decisions were made deliberately
and computed (all pairs AA+, `--hair` accepted knowingly). **Re-deriving those tokens now would discard
real work to satisfy a rule written after them.** v1.2 governs the next surface. If AR_DEV_Website is
ever materially restyled, it re-enters at §3.

---

## Links

- DesignCode 2026 — Three.js Websites with Claude Opus 5 — source note; **full transcript held since 2026-08-25**, and §2a is drawn from it
- Reference Fidelity in Design Transfer · Reasoning Effort as a Design Lever · Model Default Aesthetic — the Topics behind v1.2
- A reference held at full fidelity beats a target described in words — the argument §2a rests on
- Website — Status · PHILOSOPHY · TOKENS · CONTENT — first surface governed by this
- Routing Table — registration
- writing-rules — applies to all copy the build touches
