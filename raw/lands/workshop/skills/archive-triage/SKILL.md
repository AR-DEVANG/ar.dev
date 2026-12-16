---
name: archive-triage
description: Devang Chawhan's procedure for triaging a large undifferentiated pile of old data — an external drive, inherited laptop, or archive folder. Use for "organize my old data", drive cleanup, dedupe of a large file store, or timeline-based backup consolidation. Build a manifest before any recursive scan. Hand off to third-party-data the moment another person's data surfaces.
---

# Skill Map — Archive Triage Protocol

> **What this is.** The procedure for taking a large, undifferentiated pile of old data — an external drive, an inherited machine, a decade of downloads — and turning it into something with a shape, without destroying anything on the way.
>
> **The one-line version:** *inventory before you organize, classify by ownership before redundancy, move before you delete, and recompute after every structural change.*

---

## 1. When to invoke

- "Organize my old hard drive / laptop / archive"
- "Combine my old data with my current data"
- "Make a timeline-based backup"
- Any request to clean up, dedupe, or restructure a large store of accumulated files

Also invoke when a user proposes deleting a large folder they haven't inventoried,
however confident they sound about what's in it.

---

## 2. Non-negotiables

1. **Never reorganize before inventory.** Reorganization is the highest-risk
   operation available on an un-backed-up volume. Doing it first destroys the map
   you need to recover from mistakes.
2. **Move, never delete.** Staging folders cost nothing. Moves within a volume are
   directory-entry renames — instant regardless of folder size.
3. **Write the undo script BEFORE executing**, not after.
4. **Never open file contents during classification.** Path, size and mtime are
   enough for every decision in this protocol. Opening files is both slower and,
   when the data isn't yours, a separate harm — see Third_Party_Data_Protocol.
5. **Deletion is always the user's action**, never the agent's.

---

## 3. Phase order

| Phase | Action | Touches original? |
|---|---|---|
| 0 | Triage anything acutely sensitive (IDs, credentials, mailboxes) to encrypted storage | Read-only |
| 1 | Read-only manifest of every file | **Read-only** |
| 2 | Classify on paper — no file operations | No |
| 3 | Copy the irreplaceable set to a second device, verified | **Read-only** |
| 4 | Dedupe analysis | On copy |
| 5 | Stage into buckets (moves only) | Renames |
| 6 | User reviews, user deletes | User |
| 7 | Index — the timeline/MOC layer lives in the vault, not the filesystem | Vault only |

Phase 3 is frequently skipped by users impatient to delete. Say plainly that
deleting 300 GB of junk changes the risk profile of the remaining data by zero.

---

## 4. The manifest (Phase 1)

Walk with `os.scandir`/`os.walk`; record `size`, `mtime`, `path` to CSV. Never
open a file. Skip `System Volume Information`, `.Spotlight-V100`, `.fseventsd`,
`.Trashes`.

Report the file count early — it sets expectations. 170k files over USB is a
background job, not an interactive one. **Zero unreadable files is a meaningful
health signal**: it means the volume isn't currently failing, which downgrades the
job from urgent to overdue.

---

## 5. Two-pass dedupe

Never hash everything. On a spinning disk that's hours of avoidable wear.

1. **Group by size.** Metadata only, minutes not hours. Files of different sizes
   cannot be duplicates — this eliminates most of the corpus for free.
2. **Hash only the size-collision groups.** Typically 10–20% of the bytes.

For classification purposes, **size + identical filename** is strong enough
evidence of a copy without hashing at all. State the limitation: it is evidence,
not proof. The reliable direction is the negative — "no match anywhere" genuinely
proves nothing else is there.

**Always state the scope of a uniqueness claim.** "No twin outside folder X" is
not "unique on the drive." Intra-folder duplicates hide inside that phrasing.

---

## 6. Classify by ownership and relevance, NOT redundancy

The instinct is to sort by "what's duplicated." That is usually the wrong primary
axis, because in a real archive the dominant mass is not redundant — it's
**irrelevant or not yours**.

Buckets that actually work:

| Bucket | Test |
|---|---|
| **Irreplaceable** | Would its loss be permanent? |
| **Replaceable** | Can it be re-downloaded or re-installed? |
| **Not yours** | Whose name is on it? → Third_Party_Data_Protocol |
| **Machine cruft** | System images, caches, app databases, recycle bins |

**Uniqueness ≠ value.** A stranger's laptop dump is 100% unique on your drive and
worth nothing. Say this explicitly when a uniqueness metric looks alarming.

---

## 7. 🔴 The coupling trap

**"Safe to delete because it's duplicated" is a conditional claim, and the
condition is that the duplicate survives.**

When folder A is backed up only inside folder B, A and B are one decision, not
two. Delete both and the data is gone — and the labels will have told the user it
was safe right up until it wasn't.

Rules:

- Compute **where** the twins live, never just **how many** there are.
- Encode the dependency in the folder names. A flat "delete pile" hides it.
- **Recompute after every structural change.** A pairing computed before a split
  or a deletion goes stale immediately — in the source precedent, 59% of one
  folder's backup was destroyed by an unrelated deletion, silently flipping it
  from "fully redundant" to "single copy."
- Watch for backups in unexpected places: a Windows `$RECYCLE.BIN` that was never
  emptied is a real backup of everything deleted into it.

**And the meta-point that dissolves most of this:** two copies on one drive were
never two copies. One failure takes both. Coupling logic protects redundancy that
doesn't survive the only scenario it exists for. Once a genuine second device
exists, the whole framework collapses — which is the argument for doing that
first.

---

## 8. Dig before deleting any "system image"

Consumer backup tools nest. The source precedent found, three levels down inside
what looked like a dead Windows PC backup, a complete backup of the user's own
previous MacBook — 37,441 photographs and 21 GB of GoPro footage that existed
nowhere else, inside a 399 GB folder recommended for wholesale deletion.

Before approving deletion of any large machine backup:

1. List every top-level directory with size.
2. Filter for **user-content extensions** (images, video, documents, CAD/design)
   that have no twin elsewhere.
3. Show the largest non-system unique files by path.

If the answer is "160 GB of game ISOs and 34 GB of photographs," the correct
action is to **invert** — extract the keepers, then delete the remainder — not to
approve or refuse the block.

---

## 9. Filesystem realities

**exFAT** (the default on any cross-platform drive) is the worst case and the most
common:

- **No journal.** An interrupted write can corrupt the directory table — the index
  that knows where everything is. This is why reorganization is dangerous and why
  moves should be coarse-grained (one directory rename, not 24,853 file moves).
- **Cluster slack.** `du` (allocated) exceeds summed file sizes (apparent),
  proportional to *file count*. Expect ~120 KB/file on a 1 TB volume. Consequence
  worth telling the user: **deleting many small files frees more space than their
  listed sizes suggest.**
- **`uchg`.** Windows read-only attributes surface as the BSD immutable flag.
  macOS `chflags nouchg` does **not** work through the fskit exFAT driver — such
  files are unmovable by script. Log and leave them.
- **AppleDouble.** `._` sidecar files appear beside everything macOS touches.
  Exclude them from counts or the numbers won't reconcile.
- **`.Trashes`.** Finder delete on an external volume frees **nothing** until the
  Trash is emptied. Tell the user this before they delete, and again when free
  space doesn't move. Agents typically cannot read `.Trashes` (TCC) — "Operation
  not permitted" there is a permission boundary, not damage.

**Diagnostic discipline:** entries missing while allocated space is unchanged
looks like corruption and is almost always the trash. Check the boring explanation
before raising the alarm.

---

## 10. Script hygiene

- **Log and continue; never abort.** A single unmovable file must not kill a
  7,000-file operation.
- **`shutil.move` silently falls back to copy-then-delete** when rename fails. If
  the delete then fails, the file exists in **both** places. Detect the pattern —
  destination exists at identical size — and resolve it rather than stacking
  another copy.
- **Preserve relative sub-paths inside category folders.** Flattening 5,000 JPEGs
  into one directory causes silent overwrites on name collision.
- **Never overwrite on a size mismatch.** Skip and log.
- **`rmdir` only** for cleanup — it physically cannot remove a directory with
  contents, which makes it safe where `rm -r` is not.
- Dry-run first, print the plan, then execute.

### Merging two copies of the same thing

- **Same name + same size** at the destination → true duplicate. **Leave the
  source where it is**; don't move it in. The staging folder then holds exactly
  the redundant residue, which is what the user deletes.
- **Same name + different size** → a genuinely different *version*, and usually
  the most interesting thing in the whole merge. **Keep both, side by side, with
  provenance in the filename** (`Report (PC backup version).docx`). Do **not**
  route them to a `_CONFLICTS/` folder — that is a place nobody opens, and it
  hides the one finding that needed a human. Never overwrite.

### 🔴 Extract-to-a-parallel-tree is a staging step, not an end state

Pulling the "unique" files out of a duplicate folder into `_recovered_X/` beside
the original is safe and fast, and it is **not finished**. It trades a duplicate
for a *fragment*: the same project now lives in the staging copy, the live copy,
and the recovered copy. Three places is worse than two.

Merge into the folder that already exists, or schedule the merge explicitly.

### 🔴 Deletions taken before a merge are provisional

Deleting a file does **not** delete its twins inside a backup you have not yet
processed. In the source precedent, a third party's thesis was identified, staged,
and deleted — then reappeared hours later because the PC backup held its own copy
and a merge pulled it back in.

**Do not treat a deletion as settled until every source has been consumed.** Re-run
the ownership and junk checks *after* the final merge, not only before it.

---

## 11. Year-wise / chronological requests — why there are no year folders

Users asking for a "timeline backup" are usually conflating two things:

- **Chronological organization** — a `2019/ 2020/` tree. An addressing scheme.
- **Versioned backup** — snapshots you can rewind. A safety mechanism.

Build them separately. And check before promising either: **file dates in a
migrated archive are largely fiction.** Every copy through exFAT clobbers creation
dates, so mtime records when it was copied, not when it was made.

**Recommendation: domain-primary, time-secondary in the filesystem; the timeline
lives in the vault**, which has `Time/`, Dataview and links and is genuinely
good at time. The filesystem is good at bytes.

Note also that accidental timelines already exist and are worth keeping — a thesis
folder of `REVIEW-1 … REVIEW-5 … FINAL SUBMISSION` is a real record of the work
changing. **Keep-value and scarcity-risk are different axes:** milestones may be
well-backed-up while the messy working folder is the single copy.

### 🔴 Standing ruling — One Touch drive, 2026-08-12

**Devang asked for the drive to be organised "year wise" AND for work / academic /
personal separation. Two axes, one top level.** Offered as an explicit choice with
the date problem stated. **He chose category-only — no year folders.**

- `DEVANG/{Academic, Work, Personal}` · `AR.DEV/` (future) · `FAMILY/` · `MOVIES/`
  · one folder per outside organisation
- Rationale: retrieval matches how he searches; projects spanning years (thesis
  2020–23, internship 2022) stay whole; and `Time/` + Dataview in the vault are
  built for time in a way a folder tree is not.

**If you are an agent looking at that drive wondering why a "year-wise" request
produced no year folders — this is why. Do not "fix" it.** Full record:
`System/memory.md` §3, 2026-08-12; `System/sync-log.md` 2026-08-12 (6).

---

## 12. Anti-patterns

- Recommending deletion of a folder whose contents haven't been enumerated.
- Reporting a redundancy percentage without saying where the twins live.
- Treating a folder named `cache`, `backup`, `temp` or `AppData` as disposable
  without checking. Mailboxes, message stores and credential databases live there.
- Letting the user delete "safe" items and their only backup in the same session
  without flagging the order.
- Presenting size-match evidence as proof.
- Celebrating reclaimed space as if it addressed the backup problem. It doesn't.

---

## 13. Deliverables

1. `manifest.csv` — size, mtime, path for every file
2. A triage sheet — per-folder rollup + file-level SAFE/ONLY-COPY detail
3. Staged buckets with self-documenting names and a `README.md` **on the drive**,
   so the structure explains itself without this conversation
4. An `UNDO.sh` per structural operation
5. A closing statement of what still has **no second copy** — because that number
   is the point, and deleting things never changes it

---

## Links

- Third_Party_Data_Protocol — when the archive contains someone else's data
- Investigate_Protocol — when the numbers don't reconcile
- writing-rules — quality gate on any delivered report
