---
name: third-party-data
description: Devang Chawhan's protocol for another person's data found in his possession — colleague laptops, family machine backups, shared drives, inherited hardware. Use the moment someone else's files surface during an archive or drive triage. Metadata only, never contents, until Devang rules on it.
---

# Skill Map — Third-Party Data Protocol

> **What this is.** What to do when you find, in Devang's possession, a substantial
> quantity of data that belongs to somebody else — an old office server dump, a
> family member's machine backup, a shared drive, an inherited laptop.
>
> **The core move:** classify by **ownership**, decided from metadata, and never by
> reading the contents. Sifting through someone's files to decide what to do with
> them is the harm you were trying to avoid.

---

## 1. When to invoke

Trigger whenever an archive contains a folder that is:

- Named for a person who is not Devang (`SWARNIT`, `USSAMA`, `anush`, `dheeraj`)
- A user profile, mailbox, or machine backup belonging to someone else
- Office/firm project data retained after an internship or job ended
- A shared or family device backup

Invoke **alongside** Archive_Triage_Protocol, not instead of it. It governs
the "not yours" bucket that protocol produces.

---

## 2. The identification rule

Establish ownership from **paths, filenames and folder names only.** These are
cheap, reliable, and require opening nothing:

- Top-level folder names matching person names
- A filename containing an email address — the single most decisive signal
- Windows user-profile shape (`Users/<name>/AppData`, `Desktop`, `Pictures`)
- Firm/project naming conventions foreign to Devang's own work

**Do not open documents, photos, or messages to work out whose they are.** If
metadata is genuinely insufficient, report that and ask — do not read further.

A useful mechanical test for "is any of this actually mine": count paths
containing the user's own name. Zero out of 24,853 is an answer.

---

## 3. Never hand-triage another person's data

The instinct is to go through it file by file and keep the good parts. Refuse
this, and say why: **the only way to hand-triage a personal archive is to read
it.** The remedy becomes the disease.

Correct approach:

1. Classify the **whole folder** by ownership. One decision, not thousands.
2. Sort by **file type**, which requires only extensions.
3. Surface aggregate shape — "27 PSDs totalling 12 GB, 84 DWGs" — never content.

---

## 4. Extract sensitive stores BEFORE any bulk action

Personal data hides inside folders that read as disposable. Before any bulk
delete of a `cache`, `AppData`, or `Library` tree, scan by extension and path for:

| Signal | What it is |
|---|---|
| `*.ost`, `*.pst` | Complete Outlook mailbox — every message, attachment, contact |
| `*.mbox`, `Mail/` | Mail archives |
| `WhatsApp*`, `Signal*`, `Telegram*` | Message stores |
| `Login Data`, `key4.db`, `logins.json` | **Credential databases** |
| `History`, `places.sqlite`, `Cookies` | Browsing history |
| Photo library bundles | Personal media |

Move each into a folder whose name states the rule — e.g.
`_SENSITIVE_do_not_bulk_delete/` — **before** the user acts on the parent. A 5.9 GB
mailbox riding along inside "26 GB of browser cache" is exactly the accident this
prevents.

---

## 5. 🔴 The deletion asymmetry

The default assumption — deleting is risky, keeping is safe — **inverts** for
other people's personal data.

- **Keeping** a credentials database, mailbox, or message store belonging to
  another adult, on a drive that travels, is an ongoing exposure for both parties.
- **Deleting** the cache/credentials layer is the *protective* act. It reduces what
  the user is responsible for.

But this asymmetry applies only to the **disposable layer**. It does not extend to
their creative or professional work:

- **Portfolio, project and creative files** may be the last surviving copy, and
  destroying them is not Devang's to do.
- The split is usually obvious by type: caches and credentials go, `.psd`/`.dwg`/
  `.rvt`/photos stay pending a conversation.

---

## 6. The decision is not Devang's alone

State this plainly rather than optimising a filing structure around it. Both
keeping and deleting have consequences for a third party who hasn't been asked.

Convert the standing ambiguity into a **concrete, sendable ask** — that is the
deliverable:

> "I found your old Windows profile on the family drive — your ArchiCAD and
> Photoshop work, about 12 GB of sheets, plus photos. Want me to send it over?
> There's also an old mailbox and browser data I'd rather delete than keep."

Specific beats vague: naming the actual contents lets them answer in one message.

Never draft this in JUGHEAD's voice — outbound text is Devang's own
(Devang_Email_Tone_Protocol).

---

## 7. Hard rules while it sits unresolved

1. **Nothing leaves the folder** — no sending, uploading, publishing, or syncing.
   This includes Devang's own cloud accounts. Moving someone's mailbox into iCloud
   to "keep it safe" is still moving it somewhere they didn't agree to.
2. **Nothing is deleted** without the owner's word, except where §5's disposable
   layer applies and Devang has decided.
3. **No profile-building.** Do not aggregate browsing history, logins, notes, or
   metadata into a picture of the person. If such data is encountered while doing
   something else, do not read it and do not report its contents.
4. **No content summarisation.** Existence and aggregate shape may be reported.
   Contents may not.

---

## 8. Leave an agent brief in the folder

Any folder holding third-party data gets a `CLAUDE.md` whose **§0 is a
non-negotiable handling block above everything else**, stating:

- Whose data it is, where it came from, and when it was recovered
- The §7 hard rules, explicitly
- Which sub-folder is off-limits and why
- Which sub-folder is the irreplaceable one worth protecting
- That the keep/return/delete question is unresolved and whose call it is

The point is that the *next* agent — or the same one in six months — inherits the
constraints without inheriting the conversation.

⚠️ **Naming caution.** A `CLAUDE.md` loads as directory-scoped instructions for
any agent working in that folder, including Devang's own. If the file also carries
a persona (Persona_Construction_Protocol), that persona will replace JUGHEAD
for sessions opened there. Flag this consequence explicitly; if it is unwanted,
name the file something inert instead.

---

## Links

- Archive_Triage_Protocol — the parent procedure
- Persona_Construction_Protocol — if the folder gets a persona
- Devang_Email_Tone_Protocol — for the §6 ask
- Identity_OS_Protocol — threat/exposure framing
