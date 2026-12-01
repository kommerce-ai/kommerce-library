# Copy library

What the legendary copywriters' collections teach, extracted **once** from the source PDFs into
small JSONL files, so a brief never has to read a 100-page scan. Query it with
`scripts/find_copy_refs.py`; a typical lookup returns 3–5 records (about 4 KB).

## Files

| File | One record per | Id | Use it for |
|---|---|---|---|
| `principles.jsonl` | distilled, actionable rule, with a grading rubric and evidence links | `CL-<writer>-NNN` | deciding *how* to write a line; Copy QA |
| `headlines.jsonl` | proven headline and why it worked | `CL-H-<writer>-NNN` | model structures for headlines and hooks |
| `ads.jsonl` | whole ad: headline, lead, structure, offer, CTA, proof, devices | `CL-A-<writer>-pNN-aN` | long-form, advertorial, landing-page and script structure |
| `teachings.jsonl` | rule from the copywriter's own essays | `CL-T-<writer>-…` | the raw source behind principles |
| `sources.jsonl` | source collection (PDF), status and counts | — | coverage and provenance |

Every principle's `evidence` lists the headline, ad or teaching ids it was distilled from, and
every record's `source` names the Drive file and page. The build fails if any evidence id is
missing.

## How search works (`scripts/find_copy_refs.py`)

1. **Tag filters** drop records that don't fit (`--slot --awareness --medium --appeal --device
   --copywriter`). A record tagged `any` passes but scores lower than an exact match.
2. **Text relevance:** `--q` is scored with BM25 (rare words count more), after expanding copy
   synonyms (guarantee → risk-reversal, money-back, trial…).
3. **Quality:** small bonus for evidence links; penalty for `legible: false`.
4. **Variety:** at most `--per-writer` results per copywriter first (default 1), then filled
   up to `--limit`. Every result carries `_why` explaining its score.

No vectors: tags do most of the narrowing, Claude can widen its own query, and a plain script
runs anywhere the skill does. Revisit (as a hybrid on top of BM25) if searches by pasted
example become common or the library passes ~10k records.

## Building (`scripts/build_copy_library.py`)

`--dry <dir>` validates a collection's extraction without writing; `<dir>` merges it (replacing
that copywriter's records); `--check` validates the whole library. It rejects unknown tags,
missing evidence links, rubric weights that don't sum to 1, and verbatim text over the limits.

## Filter fields (controlled vocabulary)

- `slot`: headline, subhead, lead, body, proof, offer, cta, layout, length, any
- `awareness`: unaware, problem-aware, solution-aware, product-aware, most-aware, any
- `medium`: static_image, ad_text, video, landing_page, any
- `appeal`: self-interest, news, curiosity, fear, social, status, offer
- `devices`: lowercase-hyphenated technique labels (e.g. `specific-number`,
  `negative-warning`, `testimonial-first-person`, `who-else`, `free-examination`)

## Coverage

| Collection | Status | Principles | Headlines | Ads | Teachings |
|---|---|---|---|---|---|
| Victor Schwab | extracted from page images (pilot) | 25 | 100 | 6 | 127 |
| Gary Bencivenga | extracted | 14 | 8 | 8 | 10 |
| Joe Karbo | extracted | 13 | 17 | 17 | 0 |
| Bruce Barton | extracted | 16 | 22 | 22 | 6 |
| 14 others (Ogilvy, Hopkins, Schwartz, Caples, …) | blocked: PDFs over the connector's 10 MB limit | | | | |

The older Drive payloads (`principles/<copywriter>.json`) are **not** imported: they were
written from text that Drive could extract, which for most of these scanned PDFs was only the
shared cover collage of Hopkins-era ads, so quotes and attributions are unreliable.

## Adding a collection

Follow `EXTRACTION.md` (download, render at 300 dpi, read pages as images, write the four
files, `--dry` until OK), then merge with `build_copy_library.py <dir>` and review the diff
before committing.

## Compliance

The collections are a paid product. Store derived principles, paraphrased explanations,
attribution and short verbatim fragments only (headlines; quotes ≤ 120 characters; ad leads
≤ 300). Never store full ad text or full pages.
