---
AUTHOR: TRON
ai-generated: true
date: 2026-12-16
status: DRAFT for Devang's approval before deploy. Supersedes the 2026-09-13 record, which is kept in ~/Dev/restore-points/2026-12-16-redesign/Design_System/CONTENT.md.
---
# Public content contract, v2

**The brain is the content record.** Every word about the work on the page, in `/ai/` and in the `llms` files comes from the files in `wiki/`. Edit a wiki page and run `python3 build.py`; never edit `site/` by hand. This file holds only what the brain does not: the page's fixed strings, where each wiki page's facts come from, and the rules.

## Rules

1. **No people other than Devang.** No names, initials, handles or "for / with X" lines. Cited public authors in a source list and public company names may stay.
2. **No private block-list terms.** `python3 tools/leak_scan.py` must report 0 hits before any push. The list lives outside the repo.
3. **One exception, ruled by Devang on 2026-12-16:** the contact address `devangchawhan2@gmail.com` is published, and the scanner allows that exact string.
4. **No patent-hold mechanisms** (tracker P-01 to P-09).
5. **Every number has a source** (below) and a date in its wiki page's `updated` field.
6. **Generated imagery is labelled where it appears** (`image_note`).

## Fixed strings on the human page (`src/page.html`)

| String | Source |
|---|---|
| Devang Chawhan | 2026-09-13 approved copy, "A work in progress" removed on Devang's instruction 2026-12-16 |
| Building for life beyond the screen. | 2026-09-13 approved copy |
| I explore how places, materials, and intelligent tools can make everyday life better. | 2026-09-13 approved copy |
| Six fields · Or choose a region of the ground. | New UI strings, 2026-12-16 draft |
| Hi, I’m Devang. / Architectural roots. An open horizon. / the three About paragraphs | 2026-09-13 approved copy |
| Let’s talk (mailto, address not shown) · LinkedIn · GitHub | Devang's instruction, 2026-12-16 |
| Devang Chawhan · 2026 · Original work, evolving ideas. AI interpretations are labeled. | 2026-09-13 approved footer |
| N pieces, built from one brain. Agents: read llms.txt. | New, 2026-12-16 draft |
| Menu headings: Work · For agents · Appearance · Motion | New UI strings, 2026-12-16 draft |
| Human · Agent | Ruling, 2026-12-16 (Parallel pattern) |

The six field names (Built environment · XR & spatial · Health & care · AI & agents · Sensing & drones · Strategy & capital) are from the position document of 2026-11-17, `build.py` `FIELDS`.

## Fixed strings on the agent page (`src/ai.html`)

- "Ask your own assistant about this work"
- the placeholder "What has Devang built for construction sites?"
- "Nothing is sent from this page."
- The prompt, in `build.py` `ASK`.

All are new on 2026-12-16 and drafts.

## Where each wiki page's facts come from

| Wiki page | Source |
|---|---|
| goals/A, B, C | Position document theses, 2026-11-17 (`~/Dev/devang-position/build.py`, `G`) |
| goals/W | plus-this land description |
| goals/S, goals/E | New one-line descriptions, 2026-12-16 draft |
| The 12 plus-this projects (umbrella … zones) | Seeded from `raw/lands/**/README.md` front matter by `tools/seed_brain.py`, 2026-12-16; every README passed the plus-this leak scan |
| neural-convergence | The board's own header: 41 companies, data as of 14 Oct 2026, analyst draft |
| liquid-compute | The case study's own public facts, as of 1 Nov 2026. Devang's role and ideas were removed on his ruling |
| cohort-campus | The campus project README and PLAN (private folder), people and course brand removed |
| tony, fellowship, wayside | The 2026-09-13 claim map (prototype; completed fellowship 2026; archived academic work). The fellowship name, the university name and the school name are on the block list and come out |
| ardev | This repository. The discovery-stack card was removed on Devang's instruction, 2026-12-16 |

## Artifacts under `site/work/`

Public copies of the Drive `AI_Artifacts/PUBLIC` pages, cleaned on 2026-12-16 under rules 1–6:
- umbrella, umbrella-v2
- explorers-map (the full version)
- neural-convergence (+ `report.pdf`)
- site-truth-brief, spatial-customer-map, spatial-finance
- liquid-compute (rewritten as a company case study)

The MBA Degree Map is excluded. Each page carries a "← devangchawhan.com" link home.

## External destinations

- `mailto:devangchawhan2@gmail.com`
- https://www.linkedin.com/in/devang-chawhan/
- https://github.com/AR-DEVANG/ar.dev
- The fellowship reflection film: https://youtu.be/oHddDV9KpOM
- The three assistant deep links in `/ai/`: claude.ai, chatgpt.com, perplexity.ai. They are opened by the visitor, never fetched by the page.
