---
AUTHOR: TRON
ai-generated: true
date: 2026-12-16
status: derived (reference-first-build §3). The values live in src/site.css; this file records where they come from.
---
# Tokens, v2

## Measured from the references (2026-12-16, in the browser)

| Reference | Measured | Used here as |
|---|---|---|
| aeos labs, top line | 2 px, `linear-gradient(270deg, #fff 0%, rgba(46,1,24,0) 100%)`, from the logo to the menu, static and sticky | 1 px, `linear-gradient(90deg, transparent → ink)`, from the wordmark to the menu; static and fixed. Thinner, because it sits on a busy ground |
| aeos labs, the node | A `#FFC430` dot on the second hairline | The dot in `ar.dev`: 9 px, `--node`, with a glow ring. It is also where the spine starts |
| Parallel, mode switch | `◉ HUMAN ○ MACHINE`, mono caps, fixed at the bottom centre; Machine moves to `/ai` as monospace markdown | `Human · Agent`, mono caps 12 px, fixed at `bottom: 18px`; Agent opens `/ai/` |

## Colour

**Light is salt; dark is its exact inversion** (255 − x per channel), on the ruling "dark mode inverts the colours".

| Token | Light | Dark |
|---|---|---|
| `--bg` | `#f2f0ea` | `#0d0f15` |
| `--ink` | `#15171a` | `#eae8e5` |
| `--muted` | `#5f6368` | `#a09c97` |
| `--line` | `#d6d2c8` | `#292d37` |
| `--cell-a` / `--cell-b` | `236,233,225` / `246,244,239` | `19,22,30` / `9,11,16` |
| `--rim` (the crest of each ridge) | white | black |
| `--rim-shadow` | `120,110,95` | `135,145,160` |
| `--glow` | **blue** `37,99,235` | **turquoise** `45,212,191` |
| `--accent` (link text) | `#1d4ed8` | `#5eead4` |

**Not exact:** the glow. Inverting blue would give orange, so the glow follows the ruling (blue → turquoise) rather than the inversion.

## Ground

- Pointy-top hexagons. `R` is 22 px, or 17 px under 700 px wide.
- Corners are jittered by up to 0.17 R. Neighbouring cells share each corner's jitter, so the crust has no gaps.
- Cell tone: value noise at a 260 px scale, plus a small random amount per cell.
- Rims: a 1.3 px shadow offset 1.2 px down, then a 1.5 px crest.
- Field borders: 1.6 px, dashed 3 / 4.
- Field regions: Voronoi around 6 seeds.
  - Seeds sit on a ring: angles −150° + 60° i, in the order BE, XR, HC, AI, SD, SC.
  - From 1100 px wide, the ring is centred at (0.80 W, 0.52 H) with radii (0.115 W, 0.23 H), so the labels sit right of the content.
  - Below 1100 px, the ring is centred, and a label shows only when its region is hovered or selected.
  - Noise on the borders: ±23 px.
- Glow:
  - Cells within 3.4 R of the pointer, falling off linearly with distance.
  - Each frame the glow decays to 0.9 of itself; the loop stops once every cell is below 0.02.
  - With reduced motion: only the cell under the pointer lights, with no trail.

## Type

- Prose uses the system sans stack.
- Labels, field codes and the agent view use the system mono stack.
- No font downloads.

| Role | Size |
|---|---|
| Hero h1 | `clamp(44px, 7vw, 104px)` / 0.98, −0.045em |
| Group h2 | `clamp(30px, 3.8vw, 52px)` |
| Card h3 | 23 px (20 px on mobile) |
| Body | 17 px / 1.55 (16 px on mobile) |
| Labels | 11–12 px mono, 0.04–0.14em tracking |

## Space and shape

- Gutter: `clamp(20px, 4vw, 56px)`.
- Spine x: measured from the centre of the dot at run time.
- Card offset from the spine: `clamp(28px, 4vw, 64px)`.
- Card: radius 14 px, `--surface` with a 10 px backdrop blur.
- Column max-width: 760 px for cards, 1180 px for the page.
