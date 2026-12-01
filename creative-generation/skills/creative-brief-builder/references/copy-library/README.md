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
| 17 others (Ogilvy, Hopkins, Schwartz, Caples, …) | not yet | | | | |

The older Drive payloads (`principles/<copywriter>.json`) are **not** imported: they were
written from text that Drive could extract, which for most of these scanned PDFs was only the
shared cover collage of Hopkins-era ads, so quotes and attributions are unreliable.

## Adding a collection (same steps as the Schwab pilot)

1. Download the PDF from Drive; render pages with `pdftoppm -r 300 -png`.
2. Run Tesseract on each page only as a spelling aid; scans of old newsprint OCR badly.
3. Read each page from 300 dpi tiles (vision) and extract to the fixed schemas: one record per
   ad, one per numbered headline, one per essay rule. Mark unreadable text `[?]`; never invent.
4. Skip the cover page (it is the same collage in every collection).
5. Distill principles from those records; each must cite its evidence ids and carry
   slot/awareness/medium tags, a `modern_use` line for Meta, and a 2–4 question rubric.
6. Read the output before it is committed.

## Compliance

The collections are a paid product. Store derived principles, paraphrased explanations,
attribution and short verbatim fragments only (headlines; quotes ≤ 120 characters; ad leads
≤ 300). Never store full ad text or full pages.
