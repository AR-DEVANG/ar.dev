---
name: structural-change
description: Devang Chawhan's procedure for any structural change to the vault — a top-level move, folder rename, or restructure that changes a path prefix. Owns the post-move sweep of every path-keyed surface (symlinks, .gitignore, plugin configs, .base files, scripts) and the repair drill for a fence that has already failed and committed private files. Use BEFORE planning any move and AFTER executing one. Also use when private or fenced material turns out to be tracked, or when asked "did that restructure break anything". The rule it exists to enforce - a broken symlink errors, a stale .gitignore rule silently publishes.
---

# Structural Change Protocol

> **The rule this exists to enforce.**
>
> **A broken symlink errors. A stale `.gitignore` rule fails silently — and starts publishing.**
>
> Both are path-keyed config invalidated by the same move. Only one of them tells you.

**Written 2026-09-01, from an incident.** Phase D moved every top-level folder at 15:04. It swept
`~/.claude`, `~/.codex` and `~/.hermes` and repaired 34 dangling symlinks — because dangling symlinks
scream. Nobody swept `.gitignore`. **21 rules kept naming `Efforts/`, `AIOS/`, `Action/`, `Artifacts/`,
`MBA/`. They stopped matching and 147 private files became tracked** — including
`System/Brain/Second Brain Map.html` and `System/Brain/index.json`, the two files already purged in
**IO-F27** and **IO-F25**. A restructure undid two prior security incidents and produced no error.

Nothing leaked, because the GitHub push credential had died thirty minutes earlier. **That is luck.
This protocol is the replacement for it.**

---

## 1. Fires on

- Any move, rename or restructure that changes a **path prefix** — top-level or deep.
- Anything routed through a `RESTRUCTURE_INDEX` or a Phase-lettered plan.
- The discovery that fenced or private material is tracked.
- "Did that restructure break anything."
- Routinely: after any session whose sync-log entry mentions a `MOVE` or `DISSOLVE` disposition.

**Does not fire on** creating, editing or deleting files in place. No prefix change, no path-keyed
breakage.

---

## 2. Before the move — enumerate what is keyed to the path

Not from memory. Produce the list, then plan against it.

| Surface | Where | Fails |
|---|---|---|
| Loader symlinks | `~/.claude/skills/*/SKILL.md`, `~/.codex`, `~/.hermes` | **Loudly** — skill stops loading |
| **`.gitignore`** | vault root | 🔴 **Silently — starts committing what it fenced** |
| Obsidian plugin configs | `.obsidian/plugins/*/data.json` — Interface `folders[].path`, Focus `PATH_CLASS` | Silently — wrong icons, untyped nodes |
| `.base` files | anywhere — `filters: file.inFolder("…")` | Silently — view renders empty |
| `graph.json` | `.obsidian/` | Silently |
| Scripts | `System/**/*.py`, `*.sh` with path literals | Loudly at runtime, but only when run |
| Wikilinks and `path:` frontmatter | notes | Loudly in Obsidian's unresolved-links pane |

**The ordering that matters:** the loud ones get fixed because they complain. **Budget your attention
for the silent ones** — they are the reason this file exists.

---

## 3. After the move — run the sweep

```bash
bash System/Bin/path-sweep.sh   # your own path-sweep script; not published
```

Read-only, changes nothing, exits `1` on any finding. Six checks; **check 1 is the one that matters.**

**Check 1 — tracked files the current `.gitignore` excludes.** Non-zero means a fence broke *and the
files are already committed*. Every other check is preventive; this one is forensic.

```bash
git ls-files -z | git check-ignore --no-index --stdin -z | tr '\0' '\n'
```

**Checks 2–6** are stale ignore rules, dangling symlinks, dead plugin-config paths, broken
`inFolder()` targets, and pre-restructure path literals in scripts.

> A check-2 hit alone is usually **benign** — a fence for content that was deleted. It is
> **dangerous** only when the content moved instead. **Check 1 is what distinguishes them.**

---

## 4. If a fence already failed — the repair drill

Run in this order. The order is the protocol; the steps are ordinary.

### 4.1 Verify the remote FIRST — before touching anything

This decides whether you are doing housekeeping or handling an incident, and it takes one minute.

```bash
git fetch origin -q
git log -1 --format='%h %cd' --date=format:'%m-%d %H:%M' origin/main
for p in <each exposed path>; do git ls-tree -r --name-only origin/main -- "$p" | wc -l; done
```

**Check each path against the remote tree individually.** A tip-commit check is not enough.

🔴 **The trap: repairing the push is the move that detonates it.** On 2026-09-01 the local repo was
28 commits ahead with auto-push retrying every 10 minutes against a dead credential. Fixing auth
first would have shipped 77 private files in one go. **Clean the history, then repair the push.
Never the reverse.**

### 4.2 Stop the bleeding

Fence the paths, then kill the timer:

```bash
# repoint the rules, then disable auto-push as a catch
python3 -c "import json,io;p='.obsidian/plugins/obsidian-git/data.json';d=json.load(open(p));d['disablePush']=True;io.open(p,'w').write(json.dumps(d,indent=2))"
```

⚠️ **A running Obsidian holds plugin settings in memory and will overwrite the file.** Quitting
Obsidian is the only reliable stop — and it is the first precondition of the rewrite anyway.

### 4.3 Preconditions, in order

1. **Quit Obsidian.** Verify: `pgrep -x Obsidian` returns nothing. Not "reload" — quit.
2. **Record preflight**: local `HEAD`, `origin/main` SHA, commit count, ahead/behind, tag list.
3. **Bundle**: `git bundle create ~/vault-<reason>-<date>.bundle --all` then
   `git bundle verify` — must say *complete history*. Store it **outside** any session-scoped path.
4. **Compute the strip set principled, not by hand** — everything the repointed `.gitignore` excludes:
   ```bash
   git ls-files -z | git check-ignore --no-index --stdin -z > /abs/path/strip.z
   ```
5. **Untrack**: `git rm -r --cached --pathspec-from-file=/abs/path/strip.z --pathspec-file-nul`.
   Confirm the files are **still on disk** before committing. Commit.
6. **Rehearse on a throwaway clone.** `git clone --no-hardlinks`, run the full filter there, verify
   there, and only then touch the real repository.

### 4.4 The rewrite

```bash
FILTER_BRANCH_SQUELCH_WARNING=1 git filter-branch -f \
  --index-filter 'git rm -r --cached -q --ignore-unmatch --pathspec-from-file=/abs/path/strip.z --pathspec-file-nul' \
  --tag-name-filter cat -- <base>..HEAD
git for-each-ref --format='%(refname)' refs/original/ | xargs -n1 -r git update-ref -d
git reflog expire --expire=now --all && git gc --prune=now
```

- **Never `--prune-empty`** — the 2026-08-28 trap that silently ate 17 backup commits.
- **`--tag-name-filter cat`** or tags keep pointing into the old history.
- Scope to `<base>..HEAD` where `<base>` is the last commit the remote already has. If that base is
  untouched, **the eventual push fast-forwards and needs no force and no lease.**
- If the base *was* pushed, force with an **explicit SHA**:
  `--force-with-lease=refs/heads/main:<recorded remote SHA>`. A bare lease compares against the
  rewritten tracking ref and lies.

### 4.5 Verify — and verify the verification

| Check | Command | Pass |
|---|---|---|
| Content gone | count **blobs** under each path across `--all` | 0 |
| Nothing lost | `git rev-list --count HEAD` | unchanged |
| Tracked count | `git ls-files \| wc -l` | matches the untrack arithmetic |
| Files survive | `ls` each path | present on disk |
| Integrity | `git fsck` | clean, no dangling |
| Push shape | `git merge-base --is-ancestor origin/main HEAD` | yes → fast-forward |

---

## 5. Verification traps — all of these produced a wrong answer first

| Trap | Symptom | Correct form |
|---|---|---|
| **Counting objects, not blobs** | `rev-list --all --objects -- <path>` reports a uniform `1` on every path — a dangling *tree* | filter to `cat-file -t` = `blob` |
| **`check-ignore` skips tracked files** | a correctly repointed fence reports as **not** ignored | pass `--no-index` — and note the "failure" *is* proof the file is tracked |
| **`git add -A` after making backups** | `.bak` files swept into the commit | fence `*.bak` first, or stage explicitly |
| **`refs/original/` still present** | rewritten paths still appear under `--all` | delete the backup refs, expire reflog, `gc --prune=now` **before** verifying |
| **`sed` range past a table** | verification reads dates from prose after the table and reports a bad sort | re-parse the written file structurally, not by line range |
| **zsh arrays are 1-indexed** | a loop over `${A[0]}` silently drops the first item | index from 1, or verify the count |

> **The meta-rule.** After a destructive operation, the verification is the only thing standing
> between you and a false all-clear. **Write the check so that a passing result is hard to fake**,
> and when a result looks uniform across every input — every path returning the same small number —
> suspect the query before believing the answer.

---

## 6. What this protocol cannot do

- **It cannot un-publish.** If §4.1 finds the paths on the remote, the local rewrite is only half the
  job; GitHub retains unreachable objects on its own schedule and any other clone must **re-clone,
  not pull**. Record that as a residual rather than claiming closure.
- **It cannot decide what should be fenced.** That is a judgment call and stays Devang's.
- **It does not delete anything from disk.** Untrack and purge remove from git only, always.

---

## 7. Links

TRON — the evidence and count-reconciliation rules this inherits ·
Mailbox_Surgery_Protocol — the same counts-must-close discipline, different domain ·
Archive_Triage_Protocol · Third_Party_Data_Protocol · Routing Table ·
`System/Bin/path-sweep.sh` — the runnable sweep
