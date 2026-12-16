---
id: site-truth
order: 2
title: Site Truth
land: site-record
status: demo page built, field pilot not started
fields: [BE, AI]
one_line: Drawings and bills drift from what is actually built. A cheap scan sees the site, and a public tracker shows the work.
open_questions:
  - On a live site, which drift costs the most: drawing against built, bill against built, or programme against built?
  - Is a phone-grade scan good enough to flag drift, even if it can't measure it?
  - Would a site team keep a shared sheet current, or does the tracker need to read from tools they already use?
dream_it: If every site had a weekly truth scan, what would change in how claims and variations are settled?
build_it: You run a site. What do you log today, where, and who reads it?
break_it: Why would a contractor refuse to share this, and why would an owner not trust it?
looking_for:
  - One live construction site for a pilot capture
  - Site engineers or QS people who reconcile bills against what was built
  - A better data contract than sheet tabs
not_in_scope: Interview notes about real people. They stay private by design.
updated: 2026-11-17
---

# Site Truth

A progress tracker for a construction-tech demo. Drawings and bills drift from what is actually built, and a cheap scan can see the site. This folder is the page plus the data contract behind it. It's small enough to fork for any project you want to run in public.

## How the data flows

```
A Google Sheet with tabs: plan · daily · metrics · about
    → File › Share › Publish to web › each tab as CSV
    → paste the links into sheets.json
        → index.html reads them live
        → scripts/snapshot.sh copies them into data/live/ daily (git keeps the history)
           fallback order on the page: live → data/live → data/seed
```

The team edits the sheet, and nobody edits the CSVs in git by hand. A fifth tab, **validation**, holds notes from conversations with real people. **It is never published.** The page shows counts from `metrics` instead. `data/seed/validation.TEMPLATE.csv` shows its columns.

## Columns

| Tab | Columns |
|---|---|
| plan | id, track, item, owner, due (YYYY-MM-DD), status (todo · doing · done · blocked · cut), evidence (URL), notes |
| daily | date, who, did, next, blocker, minutes |
| metrics | key, label, value, target, unit, as_of |
| about | field, value (project, one_line, north_star, observation, hypothesis, input, process, output, time_before, time_after, metric, cannot_do_by_hand, verdict) |

## Run it

```
python3 -m http.server 4195    # then open http://127.0.0.1:4195
```

With `sheets.json` empty, the page shows the seed data in `data/seed/`. To snapshot daily, move `workflow/snapshot.yml` into the root `.github/workflows/` of the repository that hosts the page.

## Rules

- No money or personal details on public tabs.
- Conversations stay in the private tab and appear on the page only as counts.
