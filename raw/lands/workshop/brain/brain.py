#!/usr/bin/env python3
"""brain.py — deterministic retrieval layer for a Markdown vault.
Zero-LLM lookup: keyword scoring over a prebuilt index, section-level
extraction, one-hop wikilink pointer following.

Usage:
  python3 System/Brain/brain.py index            # (re)build index.json
  python3 System/Brain/brain.py "your query"     # search (auto-reindexes if stale)
  python3 System/Brain/brain.py "query" --full   # print full best sections
  python3 System/Brain/brain.py "query" --json   # machine-readable output

Protocol for AI agents (see claude.md §4): run this BEFORE any Grep/Glob
sweep of the vault. Open only the file:line ranges it returns.
"""
import os, re, sys, json, time, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(os.path.dirname(HERE))
INDEX = os.path.join(HERE, "index.json")
EXCLUDE = {".obsidian", "graphify-out", ".git", "node_modules", "Brain"}

# IO-F25, 2026-08-28. EXCLUDE above is a directory-name set and knows nothing
# about .gitignore, so for 51 days build_index() walked every fenced folder in
# the vault and wrote what it found into index.json — which was tracked and
# pushed. A fence protects the folder, not the derivatives of the folder.
#
# Fenced files are now dropped from the index. The authority is `git
# check-ignore`, not a hand-rolled matcher: nested .gitignore files, negations
# and rule precedence are exactly the cases a reimplementation gets wrong, and
# getting one wrong here silently re-opens the leak.
#
# When git cannot answer, this FAILS CLOSED onto the list below rather than
# indexing everything. The list is a floor, not a substitute — it is the
# directory-shaped rules from .gitignore that carry identity, financial or
# third-party data, and it will drift. Keep git as the real answer.
FENCED_FALLBACK = (
    # Folders that must never be indexed if git cannot be asked. Replace with your own.
    "_private/", "people/",
)


def gitignored(paths):
    """Set of paths git considers ignored. None if git could not be asked."""
    if not paths:
        return set()
    # -z is not optional. Without it git applies core.quotePath and returns
    # non-ASCII paths quoted and octal-escaped ("...Some Name
    # \342\200\224 Profile.md"), which then fails to match the raw path and
    # silently re-admits the file. Caught 2026-08-28 by checking the fence
    # instead of trusting the exclusion count: 38 reported excluded, 15 fenced
    # files still in the index, every one of them containing an em dash.
    # In this vault that punctuation is the house style, so the bug hit
    # precisely the notes it most mattered for.
    try:
        p = subprocess.run(
            ["git", "-C", VAULT, "check-ignore", "-z", "--stdin"],
            input="\0".join(paths), stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, universal_newlines=True, timeout=60)
    except Exception:
        return None
    # 0 = at least one ignored, 1 = none ignored. Anything else (128 = not a
    # repo, git missing) is not an answer and must not be read as "none".
    if p.returncode not in (0, 1):
        return None
    return set(x for x in p.stdout.split("\0") if x)
STOP = set("""a an the and or of in on to for with is are was were be been do does did done
which what when where who whom why how i we you he she it they this that these those my our your
did use used using from as at by not no it's its if then than there here also just can could
should would will shall may might must have has had get got make made let lets do don't""".split())

def tokenize(s):
    return [t for t in re.findall(r"[a-z0-9][a-z0-9\-\./]*", s.lower()) if t not in STOP and len(t) > 1]

def scan():
    files = []
    for root, dirs, names in os.walk(VAULT):
        dirs[:] = [d for d in dirs if d not in EXCLUDE and not d.startswith("_private")]
        for n in names:
            if n.endswith(".md"):
                files.append(os.path.relpath(os.path.join(root, n), VAULT))

    fenced = gitignored(files)
    if fenced is None:
        fenced = {f for f in files if f.startswith(FENCED_FALLBACK)}
        mode = "FALLBACK LIST (git could not be asked — this is a floor, not the fence)"
    else:
        mode = "git check-ignore"
    kept = [f for f in files if f not in fenced]
    # Never drop files silently. A count that quietly goes to zero is how a
    # broken fence looks exactly like a working one.
    print("index: %d md files, %d fenced and excluded via %s"
          % (len(files), len(fenced), mode), file=sys.stderr)
    return kept

def build_index():
    idx = {"built": time.time(), "files": {}}
    for rel in scan():
        p = os.path.join(VAULT, rel)
        try:
            txt = open(p, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        lines = txt.splitlines()
        headings = [[re.sub(r"^#+\s*", "", l).strip(), i + 1] for i, l in enumerate(lines) if re.match(r"^#{1,6}\s", l)]
        tags = list(set(re.findall(r"#([\w/\-]+)", txt)))
        fm = ""
        if txt.startswith("---"):
            m = re.match(r"---\n(.*?)\n---", txt, re.S)
            if m: fm = m.group(1)
        tf = {}
        for t in tokenize(txt):
            tf[t] = tf.get(t, 0) + 1
        kw = dict(sorted(tf.items(), key=lambda x: -x[1])[:60])
        parts = rel.split(os.sep)
        dept = parts[0] if len(parts) > 1 else "Root"
        if dept == "Efforts" and len(parts) > 2: dept = "Work/" + parts[1]
        idx["files"][rel] = {
            "title": os.path.splitext(os.path.basename(rel))[0],
            "dept": dept, "mtime": os.path.getmtime(p),
            "headings": headings, "tags": tags,
            "fm": fm[:500], "kw": kw, "nlines": len(lines),
        }
    json.dump(idx, open(INDEX, "w"), separators=(",", ":"))
    return idx

def load_index():
    if not os.path.exists(INDEX):
        return build_index()
    idx = json.load(open(INDEX))
    built = idx.get("built", 0)
    for rel in scan():
        p = os.path.join(VAULT, rel)
        if rel not in idx["files"] or os.path.getmtime(p) > built:
            return build_index()
    return idx

def score_file(q, rel, meta):
    s = 0.0
    title_toks = tokenize(meta["title"])
    path_l = rel.lower()
    fm_l = meta["fm"].lower()
    head_tok = set()
    for h, _ in meta["headings"]:
        head_tok.update(tokenize(h))
    for t in q:
        if t in title_toks: s += 6
        elif t in path_l: s += 2.5
        if t in head_tok: s += 3
        if any(t in tg.lower() for tg in meta["tags"]): s += 4
        if t in fm_l: s += 2
        s += min(meta["kw"].get(t, 0), 3) * 1.0
    if len(q) > 1 and all(t in title_toks for t in q): s += 5
    return s

def best_section(q, rel, meta):
    p = os.path.join(VAULT, rel)
    try:
        lines = open(p, encoding="utf-8", errors="ignore").read().splitlines()
    except Exception:
        return None
    hs = meta["headings"]
    if not hs:
        return {"heading": "(top)", "start": 1, "end": min(15, len(lines)), "text": "\n".join(lines[:15])}
    best, bscore = None, -1
    for i, (h, ln) in enumerate(hs):
        htok = set(tokenize(h))
        sc = sum(3 for t in q if t in htok)
        end = hs[i + 1][1] - 1 if i + 1 < len(hs) else len(lines)
        body = "\n".join(lines[ln:end]).lower()
        sc += sum(min(body.count(t), 2) for t in q)
        if sc > bscore:
            bscore, best = sc, (h, ln, end)
    h, ln, end = best
    end = min(end, ln + 40)
    return {"heading": h, "start": ln, "end": end, "text": "\n".join(lines[ln - 1:end])}

def follow_pointer(sec, idx, q):
    if sec and len(sec["text"]) < 240:
        m = re.search(r"\[\[([^\]\|#\n]+)", sec["text"])
        if m:
            name = m.group(1).strip()
            for rel, meta in idx["files"].items():
                if meta["title"] == name:
                    s2 = best_section(q, rel, meta)
                    if s2: return rel, s2
    return None

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if not args:
        print(__doc__); return
    if args[0] == "index":
        idx = build_index()
        print(f"indexed {len(idx['files'])} files -> {INDEX}"); return
    q = tokenize(" ".join(args))
    idx = load_index()
    ranked = sorted(((score_file(q, r, m), r) for r, m in idx["files"].items()), reverse=True)
    hits = [(s, r) for s, r in ranked[:5] if s > 3]
    out = []
    for s, rel in hits:
        sec = best_section(q, rel, idx["files"][rel])
        entry = {"score": round(s, 1), "file": rel, "heading": sec["heading"],
                 "lines": f"{sec['start']}-{sec['end']}", "snippet": sec["text"][:1200 if "--full" in flags else 320]}
        ptr = follow_pointer(sec, idx, q)
        if ptr:
            rel2, s2 = ptr
            entry["pointer"] = {"file": rel2, "heading": s2["heading"], "lines": f"{s2['start']}-{s2['end']}",
                                "snippet": s2["text"][:1200 if "--full" in flags else 320]}
        out.append(entry)
    if "--json" in flags:
        print(json.dumps(out, indent=1)); return
    if not out:
        print("NO_HIT — fall back to Grep/Glob."); return
    for i, e in enumerate(out, 1):
        print(f"\n{i}. [{e['score']}] {e['file']}  §{e['heading']}  (lines {e['lines']})")
        print("   " + e["snippet"].replace("\n", "\n   "))
        if "pointer" in e:
            p = e["pointer"]
            print(f"   ↳ pointer → {p['file']} §{p['heading']} (lines {p['lines']})")
            print("     " + p["snippet"].replace("\n", "\n     "))

if __name__ == "__main__":
    main()
