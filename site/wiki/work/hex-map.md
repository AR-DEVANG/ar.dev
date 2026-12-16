---
id: hex-map
title: Explorer's Map: a live hex map of what a group knows
goal: W
order: 4
fields: [AI, XR]
status: ran live for a cohort; published here as a template
one_line: An open link where anyone adds themselves to a shared hex map, one hex per person per domain, with no login; an edit key in the browser proves who owns an entry.
updated: 2026-11-17
links:
  - Explorer's Map | work/explorers-map/
raw: raw/lands/workshop/hex-map/README.md
---

# "Explorer's Map: a live hex map of what a group knows"

An open link where anyone adds themselves to a shared hex map, one hex per person per domain, with no login; an edit key in the browser proves who owns an entry.

One shared hex map. Each patch is a domain; each hex in a patch is a person, at the depth they claim. It's a static page backed by Supabase, opened from a link with no login. Adding yourself stores an edit key in your browser, and a private `#key=` link carries it to other devices. **Only the key's owner can change an entry, and the database enforces that,** not the page.

**State:** ran live for a cohort; published here as a template.

## Open questions

- Is an edit key stored in the browser, with a private link to move it between devices, safe enough without accounts?
- Does claiming a depth level per domain tell a group anything true, or does it reward confidence?
- What should a moderator be able to do, given that this version deliberately has no admin surface?

## Looking for

- Groups willing to try it
- A review of the row-level security in supabase/schema.sql

## Not in scope

Login systems.

## Give feedback

- Dream it: What group would you map, and what would you do with the map?
- Build it: Run it for your team or community and report what broke.
- Break it: How would you spam it or impersonate someone, and does the database stop you?

Full record: [lands/workshop/hex-map/README.md](../../raw/lands/workshop/hex-map/README.md)
