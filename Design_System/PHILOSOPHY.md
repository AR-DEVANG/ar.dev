---
AUTHOR: TRON
ai-generated: true
date: 2026-12-16
status: DRAFT, transcribed from Devang's rulings of 2026-12-16. Waits for his approval before deploy.
supersedes: the 2026-09-13 direction (Apple-style storytelling, green accent). That version is kept in ~/Dev/restore-points/2026-12-16-redesign/.
---
# ar.dev design philosophy, v2

The site has two readers, and both are first-class: **a person** who scrolls, and **an agent** that reads. Both read the same body of work, from one source. The repository is a brain (`index.md`, `wiki/`, `raw/`), the way a course brain repository is. The page, the agent view and the `llms` files are all built from it, and none is edited by hand.

## What it may look like

- **Ground: a salt desert of hexagons.** The background is a wide spread of slightly irregular hexagonal cells, like the crust of a salt flat. The ground ties to the work: the Kutch salt plane in the Umbrella study, the hex maps, the hexagon of six fields.
- **The ground is the index.** The cells form six regions, one per field (BE, XR, HC, AI, SD, SC). The pointer lights the cells under it. Choosing a region filters the work to that field. There is always a plain list of field buttons that does the same thing, so the ground is never the only way in.
- **Light mode:** salt-white ground, ink type, and a **blue** glow under the pointer.
- **Dark mode:** the same ground with its colours inverted, and a **turquoise** glow.
- Blue and turquoise are the only accent. Green is retired.
- **One line along the top.** The wordmark `ar.dev` sits on a hairline that runs to the menu and fades towards the wordmark. It is borrowed from aeos labs (structure only).
- **The dot is a node.** The dot in `ar.dev` drops a line down the page. On the first screen it is dashed. Below that it becomes the spine: every piece of work is a node on it, with a card branching right. The spine is ordered by goal: AR/VR in construction → XR for cancer care → Triad → Workshop → Earlier work.
- **Human / Agent.** A small two-option switch sits fixed at the bottom centre. **Agent** opens `/ai/`, the same work as plain markdown links, together with `llms.txt`, `llms-full.txt` and buttons that open Claude, ChatGPT or Perplexity with the corpus already in the prompt. This is borrowed from Parallel (structure only).
- **Type:** the system sans stack for prose. The system monospace is for labels, field codes and the agent view.

## What is banned

- **People other than Devang.** No names, handles, initials or "for X" lines, anywhere: page, wiki, raw, artifacts or `llms` files. Organisations on the private block list are banned too. Cited public authors in a source list are the one exception.
- **Anything running at request time:** a server, an API key or a chat backend. "Ask my work" is a link to the visitor's own assistant, not a model running on this site.
- **Remote requests at runtime:** no fonts, CDNs, analytics or trackers. The CSP keeps `connect-src 'none'`.
- **No WebGL** for the ground. It is a 2D canvas, drawn once, with only the glow redrawn.
- **No scroll hijacking, no autoplay,** and no motion that would still play with the content removed.
- **Patent-hold mechanisms** (tracker P-01 to P-09, `Map/Held`) never appear.
- **These Drive artifacts never appear:** the MBA Degree Map, and any role, idea or plan of Devang's inside the Liquid Compute material.
- **Generated imagery passed off as real.** Generated images are labelled as generated.

## Reduced motion

With `prefers-reduced-motion`, or the site's own switch, the glow has no trail. It lights the cell under the pointer and nothing else. The ground does not animate. Every piece of content stays readable.

## Credit

- **The aeos labs top line and node dot:** structure borrowed, no copy, marks or colours.
- **Parallel's Human / Machine switch and `/ai` view:** structure borrowed, no copy or marks.
- **A course brain repository's `index.md` / `wiki/` / `raw/` shape:** the format is borrowed, and none of its content.
