#!/usr/bin/env python3
"""Leak scan: block names and private details before anything leaves this machine.

The block list lives OUTSIDE the repo, because a public list of private names would be the leak.
Default path below; override with PLUS_THIS_DENYLIST. A missing list fails closed.

List format, one entry per line:
  term        case-insensitive, whole word
  cs:Term     case-sensitive, whole word (for short words like a three-letter name)
  # comment

Built-in checks need no list: e-mail addresses other than the public one, and absolute home paths.

  python3 tools/leak_scan.py             scan the repo; exit 1 on any hit
  python3 tools/leak_scan.py --selftest  prove the matcher works
"""
import os, pathlib, re, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT = pathlib.Path.home() / 'Desktop/AR.DEV/Genesis/PRODIGAL SON/private/denylist.txt'
PUBLIC_EMAIL = 'devangchawhan2@gmail.com'
# Exact strings Devang ruled public on 2026-12-16 even though the block list would catch them.
ALLOWED_STRINGS = [PUBLIC_EMAIL, 'https://100x-campus.vercel.app/']
ALLOWED = re.compile('|'.join(re.escape(s) for s in ALLOWED_STRINGS), re.I)
SKIP_DIRS = {'.git', 'node_modules', '__pycache__', 'private', 'qa', '.claude'}  # private/ and qa/ are gitignored
SKIP_FILES = {'site/config.json', 'tools/leak_scan.py'}  # the scanner holds its own test fixtures
EMAIL = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
HOME = re.compile(r'(?<![\w.-])/(Users|home)/[A-Za-z0-9_.-]+')  # not .../news/home/... inside a URL


def load(path):
    rules = []
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        cs = line.startswith('cs:')
        term = line[3:] if cs else line
        rules.append((term, re.compile(r'(?<![\w])' + re.escape(term) + r'(?![\w])', 0 if cs else re.I)))
    return rules


def binary_metadata(p):
    """Phone photos carry EXIF (camera, time, often GPS) and iPhone videos carry a location atom.
    Strip them before publishing: re-encode with ffmpeg, which drops both."""
    b = p.read_bytes()
    found = []
    if p.suffix.lower() in ('.jpg', '.jpeg', '.heic', '.png', '.tif', '.tiff') and (b'Exif\x00\x00' in b or b'eXIf' in b):
        found.append('EXIF block')
    if p.suffix.lower() in ('.mp4', '.mov', '.m4v') and (b'\xa9xyz' in b or b'com.apple.quicktime.location' in b):
        found.append('location atom')
    return found


def scan(root, rules):
    hits = []
    for p in sorted(root.rglob('*')):
        rel = p.relative_to(root).as_posix()
        if not p.is_file() or set(p.relative_to(root).parts) & SKIP_DIRS or rel in SKIP_FILES:
            continue
        try:
            text = p.read_text(encoding='utf-8')
        except (UnicodeDecodeError, OSError):
            hits += [(rel, 0, f'metadata: {why}') for why in binary_metadata(p)]
            continue
        for n, line in enumerate(text.splitlines(), 1):
            bare = ALLOWED.sub(' ', line)  # strings Devang ruled public, 2026-12-16
            for term, rx in rules:
                if rx.search(bare):
                    hits.append((rel, n, term))
            for m in EMAIL.finditer(line):
                if m.group(0).lower() != PUBLIC_EMAIL and not m.group(0).startswith('git@') and not m.group(0).endswith('@users.noreply.github.com'):
                    hits.append((rel, n, 'e-mail ' + m.group(0)))
            if HOME.search(line):
                hits.append((rel, n, 'home path'))
    return hits


def selftest():
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        (d / 'deny.txt').write_text('# test\nAcme Corp\ncs:Bo\n')
        (d / 'a.md').write_text('Met Acme corp today.\nBo said hi. bo is fine. Bob is fine.\nmail me: x@y.com or devangchawhan2@gmail.com.\n/Users/someone/file\n')
        got = [(f, n, t) for f, n, t in scan(d, load(d / 'deny.txt')) if f == 'a.md']
        want = [('a.md', 1, 'Acme Corp'), ('a.md', 2, 'Bo'), ('a.md', 3, 'e-mail x@y.com'), ('a.md', 4, 'home path')]
        assert got == want, got
        (d / 'phone.jpg').write_bytes(b'\xff\xd8\xff\xe1\x00\x10Exif\x00\x00MM\x00*\xff\xd9')
        (d / 'clean.jpg').write_bytes(b'\xff\xd8\xff\xe0\x00\x10JFIF\x00\xff\xd9')
        (d / 'walk.mp4').write_bytes(b'\x00\x00\x00\x18ftypisom\xa9xyz\x00\x12+40.7-074.0/')
        got = sorted((f, t) for f, _, t in scan(d, []) if f != 'a.md' and f != 'deny.txt')
        assert got == [('phone.jpg', 'metadata: EXIF block'), ('walk.mp4', 'metadata: location atom')], got
    print('selftest ok')


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        selftest(); sys.exit(0)
    path = pathlib.Path(os.environ.get('PLUS_THIS_DENYLIST', DEFAULT))
    if not path.exists():
        print(f'leak scan: block list not found at {path}. Failing closed.', file=sys.stderr)
        sys.exit(2)
    rules = load(path)
    hits = scan(ROOT, rules)
    for f, n, t in hits:
        print(f'{f}:{n}: {t}')
    print(f'leak scan: {len(rules)} terms, {len(hits)} hits', file=sys.stderr)
    sys.exit(1 if hits else 0)
