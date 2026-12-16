---
id: zones
order: 2
title: "Zones: who wrote this file, you or the model?"
land: workshop
status: in daily use on macOS
fields: [AI]
one_line: Three Finder colours mark every file as yours, the model's or both, and a Claude Code hook keeps them true without you clicking anything.
open_questions:
  - Is "you edited it, so you reviewed it" a fair rule, or does it hide unread machine text?
  - How should provenance survive zips, cloud sync and other operating systems, where Finder tags are lost?
  - Should this follow an existing content-provenance standard instead of Finder tags?
dream_it: If every file carried who wrote it, what would you trust differently?
build_it: Port the hook to another agent harness or to Linux extended attributes.
break_it: Find a way a model-written file ends up marked as yours.
looking_for:
  - Ports to Linux and Windows
  - Hooks for other agent harnesses
not_in_scope: Watermarking model output.
updated: 2026-11-17
---

# Zones

Three colours, one meaning each.

| Colour | Zone | Means |
|---|---|---|
| Purple | Manual | You wrote it. |
| Cream | AI | Machine output you haven't read yet. **This is your review queue.** |
| Blue | Joint | You and a model both worked on it. |

## The one idea

Going from Cream to Blue is a **state change, not a relabel.** Open an AI file and edit it, and it stops being pure machine output. The review queue empties as a side effect of working. There is no "mark as reviewed" step, because that would be exactly the busywork this removes.

## How it stays true

A Claude Code `PostToolUse` hook ([bin/zone-hook](bin/zone-hook)) stamps every file a model writes:

- untagged → **AI**
- Manual → **Joint** (a model edited something you wrote)
- AI → AI (still unread)

Your own edits are detected by comparing the file's modification time against a stamp the hook leaves in an extended attribute.

## Install (macOS)

```
cp bin/zone bin/zone-hook ~/.local/bin/ && chmod +x ~/.local/bin/zone ~/.local/bin/zone-hook
zone init
```

Then add the hook to `~/.claude/settings.json`:

```json
{"hooks": {"PostToolUse": [{"matcher": "Write|Edit|MultiEdit",
  "hooks": [{"type": "command", "command": "~/.local/bin/zone-hook"}]}]}}
```

## Commands

```
zone queue ~          # what still needs your eyes
zone sweep ~          # promote Cream to Blue for anything you have since edited
zone tag manual FILE  # override provenance by hand
zone mark ai DIR      # designate a new zone folder
zone get PATH         # what zone is this
zone page 20          # 20 printable Manual pages (Letter, 30 lines)
```

`zone sweep -n` is a dry run.

## Limits

- Tags are Finder tags. They're Spotlight-searchable and visible in the sidebar, but they **don't survive zips, cloud sync, or other operating systems.**
- Standard library only: nothing to install beyond Python 3.
