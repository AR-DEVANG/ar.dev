---
name: breakdown
description: Devang Chawhan's procedure for tearing down a company from a single URL — separating the marketing surface from the shipped product, reading the production JavaScript bundle for the real stack and feature surface, confirming the corporate facts against a state registry, hunting sibling entities, and reading absences as signal — then overlaying the result onto a planning template so it becomes a decision instrument rather than a case study. Use when Devang sends a company link, says "breakdown", "tear this down", "analyse this company", "what's their stack", or names a company as a hero example or competitor. Not for market-size research, funding-round summaries, or reading a company's own About page back to him. Never touches a non-public surface.
---

# Skill Map — Breakdown Protocol

> **What this is.** The procedure for turning one company URL into an evidenced teardown — what they
> actually built, what they actually charge, who they actually are — and then overlaying that onto
> whichever planning template is live, so every finding lands next to a decision Devang owns.
>
> **What this is not.** Not market research. Not a funding-round summary. Not a restatement of the
> company's own marketing. **The company's website is the least reliable source in the file** and this
> protocol treats it accordingly.
>
> **Inherits from TRON** — evidence rules and the no-completion-without-evidence rule apply
> unchanged. **Provenance grading is Tripling_Protocol §1**, reused here rather than restated.

---

## 0. The boundary — read before the first fetch

This protocol reads **only** what the company serves to the public, unauthenticated:

| Allowed | Forbidden |
|---|---|
| Public pages, sitemaps, public CMS APIs (`/wp-json/`, `/sitemap.xml`) | Any authenticated endpoint |
| The production JavaScript bundle the browser downloads anyway | Any credential found inside it, used |
| HTTP response headers | Port scanning, or hitting a service port found in config |
| State corporate registries, trade directories, public filings | Anything behind a login, paywall, or robots-disallowed |

**Ports and tokens are findings, not doors.** A bundle routinely leaks internal service URLs, bucket
names, and API tokens. Record them as evidence of architecture and maturity. **Never call them.** If
a teardown ever needs more than the public surface, it stops and becomes a question for Devang.

State this boundary in the deliverable's method note. It is the difference between competitive
analysis and something else.

---

## 1. When to invoke

- Devang sends a company link with any framing — hero example, competitor, "look at this"
- "breakdown", "tear this down", "analyse this company", "what are they running"
- A company is named as the thing a wedge is moving toward, or moving against
- Benchmarking W1 or any venture candidate against a live operator

**Do not invoke** for market sizing, for a funding history, or when the honest answer is one lookup.
Over-applying costs a session; this one is not cheap.

---

## 2. Gear 1 — Split the surfaces

**The first real move, and the highest-yield one.** Most companies serve two entirely different
things: a marketing site built by a marketing team, and a product built by engineers. They usually
live on different domains, and only one of them tells the truth.

```bash
curl -sS -D headers.txt -o home.html -L "https://TARGET/"
grep -oE 'href="https?://[^/"]+' home.html | sed 's/href="//' | sort | uniq -c | sort -rn
```

Any second domain in that list — `*.app`, `app.*`, `my.*`, a login host — **is the target.** The
marketing site is now a secondary source.

Read the headers for hosting and CDN fingerprints (`server`, `x-cache*`, `cf-*`, `x-powered-by`).
Note the CMS from `wp-content` paths, `link rel="https://api.w.org/"`, or a generator meta.

**Precedent:** the Leteligence marketing site is WordPress and said almost nothing. Three links to
`leteligence.app` in its HTML led to the entire architecture.

---

## 3. Gear 2 — Read the shipped bundle

The single richest artefact in a teardown. A modern SPA ships its whole feature surface in one file.

Fetch the shell, identify the framework, then pull the bundle:

```bash
curl -sS -o app.html -L "https://APP-DOMAIN/" && cat app.html
curl -sS -o bundle.js "https://APP-DOMAIN/assets/index-HASH.js" && ls -lh bundle.js
```

The shell alone gives the framework: `<div id="root">` plus `type="module" crossorigin` on a hashed
asset is React + Vite. Eagerly-loaded libraries in the `<head>` are the ones the product cannot work
without — that is a statement about what the product *is*.

Then run these five passes. Each answers a different question.

| Pass | Command | What it reveals |
|---|---|---|
| **Hosts** | `grep -oE 'https?://[a-zA-Z0-9._-]+\.[a-z]{2,}[^"'\'' ]*' bundle.js \| sort -u` | CDN, S3 buckets, staging domains, third-party services, tile and data providers, and every library that left its repo URL in a licence comment |
| **API surface** | `grep -oE '/api/([a-zA-Z0-9/_-]+)/' bundle.js \| sort -u` | **The entire product feature map.** Endpoint names are the product's own vocabulary for what it does |
| **Auth** | `for k in cognito auth0 firebase okta supabase clerk keycloak msal; do echo "$k $(grep -oic $k bundle.js)"; done` | Identity stack — and its absence means a custom implementation |
| **Money** | `grep -oic stripe bundle.js` etc. | No payment SDK ⇒ **sales-led, invoiced offline.** A deliberate business-model choice, not an oversight |
| **Config** | see below | The jackpot |

### The config object

Bundlers inline build-time environment into a single object. Find it and the architecture is done:

```bash
python3 -c "
import re; s=open('bundle.js',encoding='utf-8',errors='ignore').read()
for m in re.finditer(r'[A-Z_]{4,}_URL\s*:', s):
    print(s[max(0,m.start()-300):m.start()+700]); break"
```

This yields service URLs and **ports**, bucket names, CDN hosts, feature flags, analytics IDs, third-
party tokens, and — often the most useful thing — **enum constants naming the domain data model.**

**Precedent:** Leteligence's config gave two Django services on `:8000`/`:8001`, GeoServer on `:8080`,
the S3 bucket, and `ORTHO=2 · LAS=3 · CONTOUR=4 · TIN=5 · PERIMETER=6 · SURFACE=7` — the product's
entire data model in one line.

### Disambiguate before reporting

Substring hits lie. **Always print surrounding context before believing a keyword count.**

```bash
grep -oiE '.{60}KEYWORD.{60}' bundle.js | head -4
```

Real failures from the precedent run: `segment` (300 hits) was line geometry, not Segment analytics.
`stripe` was jsPDF table striping and Recharts grid stripes, not payments. Both would have produced
a materially wrong teardown.

---

## 4. Gear 3 — Enumerate the site through its own API

Do not crawl. Ask.

```bash
curl -sS "https://TARGET/wp-json/wp/v2/pages?per_page=100&_fields=id,slug,title,link"
```

One call returns the complete page inventory. **Read it for what is missing** — no About page, no
team page, no pricing page is a finding. See §7.

Non-WordPress equivalents: `/sitemap.xml`, `/robots.txt`, a Next.js `__NEXT_DATA__` blob.

---

## 5. Gear 4 — Go to the registry

**Never take company facts from the company.** Corporate registries are authoritative, free, and
almost always contradict or deepen the website.

- Find the jurisdiction first — the Terms of Service names the legal entity and governing law.
  `grep` the terms page for `LLC`, `Inc`, `governed by`, `laws of`, `State of`.
- Then search that state's registry. Most are form-driven; drive them in the browser.
- **Use "Starts With", never "Contains"** — these registries run fuzzy/soundex matching and
  "Contains" returned 472 irrelevant results on the precedent run.
- Open the entity record for **formation date, control number, registered agent, principal office,
  status, last registration year.**

Registry facts are Tier A. Everything the website says about the company is Tier C.

---

## 6. Gear 5 — Hunt sibling entities

**The move that produced the finding of the entire precedent teardown.** Search the registry by the
distinctive *prefix* of the company name, not the full name.

Then compare across the results: shared address · shared registered agent · shared county ·
overlapping staff names on the two websites. And above all: **the delta between formation dates.**

**Precedent:** searching `letel` returned two LLCs at the same address with the same agent —
Letelmetrics (2017-12-18) and Leteligence (2024-05-24). **2,349 days apart.** The software was a
services business productising its own internal tool six and a half years in. Nothing on either
website said so, and no amount of reading the marketing would have found it.

Also check trade-association and industry directories for the company name — these carry
**self-reported headcount, revenue band, certifications, and named contacts with titles** that the
company's own site omits entirely.

---

## 7. Gear 6 — Read the absences

An absence is evidence and usually outranks a claim. Build the list deliberately:

| Absence observed | What it means |
|---|---|
| No About or team page | Founders are not part of the sale. Relationships are |
| Placeholder/Lorem ipsum still live | They never needed published proof — the pipeline predates the product |
| No payment SDK in the bundle | Sales-led. Every deal quoted |
| No public prices | The ICP is sharp enough to quote fast |
| No LLM provider in the bundle | The "AI" claim sits on a deterministic core |
| No named engineer anywhere | Build likely contracted. Mark as `<ASSUMPTION>` |
| Raw service ports on the public domain | Small team, moving fast, no gateway layer |

Each of these was a real finding in the precedent run, and several were more useful than anything
the company asserted about itself.

---

## 8. Gear 7 — Cross-check timestamps

Independent corroboration is cheap and worth a lot. Tokens, licence years, copyright lines, asset
hashes and registry dates can confirm each other.

**Precedent:** the embedded Cesium Ion token carried `iat = 2024-05-13`; the LLC was formed
2024-05-24. Eleven days. Build start and incorporation were the same moment — a claim no single
source supported alone.

Convert every date to absolute, compute the gaps explicitly, and let a real number carry the argument.

---

## 9. Grade every claim

Close the research with a provenance table. Per Tripling_Protocol §1, but with the classes this
protocol actually produces:

| Confidence | Source |
|---|---|
| **High** | State registry · shipped production code · HTTP headers · published price structure · directly observed page state |
| **Medium** | Self-reported directory listings · named individuals from about pages |
| **Medium, flagged** | Vendor marketing claims — accuracy figures, "10x", ICP sizing. Report as *their claim*, never as fact |
| `<PENDING>` | **Unfound, not disproven.** Say which. Funding and founder identity usually land here |
| `<ASSUMPTION>` | Structural inference. Must state what it rests on and that it is unverified |

**Absence of evidence is reported as absence of evidence.** "No funding found" and "not funded" are
different sentences and only one of them is defensible.

---

## 10. The overlay

A teardown that stops at description is a case study, and Devang does not need case studies.

1. **Ask whose answers fill the template's decision column** before writing. The default, and the
   right one in most cases, is **both** — their evidenced answer beside the implication for his own
   venture, in adjacent columns.
2. **Ask whether the wedge is under review.** If it is, flag every row where his position is weaker
   than the target's, visibly and consistently. If it is not, the overlay stays comparative.
3. **Never silently reopen a locked decision.** Supply the evidence a reopening would need and say
   plainly that the decision has not been taken. Precedent rule from Wedge Shortlist — 2026-08-13 §0.
4. **If the template has a gap** — a missing tab, an empty section — say so explicitly, then author
   the missing structure in the template's own idiom and **mark it `AUTHORED`** so nobody later
   mistakes it for the source.
5. **Close with dated actions and owners.** Every finding that survives becomes a row with a date.

---

## 11. Ship gate

Report as a table with actual results. No item is waived silently.

| # | Check | Pass condition |
|---|---|---|
| 1 | Product surface separated from marketing surface | Both fetched, or stated that only one exists |
| 2 | Bundle read | Hosts, API surface, auth, payments, config all run |
| 3 | Keyword hits disambiguated | Context printed for every keyword that drives a claim |
| 4 | Site inventory enumerated | Full page list, with absences named |
| 5 | Registry checked | Formation date, agent, status, control number recorded |
| 6 | Sibling entities searched | Prefix search run, result stated even if none |
| 7 | Absences listed | At least the §7 table walked |
| 8 | Timestamps cross-checked | Gaps computed, not estimated |
| 9 | Provenance table written | Every claim class graded; `<PENDING>` separated from disproven |
| 10 | Boundary stated in the deliverable | Method note says what was not touched |
| 11 | Overlay carries decisions | Dated actions with owners, and any template gap marked `AUTHORED` |

---

## Links

TRON · Tripling_Protocol · Feasibility_Analysis_Process · Devang_Writing_Rules ·
Reference_First_Build_Protocol · Wedge Shortlist — 2026-08-13 ·
Leteligence — Hero Example Overlaid on the Planning Workbook
