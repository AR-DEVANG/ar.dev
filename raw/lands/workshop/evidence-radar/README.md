---
id: evidence-radar
order: 4
title: "Evidence radar: count work, not self-ratings"
land: workshop
status: in use on my position poster
fields: [AI, SC]
one_line: A skills radar that refuses self-scores; every axis is a count of real work items you can point to.
open_questions:
  - Is a count of items fair when one item can be a degree and another a one-week draft?
  - Should items carry a weight by state, so that built counts more than drafted?
  - What is the right number of fields before the shape stops meaning anything?
dream_it: What would hiring look like if every candidate's radar was built this way?
build_it: Fork it with your own evidence.csv and share your radar.
break_it: How would you game it, and what rule would stop that?
looking_for:
  - Forks with real evidence lists
  - A fair weighting rule
not_in_scope: Self-assessed skill scores.
updated: 2026-11-17
---

# Evidence radar

Most skills radars are self-ratings dressed up as data. This one only counts. List your work in `evidence.csv`, tag each item with one to three of six fields, and each axis shows how many items touch that field.

![Radar](radar.svg)

The example is my own inventory as of 17 November 2026: 23 items, with organisations described rather than named. It reads Strategy 12, Built environment 10, AI 9, XR 6, Sensing 6, Health 3. **Read the shape, not the numbers:** strategy and the built environment carry my history, sensing grew in 2026, and health and care is the newest and thinnest field.

## Use

```
python3 radar.py           # write radar.svg from evidence.csv
python3 radar.py --check   # confirm the example still gives the published counts
```

Change `FIELDS` in `radar.py` to your own six. **Never add a score column.**
