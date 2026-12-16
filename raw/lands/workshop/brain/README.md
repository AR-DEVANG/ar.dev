---
id: brain-retriever
order: 3
title: "brain.py: deterministic retrieval for a Markdown vault"
land: workshop
status: in daily use on a vault of about 770 notes
fields: [AI]
one_line: A zero-LLM retriever that agents must run before grepping a vault; it returns file and line ranges, so the agent opens only what matters.
open_questions:
  - Is exact-word scoring enough, or does it need stemming? Today "price" does not find "priced".
  - What should happen when git cannot say which files are private? Today it fails closed onto a fallback list.
  - Would an MCP wrapper make this more useful than a CLI?
dream_it: What would you build if every agent searched your notes this way first?
build_it: Run it on your own vault and report what it missed.
break_it: Find a query where it confidently returns the wrong section.
looking_for:
  - Run reports on other vaults
  - A small, dependency-free stemming approach
not_in_scope: Vector databases.
updated: 2026-11-17
---

# brain.py

Agents waste tokens grepping a whole vault. `brain.py` builds a keyword index of every Markdown section, scores a query against it, and returns the best file and line ranges, following one hop of `[[wikilinks]]`. There is no model and no network: the same query always returns the same answer.

**Privacy is fenced first.** It asks git which files are ignored and leaves them out of the index. If git can't answer, it **fails closed** onto a fallback list of private folders rather than indexing everything. Edit `FENCED_FALLBACK` for your own vault.

## Use

Put it at `System/Brain/brain.py` inside your vault (it finds the vault root two folders up), then:

```
python3 System/Brain/brain.py index            # build index.json
python3 System/Brain/brain.py "your query"     # search; reindexes when stale
python3 System/Brain/brain.py "query" --full   # print the best sections in full
python3 System/Brain/brain.py "query" --json   # for agents
```

Tell your agent: run this before any grep of the vault, and open only the line ranges it returns. Fall back to grep on `NO_HIT`.

**Known limit:** it matches exact words with no stemming, so "price" doesn't find "priced". Search with the words your notes actually use.
