---
AUTHOR: TRON
ai-generated: true
date: 2026-12-16
status: derived. This is the super prompt: with this file, PHILOSOPHY, CONTENT and TOKENS, someone with no chat history can rebuild the site.
---
# Build brief, v2

## What it is

devangchawhan.com: one public repository that a person scrolls and an agent reads.

| Part | What it is |
|---|---|
| `wiki/goals/*.md` | Six groups: A, B, C (the goals), W (Workshop), S (Studies), E (Earlier work) |
| `wiki/work/*.md` | One page per piece, with front matter: id, title, goal, order, fields, status, one_line, updated, plus optional image, image_alt, image_note, links (`Label \| href`) and raw |
| `raw/` | Source records, copied unchanged from plus-this lands |
| `src/page.html`, `src/site.css`, `src/site.js` | The human page, before inlining |
| `src/ai.html` | The agent page |
| `build.py` | Writes `site/index.html` (one self-contained file), `site/ai/index.html`, `site/llms.txt`, `site/llms-full.txt`, `site/wiki/` and `index.md` |
| `site/work/<slug>/` | Self-contained artifact pages, cleaned and copied in by hand |

## Structure, top to bottom

1. **Ground:** a fixed `<canvas>` behind everything (TOKENS › Ground).
   - Pointer move: the cells glow and the region under the pointer tints; a tooltip shows when the pointer is over open ground.
   - Click on open ground: toggles the filter for that region's field.
   - Never animates by itself.
2. **Top line:** fixed.
   - Wordmark `ar●dev`; the ● is the node, and the spine's x is measured from it.
   - The streak runs from the wordmark to the menu.
   - A fade under the bar keeps headings from colliding with the wordmark.
   - The menu holds:
     - **Work:** the groups, with counts.
     - **For agents:** `/ai`, `llms-full.txt`, GitHub.
     - **Appearance:** System, Light, Dark.
     - **Motion:** System, Reduce.
3. **Hero:** at least 100svh, with content set low. A dashed spine runs down from the node.
   - Eyebrow, h1, lede.
   - Six field chips, which filter.
   - A hint, and a status line with "Show all".
4. **Spine:** a solid 1 px line under the hero.
   - Each group gets a 15 px ring node, a mono key line (`Goal A · 5`), an h2 and the thesis.
   - Each piece gets a 9 px node, a connector and a card:
     - optional image;
     - the meta line: key·nn, field tags, updated date;
     - h3, one_line and status;
     - links, plus its `.md`.
   - The card nearest 40% of the viewport height is "here": its node fills with the accent and its border glows.
5. **About:** a glass card with a filled node, the About copy, and pill links (email, LinkedIn, GitHub).
6. **Footer:** a mono line, and a pointer to `llms.txt`.
7. **Human / Agent:** fixed at the bottom centre. Agent is a link to `ai/`.

## The agent side

| Part | What it does |
|---|---|
| `/ai/` | The `llms.txt` text in a monospace `<pre>`, with links. Above it, a question box and buttons for Claude, ChatGPT and Perplexity: `?q=` deep links with the prompt and the typed question. "Copy prompt" goes to the clipboard. Nothing leaves the page. |
| `llms.txt` | The llmstxt.org shape: title, summary, one section per group, and links to `/wiki/work/*.md` |
| `llms-full.txt` | Every page in one file, each with its facts block (page, fields, state, updated, links, source record). This is the "RAG": the corpus is small enough to read whole. |
| `AGENTS.md` | How an agent helps someone give feedback, filed as issues on this repo only after the person approves |

## Constraints

- No dependencies, no build tooling beyond `python3 build.py`, no runtime requests.
- The CSP keeps `connect-src 'none'`.
- Every asset is under 1 MB. JPEG EXIF is stripped.
- `tools/leak_scan.py` reports 0 hits before every push. It fails closed if the block list is missing.

## Borrowed and rejected

- **aeos labs.**
  - Borrowed: the sticky gradient hairline from logo to menu, and a dot node on a line.
  - Rejected: their purple glow, serif display type, rotating badge, client logos.
- **Parallel.**
  - Borrowed: the Human/Machine switch and the `/ai` markdown view.
  - Rejected: their colours, their "copy onboarding prompt" to an install flow, and MCP.
- **A course brain repository.**
  - Borrowed: the `index.md` / `wiki/` / `raw/` shape, and building rooms from the brain.
  - Rejected: everything in it.

## Ship gate

The 11 rows of reference-first-build §6. Results go in `qa/RESULTS.md`, which is gitignored.

## Social image

`site/assets/og.jpg` (1200×627) is a real render of the page, not a mock-up. To remake it:
1. Copy `tools/capture.html` into `site/`.
2. Serve `site/`.
3. Run headless Chrome on `_capture.html?w=1200&h=627&cx=.8&cy=.62&tip=0` at device-scale 2.
4. Scale the result to 1200×627 and strip the EXIF.
5. Remove the copy from `site/` again.

The capture page loads the site in dark mode and moves a simulated pointer to light the glow.
