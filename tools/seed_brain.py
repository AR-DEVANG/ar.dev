#!/usr/bin/env python3
"""One-time seed: plus-this → this repo's brain. Standard library only.

Copies plus-this lands into raw/ unchanged, and writes one wiki/work/<id>.md per plus-this project
from its README front matter. After this runs once, wiki/ is the source of truth; edit it, not plus-this.

  python3 tools/seed_brain.py [path to plus-this]      default ~/Dev/plus-this
  python3 tools/seed_brain.py --force                  overwrite wiki pages that already exist
"""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
args = [a for a in sys.argv[1:] if not a.startswith('--')]
SRC = pathlib.Path(args[0]) if args else pathlib.Path.home() / 'Dev/plus-this'
FORCE = '--force' in sys.argv

GOAL = {'site-record': 'A', 'care': 'B', 'triad': 'C', 'workshop': 'W'}
ORDER = {'umbrella': 1, 'site-truth': 2, 'capture-economics': 3, 'room-scan': 4, 'building-twin': 5,
         'noahs-ark': 1, 'triad-phase-1': 1,
         'agent-skills': 1, 'brain-retriever': 2, 'zones': 3, 'hex-map': 4, 'evidence-radar': 5}
LINKS = {  # artifacts that sit with a project; paths are relative to site/
    'umbrella': ['The film page | work/umbrella/', 'Spatial prototype (v2) | work/umbrella-v2/'],
    'site-truth': ['Decision brief | work/site-truth-brief/', 'Customer map | work/spatial-customer-map/',
                   'Finance walkthrough | work/spatial-finance/'],
    'hex-map': ["Explorer's Map | work/explorers-map/"],
}
IMAGE = {'umbrella': 'media/umbrella/poster.jpg'}
SKIP = {'.claude', '.DS_Store', '__pycache__'}


def front(text):
    """Split YAML-ish front matter: scalars, [a, b] lists, and '- item' block lists."""
    m = re.match(r'---\n(.*?)\n---\n?(.*)', text, re.S)
    meta, body, key = {}, m.group(2), None
    for line in m.group(1).splitlines():
        if re.match(r'\s+- ', line) and key:
            meta.setdefault(key, []).append(line.split('- ', 1)[1].strip())
        elif ':' in line and not line.startswith(' '):
            key, val = (s.strip() for s in line.split(':', 1))
            if val.startswith('[') and val.endswith(']'):
                meta[key] = [v.strip() for v in val[1:-1].split(',') if v.strip()]
            elif val:
                meta[key] = val[1:-1] if len(val) > 1 and val[0] == val[-1] and val[0] in '"\'' else val
    return meta, body


def copytree(src, dst):
    for p in src.rglob('*'):
        if any(part in SKIP for part in p.relative_to(src).parts) or p.is_dir():
            continue
        out = dst / p.relative_to(src)
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, out)


def main():
    raw = ROOT / 'raw'
    copytree(SRC / 'lands', raw / 'lands')
    for f in ('AGENTS.md', 'CONTRIBUTING.md', 'PLUSSED.md'):
        (raw / 'plus-this').mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC / f, raw / 'plus-this' / f)
    for f in ('LICENSE', 'LICENSE-docs.md'):
        if not (ROOT / f).exists():
            shutil.copy2(SRC / f, ROOT / f)
    media = ROOT / 'site/media/umbrella'
    media.mkdir(parents=True, exist_ok=True)
    for p in (SRC / 'media/umbrella').glob('*.jpg'):
        shutil.copy2(p, media / p.name)

    out = ROOT / 'wiki/work'
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for readme in sorted((SRC / 'lands').glob('*/*/README.md')):
        meta, body = front(readme.read_text())
        pid = meta['id']
        page = out / f'{pid}.md'
        if page.exists() and not FORCE:
            continue
        rel = readme.relative_to(SRC).as_posix()
        first = next((b.strip() for b in body.split('\n\n') if b.strip() and not b.strip().startswith(('#', '|', '```', '!['))), '')
        lines = ['---', f'id: {pid}', f"title: {meta['title']}", f"goal: {GOAL[meta['land']]}",
                 f"order: {ORDER.get(pid, 9)}", f"fields: [{', '.join(meta.get('fields', []))}]",
                 f"status: {meta['status']}", f"one_line: {meta['one_line']}", f"updated: {meta['updated']}"]
        if pid in IMAGE:
            lines.append(f'image: {IMAGE[pid]}')
        if pid in LINKS:
            lines.append('links:')
            lines += [f'  - {l}' for l in LINKS[pid]]
        lines += [f'raw: raw/{rel}', '---', '', f"# {meta['title']}", '', meta['one_line'], '', first, '',
                  f"**State:** {meta['status']}.", '', '## Open questions', '']
        lines += [f'- {q}' for q in meta.get('open_questions', [])]
        if meta.get('looking_for'):
            lines += ['', '## Looking for', ''] + [f'- {q}' for q in meta['looking_for']]
        if meta.get('not_in_scope'):
            lines += ['', '## Not in scope', '', meta['not_in_scope']]
        lines += ['', '## Give feedback', '', f"- Dream it: {meta.get('dream_it', '')}",
                  f"- Build it: {meta.get('build_it', '')}", f"- Break it: {meta.get('break_it', '')}",
                  '', f'Full record: [{rel}](../../raw/{rel})', '']
        page.write_text('\n'.join(lines))
        made.append(pid)
    print(f'raw/: copied lands from {SRC}; wiki/work: wrote {len(made)} pages: {", ".join(made)}')


if __name__ == '__main__':
    main()
