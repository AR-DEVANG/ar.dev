#!/usr/bin/env python3
"""Evidence radar: count your work, not your opinion of yourself.

Reads evidence.csv (when, item, state, fields) and writes radar.svg. Each axis counts the items
tagged to that field; an item can count in up to three fields. Standard library only.

  python3 radar.py           write radar.svg and print the counts
  python3 radar.py --check   check the example data still gives the published counts
"""
import csv, html, math, pathlib, sys

HERE = pathlib.Path(__file__).parent
FIELDS = [('BE', 'Built env.'), ('XR', 'XR'), ('HC', 'Health'), ('AI', 'AI'), ('SD', 'Sensing'), ('SC', 'Strategy')]  # clockwise from the top
INK, RULE = '#14171c', '#d8d6d0'


def counts(rows):
    keys = [k for k, _ in FIELDS]
    for r in rows:
        tags = r['fields'].split()
        assert 1 <= len(tags) <= 3, f'{r["item"]}: tag one to three fields'
        assert all(t in keys for t in tags), f'{r["item"]}: unknown field in {tags}'
    return {k: sum(k in r['fields'].split() for r in rows) for k in keys}


def pt(cx, cy, r, i):
    a = math.radians(-90 + 60 * i)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def radar(c, w=300, r=96):
    top = max(3, math.ceil(max(c.values()) / 3) * 3)  # outer ring rounds up to a multiple of 3
    cx = cy = w / 2
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 0 {w + 120} {w}" font-family="Helvetica, Arial, sans-serif">']
    for ring in range(3, top + 1, 3):
        s.append('<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in (pt(cx, cy, r * ring / top, i) for i in range(6))) + f'" fill="none" stroke="{RULE}"/>')
    for i in range(6):
        x, y = pt(cx, cy, r, i); s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{RULE}"/>')
    vals = [pt(cx, cy, r * c[k] / top, i) for i, (k, _) in enumerate(FIELDS)]
    s.append('<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in vals) + f'" fill="{INK}" fill-opacity="0.12" stroke="{INK}" stroke-width="1.6"/>')
    for i, (k, name) in enumerate(FIELDS):
        x, y = pt(cx, cy, r + 16, i)
        anchor = 'middle' if i in (0, 3) else ('start' if i in (1, 2) else 'end')
        y += -6 if i == 0 else (12 if i == 3 else 4)
        s.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="12" font-weight="600" fill="{INK}">{html.escape(name)} · {c[k]}</text>')
    return ''.join(s) + '</svg>\n'


if __name__ == '__main__':
    rows = list(csv.DictReader(open(HERE / 'evidence.csv', encoding='utf-8')))
    c = counts(rows)
    if '--check' in sys.argv:
        assert c == {'BE': 10, 'XR': 6, 'HC': 3, 'AI': 9, 'SD': 6, 'SC': 12}, c
        print('check ok:', len(rows), 'items,', c); sys.exit(0)
    (HERE / 'radar.svg').write_text(radar(c))
    print('radar.svg from', len(rows), 'items:', c)
