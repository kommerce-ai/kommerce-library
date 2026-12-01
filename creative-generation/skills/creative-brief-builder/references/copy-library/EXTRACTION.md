# Extraction spec: one collection PDF → copy-library records

For whoever (person or agent) extracts a collection. The brief builder never reads this.

## Inputs
- `<dir>/hi/p-NN.png`: every page at 300 dpi (`pdftoppm -r 300 -png`).
- `<dir>/ocr/p-NN.txt`: Tesseract text, if present. A spelling aid only: old newsprint OCRs
  badly and columns interleave. **The page images are the source of truth.**

## Method
1. Make a quick contact sheet (PIL, ~600 px tall per page) to see what each page is.
2. **Skip page 1** if it is the "LEGENDARY ADS VAULT" cover collage (same in every collection;
   its Goodyear/Schlitz/Palmolive ads are Hopkins-era, not the named copywriter's).
3. For each remaining page, crop tiles (2×2 or 3×2 with ~40 px overlap) and read them with the
   Read tool. Read every page; never invent text. Unreadable words → `[?]`, and set
   `"legible": false` if significant parts are unreadable.
4. Write the four files below, then `source.json`.
5. Validate without writing: `python3 <skill>/scripts/build_copy_library.py --dry <dir>`.
   Fix every problem it lists until it prints OK.

## Common fields (every record)
`id`, `type` (principle|headline|ad|teaching), `copywriter` (as the collection names them),
`source`: `{"collection": "<Name> Collection (Legendary Ads Vault)", "drive_file_id": "<id>",
"page": N}` (principles: no page). Use `<slug>` = copywriter surname, lowercase (e.g. `karbo`).

Controlled values (anything else fails the build):
- `slot`: headline, subhead, lead, body, proof, offer, cta, layout, length, any
- `awareness`: unaware, problem-aware, solution-aware, product-aware, most-aware, any
- `medium`: static_image, ad_text, video, landing_page, any
- `appeal`: self-interest, news, curiosity, fear, social, status, offer
- `devices`: lowercase-hyphenated technique tags. Reuse existing ones where they fit:
  how-to-headline, specific-number, negative-warning, question, curiosity, news, free-offer,
  testimonial-first-person, first-person-story, case-study-story, quoted-authority,
  survey-proof, named-testimonials, risk-reversal, free-examination, money-back-guarantee,
  send-no-money, coupon, free-booklet, free-book, urgency, reason-why, audience-selection,
  who-else, which-of-these, before-after-transformation, editorial-advertorial-format,
  fascination-bullets, long-copy, mechanism, guarantee, offer-stack.

## ads.jsonl: one record per ad
```
{"id":"CL-A-<slug>-p02-a1","type":"ad","copywriter":"…","page":2,"advertiser":"","product":"",
 "product_category":"book|course|booklet|consumer good|financial|health|…","headline":"exact",
 "subhead_or_deck":"exact or null","lead":"first 1–2 sentences verbatim, ≤300 chars",
 "body_structure":["ordered moves, e.g. 'quoted-authority lead','survey proof','case study story','coupon'"],
 "offer":"paraphrase","cta":"exact ≤120 chars","proof_elements":["…"],"devices":["…"],
 "awareness":"one level","notable_lines":["≤3 verbatim lines, each ≤120 chars"],
 "slot":["headline","lead","body","offer","cta","proof"],"medium":"any","legible":true,
 "attribution_note":"only if the ad looks like another copywriter's known work, else omit",
 "source":{…,"page":2}}
```

## headlines.jsonl: only when the PDF itself lists/annotates headlines
`{"id":"CL-H-<slug>-NNN","type":"headline","copywriter":"…","headline":"exact","why":"the
source's explanation, paraphrased, ≤40 words","devices":[…],"slot":["headline"],
"awareness":"any","medium":"any","legible":true,"source":{…}}`
Also add one headline record per ad headline in ads.jsonl (id `CL-H-<slug>-pNN`), with `why`
= your one-line read of the mechanism, prefixed "Ad headline: ".

## teachings.jsonl: rules the copywriter states in essays, letters, commentary
`{"id":"CL-T-<slug>-NNN","type":"teaching","copywriter":"…","essay":"title","section":"heading
as printed","list_item":null|"n","rule":"paraphrase, actionable, ≤50 words","short_quote":
"≤120 chars or null","slot":[…],"awareness":"any","medium":"any","legible":true,"source":{…}}`
Capture numbered lists item by item. If the PDF has no essays, leave the file empty.

## principles.jsonl: distilled from the records above (typically 8–25 per collection)
```
{"id":"CL-<slug>-NNN","type":"principle","copywriter":"…","framework":"short name",
 "principle":"actionable rule, ≤70 words, grounded in what these ads/essays actually show",
 "modern_use":"one line on applying it to Meta statics/ad text/video",
 "slot":[…],"awareness":[…],"medium":[…],"appeal":[…],"devices":[…],
 "rubric":{"scale":"0-1","criteria":[{"question":"…","weight":0.5},{"question":"…","weight":0.5}]},
 "evidence":["CL-A-…","CL-H-…","CL-T-…"],"source":{"collection":"…","drive_file_id":"…"}}
```
Rules: every principle cites ≥1 evidence id from this collection's own files; rubric has 1–4
questions whose weights sum to 1; prefer what is distinctive to this copywriter over generic
advice; don't restate the same principle twice. Use `awareness`/`medium` "any" only when it
truly applies everywhere.

## source.json
`{"copywriter":"…","collection":"…","drive_file_id":"…","pages":N,"status":"extracted",
"notes":"what was skipped, legibility, attribution doubts"}`

## Compliance
Paid collection: verbatim text only in `headline`, `subhead_or_deck`, `lead` (≤300),
`cta` (≤120), `short_quote` and `notable_lines` (≤120 each). Everything else is paraphrase.
Never store full ad text.
