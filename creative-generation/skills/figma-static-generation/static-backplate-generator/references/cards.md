# Cards

Every decision lives in a card, so the prompt can be compiled from the cards and the review can check against them. Keep the field names exactly as shown: `compile_prompt.py` and `measure_plate.py` read them.

Example values are from the Ruth+Bo Eve plate (23 Nov 2026). `…` marks values to fill in per product.

## Contents
- product_lock-<product>.json
- plates/<id>/plate.json
- plates/<id>/rN.review.json
- notes.jsonl
- <brand>/learning.json

---

## product_lock-<product>.json

One per product, shared by every plate that shows it.

```json
{
  "slug": "eve",
  "name": "Ruth+Bo Eve",
  "noun": "bottle",
  "sources": [
    { "kind": "kommerce", "ref": "product id …" },
    { "kind": "store", "ref": "https://ruthandbo.com/products/eve" }
  ],
  "references": [
    { "image": "refs/eve-studio.jpg", "url": "https://…/eve-studio.jpg", "label": "the Ruth+Bo Eve bottle, the product reference, with a dusty rose label" }
  ],
  "truth": "A short, squat round bottle of thick clear glass, slightly taller than it is wide, with a heavy clear glass base and a short walnut wood cap about half the bottle’s width. The label band wraps the middle.",
  "label_lines": [
    "Its upper half is a full paragraph of small, subtle, tone-on-tone printed text, with only the scent name printed in gold inside that paragraph.",
    "Below the paragraph, RUTH + BO in large dark letters.",
    "The scent name is one gold word set inside the paragraph text."
  ],
  "keep": ["same shape", "walnut cap", "dusty rose label", "liquid colour"],
  "colour": { "name": "dusty rose", "rgb": null, "sampled_from": "refs/eve-studio.jpg" },
  "size": {
    "real_mm": null,
    "anchor": "a hand",
    "anchor_mm": 85,
    "scale_phrase": null
  },
  "works": ["walnut wood cap", "thick clear glass"],
  "backfires": [
    { "wrote": "a dusty rose label", "got": "the label read just \"Eve\"", "write_instead": "the label, line by line" }
  ],
  "missing": ["real size"],
  "flags": ["Real size missing: size is checked against a hand instead."]
}
```

- `noun` is what the prompt calls the product ("bottle", "pendant", "bar").
- `url` is where Kommerce fetches the reference: the Kommerce product image, the store's CDN link, or a creative's URL. `image` is the local copy used for review. A reference with no `url` can't be sent to Kommerce.
- `references[0]` is always the hero reference. Add a second only when it brings something the first lacks, such as an angle; each extra reference can leak features.
- `label_lines` are joined into the product truth line. Leave the list empty for products with no printing.
- `keep` feeds the Match line: "copy the bottle exactly from Image 1: same shape, walnut cap, …".
- `size.scale_phrase` is an optional words-only line, such as "about the size of a US quarter, small on his chest". Never a number.
- `missing` and `flags` are what "present or missing" produced. They go into `inputs.md` and the Figma captions.

---

## plates/<id>/plate.json

One per plate idea.

```json
{
  "id": "eve-morning",
  "product": "eve",
  "brief": {
    "idea": "Eve as a quiet morning ritual",
    "job": "show the product",
    "awareness": "product-aware",
    "lead": "angle",
    "persona": "…",
    "shot_type": "close single product",
    "shot_reason": "The label carries the identity, so it must be readable.",
    "count": 1,
    "copy_load": { "headline_words": 4, "subhead": true, "offer_items": 1 },
    "formats": ["9:16", "4:5"],
    "evidence": ["…the slice that informed this plate…"],
    "conflicts": []
  },
  "direction": {
    "style_family": "editorial still life, natural light",
    "palette": ["pale blush", "white linen", "soft rose"],
    "world": "a calm bedroom in the morning",
    "mood": "quiet, unhurried",
    "style_reference": null,
    "opener": null,
    "colour_line": null
  },
  "scene": {
    "subject": "exactly one bottle, the Eve bottle, sharp",
    "setting": "on a white linen-covered bedside table",
    "props": [
      { "item": "a small clear glass vase of pale pink garden roses", "why": "the rose note" },
      { "item": "an open book", "why": "a quiet morning ritual" }
    ],
    "light": "Soft bright daylight from the left.",
    "copy_zone_content": "a pale blush wall in soft daylight, out of focus",
    "surface_below": "the same linen, softly lit and out of focus",
    "scale_phrase": null,
    "lettering_extra": "No boxes, no gift wrap, no ribbons."
  },
  "layout": {
    "aspect": "9:16",
    "crops": ["4:5"],
    "copy_zone": [0.13, 0.35],
    "copy_zone_side": "above",
    "product_band": [0.42, 0.64],
    "product_width": 0.40,
    "clear_below": 0.65,
    "pattern": "bounce",
    "beats": ["product", "headline", "offer"]
  },
  "markers": [
    { "id": "shape", "set_by": "product_lock", "check": "squat round bottle, walnut cap half its width" },
    { "id": "label", "set_by": "product_lock", "check": "tone-on-tone paragraph with the scent name in gold inside it; RUTH + BO below" },
    { "id": "count", "set_by": "plate_brief", "check": "exactly one bottle" },
    { "id": "one_idea", "set_by": "plate_brief", "check": "reads as a quiet morning ritual at a glance" },
    { "id": "props", "set_by": "scene", "check": "roses and a book only; nothing branded" },
    { "id": "copy_zone_calm", "set_by": "layout", "check": "top 13–35% is calm and even; one text colour works" },
    { "id": "product_band", "set_by": "layout", "check": "bottle within 42–64% of the height, in both crops" },
    { "id": "meta_strips_clear", "set_by": "layout", "check": "nothing important below 65%" },
    { "id": "read_123", "set_by": "layout", "check": "blur test: product, then copy zone, then offer pocket; no fourth stop" },
    { "id": "no_stray_text", "set_by": "brand_rules", "check": "no words or logos beyond the label" },
    { "id": "colour_cast", "set_by": "brand_rules", "check": "neutrals read neutral" },
    { "id": "ai_tells", "set_by": "always", "check": "no warped glass, melted text or extra items" }
  ],
  "notes": []
}
```

- **`style_reference`:** when used, it's `{ "image": "refs/style-1.jpg", "url": "https://…", "take": "light, colour and texture" }`. It becomes the last image in the prompt.
- **`opener` and `colour_line`:** leave them null to use the defaults (see `prompt-and-lint.md`).
- **`copy_zone_side`:** one of `above`, `below`, `left` or `right`. It names the copy-zone line ("Above the bottle: …").
- **`copy_zone` and `product_band`:** fractions of the frame height for a vertical frame.
- **`product_width`:** a fraction of the frame width, used in the Frame line.
- **`pattern`:** one of `bounce`, `z` or `l` (see `layout-and-read.md`).
- **`markers`:** everything stage 7 checks. Add one marker per note made at the pick.

---

## plates/<id>/rN.review.json

```json
{
  "plate": "eve-morning/r1",
  "route": "kommerce · fal-ai/nano-banana-pro/edit @4K",
  "creative_id": "…",
  "markers": [
    { "id": "label", "set_by": "product_lock", "result": "pass", "evidence": "gold ‘Eve’ sits inside the paragraph; RUTH + BO below" },
    { "id": "copy_zone_calm", "set_by": "layout", "result": "pass", "evidence": "measure: luma stdev 6.1, edge 2.4; dark text passes on 99%" },
    { "id": "product_band", "set_by": "layout", "result": "flag", "evidence": "bottle top at 39%, 3 points above the band" }
  ],
  "badges": [],
  "verdict": "usable",
  "suggested_fixes": [
    { "marker": "product_band", "card": "layout", "change": "product_band [0.44, 0.64]", "why": "keeps the cap below the copy zone" }
  ]
}
```

- `result` is `pass`, `flag` or `fail`.
- `badges` holds `"product mismatch"` when any product marker fails.
- `verdict` is `usable`, `usable with flags` or `not usable`. A verdict never blocks a pick.

---

## notes.jsonl

One line per note made at the pick.

```json
{"plate":"eve-morning/r1","decision":"redo","reason":"scene","note":"lose the book","scope":"batch","edits":[{"card":"scene","field":"props","remove":"an open book"}],"new_markers":["props: roses only"],"confirmed":true,"at":"2026-11-24T18:02:00Z"}
```

`decision` is `pick`, `reject` or `redo`. `scope` is `plate`, `batch`, `product` or `brand`.

---

## <brand>/learning.json

The brand's learning store, kept next to its runs (`~/Documents/backplate-runs/<brand>/learning.json`). Read it in stage 1; append to it after every pick.

```json
{
  "brand": "ruth-bo",
  "backfires": [
    { "wrote": "a dusty rose label", "got": "label read just \"Eve\"", "write_instead": "the label line by line", "product": "eve" }
  ],
  "winners": [
    { "plate": "eve-morning/r1", "why": "label true, calm blush copy zone", "tags": { "shot": "close single product", "setting": "bedside", "palette": "blush" } }
  ],
  "rejects": [
    { "plate": "six-lineup/S1-r1", "reason": "product: bottles too tall", "tags": { "shot": "lineup", "route": "generated" } }
  ],
  "standing_notes": [
    { "note": "real product photos over generated ones", "scope": "brand", "from": "2026-11-23" }
  ]
}
```
