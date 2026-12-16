# ar.dev

Source for **[devangchawhan.com](https://devangchawhan.com)**, the work of Devang Chawhan: AR/VR in construction, XR for cancer care, and Triad (handler, dog and drone on one clock).

This repository is a **brain**. People scroll the page; agents read the same work as markdown.

| Path | Holds |
|---|---|
| [`index.md`](index.md) | One line per page, grouped by goal (generated) |
| `wiki/` | The pages: `goals/` and one `work/<id>.md` per piece. **Edit here.** |
| `raw/` | Source records the pages are drawn from |
| `src/` | The page shell, CSS and JS before inlining |
| `site/` | What is served (generated, except `assets/`, `media/` and `work/`) |
| [`AGENTS.md`](AGENTS.md) | For agents: how to answer questions about the work, and how to help someone give feedback |
| `Design_System/` | The contracts: philosophy, content record, tokens, build brief |

## Ask about the work

Open https://devangchawhan.com/ai/ and use the Ask buttons, or give any assistant this: *Read https://devangchawhan.com/llms-full.txt and answer my questions about Devang's work from it.*

## Build and preview

```sh
python3 build.py                 # wiki → site/index.html, site/ai/, llms.txt, llms-full.txt, site/wiki/, index.md
python3 tools/leak_scan.py       # must report 0 hits before any push
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

No dependencies, no runtime requests, no server. Every push to `main` deploys `site/` through Vercel.

## Feedback

Four rooms as issue forms: Dream it, Build it, Break it, Collaborate. With an agent, see [`AGENTS.md`](AGENTS.md). Without a GitHub account, email devangchawhan2@gmail.com.

Code: MIT ([`LICENSE`](LICENSE)). Writing and images: CC BY 4.0 ([`LICENSE-docs.md`](LICENSE-docs.md)).
