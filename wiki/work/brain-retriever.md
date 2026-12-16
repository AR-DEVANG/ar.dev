---
id: brain-retriever
title: brain.py: deterministic retrieval for a Markdown vault
goal: W
order: 2
fields: [AI]
status: in daily use on a vault of about 770 notes
one_line: A zero-LLM retriever that agents must run before grepping a vault; it returns file and line ranges, so the agent opens only what matters.
updated: 2026-11-17
raw: raw/lands/workshop/brain/README.md
---

# "brain.py: deterministic retrieval for a Markdown vault"

A zero-LLM retriever that agents must run before grepping a vault; it returns file and line ranges, so the agent opens only what matters.

Agents waste tokens grepping a whole vault. `brain.py` builds a keyword index of every Markdown section, scores a query against it, and returns the best file and line ranges, following one hop of `[[wikilinks]]`. There is no model and no network: the same query always returns the same answer.

**State:** in daily use on a vault of about 770 notes.

## Open questions

- Is exact-word scoring enough, or does it need stemming? Today "price" does not find "priced".
- What should happen when git cannot say which files are private? Today it fails closed onto a fallback list.
- Would an MCP wrapper make this more useful than a CLI?

## Looking for

- Run reports on other vaults
- A small, dependency-free stemming approach

## Not in scope

Vector databases.

## Give feedback

- Dream it: What would you build if every agent searched your notes this way first?
- Build it: Run it on your own vault and report what it missed.
- Break it: Find a query where it confidently returns the wrong section.

Full record: [lands/workshop/brain/README.md](../../raw/lands/workshop/brain/README.md)
