---
id: hex-map
order: 5
title: "Explorer's Map: a live hex map of what a group knows"
land: workshop
status: ran live for a cohort; published here as a template
fields: [AI, XR]
one_line: An open link where anyone adds themselves to a shared hex map, one hex per person per domain, with no login; an edit key in the browser proves who owns an entry.
open_questions:
  - Is an edit key stored in the browser, with a private link to move it between devices, safe enough without accounts?
  - Does claiming a depth level per domain tell a group anything true, or does it reward confidence?
  - What should a moderator be able to do, given that this version deliberately has no admin surface?
dream_it: What group would you map, and what would you do with the map?
build_it: Run it for your team or community and report what broke.
break_it: How would you spam it or impersonate someone, and does the database stop you?
looking_for:
  - Groups willing to try it
  - A review of the row-level security in supabase/schema.sql
not_in_scope: Login systems.
updated: 2026-11-17
---

# Explorer's Map

One shared hex map. Each patch is a domain; each hex in a patch is a person, at the depth they claim. It's a static page backed by Supabase, opened from a link with no login. Adding yourself stores an edit key in your browser, and a private `#key=` link carries it to other devices. **Only the key's owner can change an entry, and the database enforces that,** not the page.

## Run it

1. **Without a database:** `python3 build.py`, then open `public/index.html`. It runs as a local demo, where two browser tabs act as two members.
2. **Live:** create a Supabase project, run `supabase/schema.sql` and then the generated `supabase/seed.sql` in its SQL editor, and add a git-ignored `config.json`:
   ```json
   {"url": "https://<ref>.supabase.co", "anonKey": "<anon key>"}
   ```
   Then run `python3 build.py` again. The anon key is public by design: every write goes through the checked functions in `schema.sql`.
3. **Host it** anywhere that serves static files. `vercel.json` sets a Content Security Policy that allows only the page's own origin and `*.supabase.co`.

## Change it

- **Domains and regions:** the JSON block in `Design_System/CONTENT.md`.
- **Look:** `Design_System/TOKENS.md`, then `template.html`. Never edit `public/index.html`; it's generated.
- **Limits:** `supabase/schema.sql`.

## Check it

```
cd qa && npm i
node db-test.mjs      # the SQL, as the anon role, in PGlite
node ship-gate.cjs    # browser runs plus a two-tab multiplayer pass, in demo mode
```
