#!/usr/bin/env python3
"""Build devangchawhan.com from the brain. Standard library only, no network.

The brain:  index.md (generated) · wiki/goals/*.md · wiki/work/*.md · raw/ (source records)
Writes:     site/index.html        the human page: src/page.html with src/site.css and src/site.js inlined
            site/ai/index.html     the agent page: the same work as markdown links, plus "ask" buttons
            site/llms.txt          index for language models (llmstxt.org shape)
            site/llms-full.txt     every wiki page in one file: the whole corpus an assistant needs
            site/wiki/**.md        the wiki, served as plain markdown
            index.md               the brain's own index, one line per page

  python3 build.py           build
  python3 build.py --check   validate the wiki only; write nothing
"""
import html, json, pathlib, re, shutil, struct, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent
SITE_URL = 'https://devangchawhan.com'
REPO = 'https://github.com/AR-DEVANG/ar.dev'
EMAIL = 'devangchawhan2@gmail.com'
LINKEDIN = 'https://www.linkedin.com/in/devang-chawhan/'
FIELDS = [('BE', 'Built environment'), ('XR', 'XR & spatial'), ('HC', 'Health & care'),
          ('AI', 'AI & agents'), ('SD', 'Sensing & drones'), ('SC', 'Strategy & capital')]
FIELD_NAME = dict(FIELDS)
WORK_REQUIRED = ['id', 'title', 'goal', 'order', 'fields', 'status', 'one_line', 'updated']
ASK = ('Read {url}/llms-full.txt. It is the portfolio of Devang Chawhan, written by him. '
       'Answer using only that text, and name the page each answer comes from; if it is not there, say so. '
       'My question: ')
ASSISTANTS = [('Claude', 'https://claude.ai/new?q='), ('ChatGPT', 'https://chatgpt.com/?q='),
              ('Perplexity', 'https://www.perplexity.ai/search?q=')]
esc = lambda s: html.escape(str(s), quote=True)


# ---------- reading the brain ----------
def front(text):
    m = re.match(r'---\n(.*?)\n---\n?(.*)', text, re.S)
    if not m:
        raise ValueError('no front matter')
    meta, key = {}, None
    for line in m.group(1).splitlines():
        if re.match(r'\s+- ', line) and key:
            meta.setdefault(key, []).append(line.split('- ', 1)[1].strip())
        elif ':' in line and not line.startswith(' '):
            key, val = (s.strip() for s in line.split(':', 1))
            if val.startswith('[') and val.endswith(']'):
                meta[key] = [v.strip() for v in val[1:-1].split(',') if v.strip()]
            elif val:
                meta[key] = val[1:-1] if len(val) > 1 and val[0] == val[-1] and val[0] in '"\'' else val
    return meta, m.group(2).strip()


def load():
    goals, work, errors = {}, [], []
    for p in sorted((ROOT / 'wiki/goals').glob('*.md')):
        meta, body = front(p.read_text())
        goals[meta['key']] = dict(meta, body=body, path=p.relative_to(ROOT).as_posix(), order=int(meta['order']))
    for p in sorted((ROOT / 'wiki/work').glob('*.md')):
        meta, body = front(p.read_text())
        rel = p.relative_to(ROOT).as_posix()
        for k in WORK_REQUIRED:
            if k not in meta:
                errors.append(f'{rel}: missing {k}')
        if meta.get('goal') not in goals:
            errors.append(f'{rel}: unknown goal {meta.get("goal")}')
        for f in meta.get('fields', []):
            if f not in FIELD_NAME:
                errors.append(f'{rel}: unknown field {f}')
        if meta.get('image') and not (ROOT / 'site' / meta['image']).is_file():
            errors.append(f'{rel}: image not found site/{meta["image"]}')
        if meta.get('image') and not meta.get('image_alt'):
            errors.append(f'{rel}: image without image_alt')
        links = []
        for raw in meta.get('links', []):
            label, _, href = (s.strip() for s in raw.partition('|'))
            if not href.startswith('http') and not (ROOT / 'site' / href.split('#')[0]).exists():
                errors.append(f'{rel}: link target not built yet: site/{href}')
            links.append((label, href))
        meta.update(links=links, body=body, path=rel, order=int(meta.get('order', 9)))
        work.append(meta)
    work.sort(key=lambda w: (goals.get(w['goal'], {}).get('order', 99), w['order'], w['title']))
    return goals, work, errors


# ---------- images ----------
def size(path):
    b = path.read_bytes()
    if path.suffix == '.svg':
        m = re.search(rb'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"', b)
        return (round(float(m.group(1))), round(float(m.group(2)))) if m else (1200, 800)
    if b[:4] == b'RIFF' and b[8:12] == b'WEBP':
        kind = b[12:16]
        if kind == b'VP8X':
            return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
        if kind == b'VP8L':
            bits = int.from_bytes(b[21:25], 'little')
            return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
        return struct.unpack('<H', b[26:28])[0] & 0x3FFF, struct.unpack('<H', b[28:30])[0] & 0x3FFF
    i = 2
    while i < len(b):  # JPEG: walk to the SOF marker
        if b[i] != 0xFF:
            i += 1; continue
        marker = b[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack('>HH', b[i + 5:i + 9]); return w, h
        i += 2 + struct.unpack('>H', b[i + 2:i + 4])[0]
    raise ValueError(f'cannot size {path}')


# ---------- the human page ----------
def link_html(label, href):
    ext = href.startswith('http')
    attrs = ' target="_blank" rel="noopener"' if ext else ''
    return f'<li><a href="{esc(href)}"{attrs}>{esc(label)}{" ↗" if ext else " →"}</a></li>'


def card(w, n):
    media = ''
    if w.get('image'):
        wd, ht = size(ROOT / 'site' / w['image'])
        cls = ' svg' if w['image'].endswith('.svg') else ''
        media = (f'<figure class="card-media{cls}"><img src="{esc(w["image"])}" width="{wd}" height="{ht}" '
                 f'alt="{esc(w["image_alt"])}" loading="lazy" decoding="async"></figure>')
    tags = ''.join(f'<span class="tag" title="{esc(FIELD_NAME[f])}">{f}</span>' for f in w['fields'])
    links = ''.join(link_html(l, h) for l, h in w['links'])
    links += f'<li><a class="md" href="{esc(w["path"])}">{esc(w["id"])}.md</a></li>'
    note = f'<p class="note">{esc(w["image_note"])}</p>' if w.get('image_note') else ''
    return (f'<li class="card" id="w-{esc(w["id"])}" data-fields="{" ".join(w["fields"])}"><article class="card-body">{media}'
            f'<p class="meta"><span>{w["goal"]}·{n:02d}</span><span class="tags">{tags}</span><span>updated {esc(w["updated"])}</span></p>'
            f'<h3>{esc(w["title"])}</h3><p>{esc(w["one_line"])}</p><p class="status">{esc(w["status"][:1].upper() + w["status"][1:])}.</p>'
            f'{note}<ul class="links">{links}</ul></article></li>')


def spine(goals, work):
    out = []
    for g in sorted(goals.values(), key=lambda g: g['order']):
        items = [w for w in work if w['goal'] == g['key']]
        if not items:
            continue
        label = f'Goal {g["key"]}' if g['key'] in 'ABC' else g['title']
        out.append(f'<section class="goal" id="goal-{g["key"]}" aria-labelledby="goal-{g["key"]}-h">'
                   f'<div class="goal-head"><p class="goal-key">{esc(label)} · {len(items)}</p>'
                   f'<h2 id="goal-{g["key"]}-h">{esc(g["title"])}</h2><p>{esc(g["thesis"])}</p></div>'
                   f'<ul class="cards">{"".join(card(w, i + 1) for i, w in enumerate(items))}</ul></section>')
    return '\n'.join(out)


def menu_goals(goals, work):
    rows = []
    for g in sorted(goals.values(), key=lambda g: g['order']):
        n = sum(w['goal'] == g['key'] for w in work)
        if n:
            rows.append(f'<li><a href="#goal-{g["key"]}">{esc(g["title"])}<small>{n}</small></a></li>')
    return ''.join(rows)


def chips():
    return ''.join(f'<button class="chip" type="button" data-field="{c}" data-name="{esc(n)}" aria-pressed="false">'
                   f'<b>{c}</b>{esc(n)}</button>' for c, n in FIELDS)


def human(goals, work):
    page = (ROOT / 'src/page.html').read_text()
    fill = {'CSS': (ROOT / 'src/site.css').read_text(), 'JS': (ROOT / 'src/site.js').read_text(),
            'SPINE': spine(goals, work), 'MENU_GOALS': menu_goals(goals, work), 'CHIPS': chips(),
            'EMAIL': EMAIL, 'LINKEDIN': LINKEDIN, 'REPO': REPO, 'COUNT': str(len(work))}
    for k, v in fill.items():
        page = page.replace('{{' + k + '}}', v)
    assert '{{' not in page, 'unfilled placeholder in src/page.html'
    return page


# ---------- the agent side ----------
def llms(goals, work):
    lines = ['# Devang Chawhan · ar.dev', '',
             '> Architecture, XR, AI agents and sensing work, in three goals: AR/VR in construction, XR for cancer care, '
             'and Triad (handler, dog and drone on one clock). Every page below is plain markdown written by Devang.', '',
             f'Ask about the work: read {SITE_URL}/llms-full.txt, which holds every page in one file. '
             f'Agents giving feedback: read {REPO}/blob/main/AGENTS.md first.', '']
    for g in sorted(goals.values(), key=lambda g: g['order']):
        items = [w for w in work if w['goal'] == g['key']]
        if not items:
            continue
        lines += [f'## {g["title"]}', '', g['thesis'], '']
        lines += [f'- [{w["title"]}]({SITE_URL}/{w["path"]}): {w["one_line"]}' for w in items]
        lines.append('')
    lines += ['## Optional', '', f'- [The brain repository]({REPO}): index.md, wiki/ and raw/ source records',
              f'- [Contact](mailto:{EMAIL}) · [LinkedIn]({LINKEDIN})', '']
    return '\n'.join(lines)


def llms_full(goals, work):
    parts = [f'# Devang Chawhan · ar.dev · the full corpus', '',
             f'Source: {SITE_URL} · built from {REPO} · contact {EMAIL} · {LINKEDIN}',
             'Every section below is one page of the brain. Answer only from this text and cite the page path.', '']
    for g in sorted(goals.values(), key=lambda g: g['order']):
        items = [w for w in work if w['goal'] == g['key']]
        if not items:
            continue
        parts += ['=' * 72, f'## {g["title"]}  ({g["path"]})', '', g['thesis'], '']
        for w in items:
            facts = [f'page: {w["path"]}', f'fields: {", ".join(f"{f} ({FIELD_NAME[f]})" for f in w["fields"])}',
                     f'state: {w["status"]}', f'updated: {w["updated"]}']
            facts += [f'link: {l} → {h if h.startswith("http") else SITE_URL + "/" + h}' for l, h in w['links']]
            if w.get('raw'):
                facts.append(f'source record: {REPO}/blob/main/{w["raw"]}')
            parts += ['-' * 72, *facts, '', w['body'], '']
    return '\n'.join(parts)


def agent_page(goals, work):
    body = llms(goals, work)

    def mdlinks(s):
        s = esc(s)
        s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'[<a href="{m.group(2)}">{m.group(1)}</a>]', s)
        return re.sub(r'(?<![="\w/])(https://[^\s<,]+)', r'<a href="\1">\1</a>', s)

    prompt = ASK.format(url=SITE_URL)
    asks = ''.join(f'<a class="ask" data-base="{esc(base)}" href="{esc(base + urllib.parse.quote(prompt))}" '
                   f'target="_blank" rel="noopener">Ask {name} ↗</a>' for name, base in ASSISTANTS)
    page = (ROOT / 'src/ai.html').read_text()
    fill = {'BODY': mdlinks(body), 'ASKS': asks, 'PROMPT': esc(prompt), 'REPO': REPO, 'CSS': (ROOT / 'src/site.css').read_text()}
    for k, v in fill.items():
        page = page.replace('{{' + k + '}}', v)
    assert '{{' not in page
    return page


def brain_index(goals, work):
    lines = ['# Index', '', "The brain behind devangchawhan.com. One line per page; the site, the agent view and the llms files "
             'are built from these pages by `build.py`. Source records sit in `raw/`.', '']
    for g in sorted(goals.values(), key=lambda g: g['order']):
        lines += [f'## {g["title"]}', '', f'- [{g["title"]}]({g["path"]}): {g["thesis"]}']
        lines += [f'- [{w["title"]}]({w["path"]}): {w["one_line"]}' for w in work if w['goal'] == g['key']]
        lines.append('')
    return '\n'.join(lines)


def issue_forms(work):
    """Keep each room's project dropdown equal to the wiki's work ids."""
    opts = ''.join(f'        - "{w["id"]}"\n' for w in work)
    for f in (ROOT / '.github/ISSUE_TEMPLATE').glob('*.yml'):
        t = f.read_text()
        new = re.sub(r'(id: project\n(?:.*\n)*?      options:\n)(?:        - .*\n)+', lambda m: m.group(1) + opts, t, count=1)
        if new != t:
            f.write_text(new)


def main():
    goals, work, errors = load()
    hard = [e for e in errors if 'not built yet' not in e]
    for e in errors:
        print(('ERROR ' if e in hard else 'WARN  ') + e)
    if hard or '--check' in sys.argv:
        sys.exit(1 if hard else 0)
    site = ROOT / 'site'
    (site / 'index.html').write_text(human(goals, work))
    (site / 'ai').mkdir(exist_ok=True)
    (site / 'ai/index.html').write_text(agent_page(goals, work))
    (site / 'llms.txt').write_text(llms(goals, work))
    (site / 'llms-full.txt').write_text(llms_full(goals, work))
    if (site / 'wiki').exists():
        shutil.rmtree(site / 'wiki')
    shutil.copytree(ROOT / 'wiki', site / 'wiki')
    (ROOT / 'index.md').write_text(brain_index(goals, work))
    issue_forms(work)
    print(f'built: {len(work)} pages in {len(goals)} groups → site/index.html, site/ai/, llms.txt, llms-full.txt, site/wiki/, index.md')


if __name__ == '__main__':
    main()
