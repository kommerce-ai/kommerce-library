---
name: static-backplate-generator
description: Plan, generate and self-review text-free backplates, the photo layer under a static Meta ad, for any product. It works from a brief, the product's real photos and facts, brand rules and past evidence, and turns them into cards, a nine-line prompt, plates and a review sheet per plate. Use it whenever someone wants backplates, ad plates, product scene photos, lifestyle or product-hero images for statics, or wants plates regenerated, fixed or reviewed. That includes "make images for the BFCM statics", "shoot the bottle on a bedside table", "the pendant looks too big, redo it" and "new plates for Omi / YES Cacao / Ruth+Bo". Also use it to turn a note made at the pick ("make it warmer", "lose the book") into the next round. Not for writing ad copy, and not for laying out a finished ad from plates that already exist.
---

# Static backplate generator

A backplate is the photo under a static ad. It shows the true product in one scene that carries the angle, and it leaves clean room for the copy. Text is added later in Figma, never in the image.

The whole skill runs on one idea: **inputs become markers, markers write the prompt, and the same markers check the plate.**
- Every decision in stages 1–4 is written down as a card, along with what it came from.
- The prompt is compiled from those cards, never typed by hand.
- The self-review checks each plate against the same cards.

That is how a plate gets fixed by changing the right input instead of guessing at prompt wording.

The blueprint this skill implements is in FigJam, file `Z36HfoY4wqyu7pzIX7c8a1`, section "Backplate pipeline: the blueprint".

## Ground rules, and why

- **Generate through Kommerce, and say the cost before spending.**
  - Every image is made with Kommerce's `creative_generate` in `direct` mode, charged to the brand's Kommerce wallet. No API keys, no other image service.
  - Never use Figma AI credits.
  - Call without `confirm` first: that returns the quote and spends nothing. Show the model, resolution, image count and dollars, for example "4 plates on Nano Banana Pro at 4K, $1.20", and get a yes. One yes can cover the batch you named.
  - Say in the same ask that each image also lands in the brand's Kommerce library, in review.
- **Test one plate before the batch.** A wrong product lock or framing shows up on the first plate; finding it on the twelfth is wasted money. Make two or three variants per plate, not more.
- **Never edit, composite or retouch a generated image.** Shrinking, pasting and face-swapping in post left visible artifacts the user caught. Fix a plate by changing a card and generating fresh.
- **Never regenerate on your own.** The self-review suggests a fix and asks. The person at the pick decides what gets redone.
- **Keep every generation.** Rejects go into a "not used" group, each with the reason. Rejects are evidence for the next run.
- **Publish nothing.** No ads to Meta, no approvals in Kommerce (`creative_review` decisions), no copy, unless the user asks in this conversation. Generated plates stay in review in the Kommerce library.
- **Treat reads as reads.** Apart from generating, Kommerce and Meta data are read-only here. Write only to the run folder, the generations, and the Figma file the user names.

## The run folder

Keep each run on disk so the cards, prompts and verdicts survive. Scratchpads get wiped. The default is `~/Documents/backplate-runs/<brand>/<YYYY-MM-DD>-<slug>/`; use another place if the user names one.

```
<run>/
  inputs.md                 brief summary, sources found, flags for missing assets
  product_lock-<product>.json
  refs/                     reference images, downloaded
  plates/<plate-id>/
    plate.json              brief, direction, scene, layout, markers, notes
    prompt.txt              compiled, never hand-edited
    refs.json               ordered reference images for the prompt (local copies)
    kommerce.json           the creative_generate call: prompt + reference urls, same order
    lint.json
    r1.jpg  r1.meta.json  r1.review.json  r1_4x5.jpg
                            r1.meta.json holds the Kommerce creative id, operation id, model and price
  notes.jsonl               every note made at the pick
<brand>/learning.json       the brand's learning store, kept across runs
```

`references/cards.md` has the exact shape of every card. Read it before writing the first one.

## Stage 1 · Plate brief

Turn the brief into one card per plate. Each plate carries **one idea**. A plate trying to carry two ideas reads as neither in the half-second it gets in a feed.

Decide and write into `plate.json → brief`:

- **The idea**, in one sentence.
- **The plate's job:** show the product, a moment, proof, or the offer.
- **The awareness stage and the lead** (angle, offer or review).
- **The shot type.** The system derives it when the brief doesn't name it:
  - The awareness stage sets the default.
  - The product truth can overrule it.
  - The table and the overrides are in `references/scene-decisions.md`.
- **The copy load:** headline length, subhead, offer items. This sets how much calm space the plate must leave: about 30% for angle-led, about 40% for offer-led.
- **Formats.** If both 9:16 and 4:5 are needed, shoot 9:16 and crop the 4:5 from the middle. If only one is needed, render that one natively.

Before writing the brief, pull the **evidence** slice for this persona and angle: what shot types, settings, palettes and props won or lost before. Sources are the Kommerce performance and patterns tools, `<brand>/learning.json`, and earlier "not used" captions in Figma. Evidence sets defaults and warnings. It never overrides product truth or brand rules. When it disagrees with the brief, the brief wins, and you note the conflict in the card.

## Stage 2 · Product lock (present or missing)

The lock is the one thing every plate shares. Get it wrong and every plate is wrong in the same way. Nobody approves it. Each asset is either present or missing, and anything missing raises a flag. The run still goes ahead.

1. **Find the assets**, in this order:
   - The Kommerce product record: brand and product tools; names vary by MCP version.
   - A Figma page the user links: brand guide, mood board.
   - The store's product images. For Shopify, `https://<store>/products/<handle>.json` lists them.
   - Client photos.

   Save the images to `refs/`, and keep each one's hosted URL in the card's `url`. Kommerce reads the reference by URL, not from disk. A photo that exists only on disk (a client file) can't be a reference until it's hosted somewhere Kommerce can fetch; flag it.
2. **Present or missing.** Check each thing a plate needs:
   - a clean hero photo
   - a true colour source
   - the real size
   - label or printing detail

   Write any gaps into `missing` and `flags`.
3. **Pick the hero reference:**
   - the highest resolution
   - even, neutral light
   - true colour
   - no baked-in text
   - the angle the ads need

   If none is clean, ask to edit the real photo: relight it, remove a caption, extend the frame. In Kommerce that's `creative_generate` mode `edit` with `image_url` (the photo) and a `note` saying what to do; it's quoted and confirmed like any generation. Never generate the product from scratch. On Ruth+Bo, generated bottles came out too tall, and an edit of the store photo kept them true. Lighting in the reference must be neutral studio light, because it leaks into every shot. Mood belongs in the scene.
4. **Write the truth card:**
   - The shape, in plain physical words.
   - The real size, plus an anchor: a common object of similar shape. Round: a US quarter. Flat: a bank card. Bottle or jar: a hand. Worn: the body.
   - Finish words that work, and the ones that backfire.
   - The true colour, sampled from the most faithful photo. That is often a phone photo in daylight, not the store's.
   - The label, line by line.
   - What models usually get wrong with this kind of product.

   If the record has photos but no words, write the card from the photos and flag that it was written that way.
5. **Test it if anything is uncertain.** One plain shot from the reference and the card, compared side by side with the real photos. Drift raises a flag. This shot costs money like any other, so say so first.

## Stage 3 · Direction

Set the style family, palette, world and mood. If useful, add one style reference, used for light, colour and texture only. Copying an inspiration image's composition fights the layout map.

Each choice comes from all four inputs; the matrix in `references/scene-decisions.md` shows how. Brand rules set the palette and never-colours. Product truth sets contrast: translucent white reads opaque on pure white, and gold needs a backdrop that separates it. The brief sets the register. Evidence sets the leaning.

## Stage 4 · Scene and layout

Write `plate.json → scene` and `plate.json → layout`. Read `references/layout-and-read.md` first: it holds the layout numbers, Meta's safe zones and the 1-2-3 read.

- **Setting:** where and when the persona's moment happens, in one plausible location.
- **Props:** two or three at most, each traced to the product story (ingredients, scent notes, how it's used), and nothing branded. Props sit on the side away from the copy, smaller and softer than the product.
- **Light:** one key light on the product, falling off toward the copy. The mood and time of day choose the light; the product's finish decides how to show it.
- **Copy zone:** describe the real, quiet content that sits there, such as a wall, sky or a soft surface. Calling it "plain" or "empty" gets a flat grey panel.
- **Layout map:**
  - the copy zone
  - the product band
  - the clear strip at the bottom where Meta's caption and button go
  - the crop
  - the read pattern (bounce, Z or L)
  - the beats

The plate does half the work of the 1-2-3 read: product, then headline, then offer or proof.

Write the markers this plate will be checked on into `plate.json → markers`, each with `set_by`. That list is what stage 7 reads.

## Stage 5 · Compile and lint

Never type the prompt. Compile it from the cards, so that a note at the pick changes a card and the prompt follows:

```bash
python3 scripts/compile_prompt.py <run>/plates/<id>/plate.json <run>/product_lock-<product>.json --out <run>/plates/<id>/prompt.txt
python3 scripts/lint_prompt.py <run>/plates/<id>/prompt.txt --json-out <run>/plates/<id>/lint.json [--ban "square"]
```

The compiler writes the nine lines (opener, reference labels, product truth, scene, copy zone, match rule, colour, lettering, frame) and `refs.json`. `references/prompt-and-lint.md` explains each line and the backfire words.

- **Fix errors at the card, then recompile.** Lint errors include:
  - negatives outside the Lettering line
  - sizes written as numbers
  - "plain/empty"
  - part names that get drawn literally
- **Treat warnings as judgement calls.** Mention any you keep.

## Stage 6 · Generate (Kommerce)

The compiler wrote `<plate>/kommerce.json`: `mode: "direct"`, the prompt, `reference_urls` in prompt order, the aspect ratio, model and resolution. Pass it to `creative_generate` as it is, plus:
- `brand_id` from `brand_list`;
- `count`: 1 for the test plate, 2 or 3 per plate for the batch;
- `request_id`: `<run>-<plate>-r<N>`, so a retry never charges twice.

Use only `reference_urls`, never `reference_product_ids` alongside them: the URLs keep the order the prompt's "Image 1, Image 2" labels expect. If a reference has no URL, the compiler says so; fix the card first.

1. **Quote.** Call without `confirm`. Report the price, the image count and any prompt-lint findings Kommerce returns alongside your own lint.
2. **Ask.** Get a yes for that price.
3. **Run.** Call again with `confirm: true`. Wait with `operation_get` (a 4K render takes about two minutes). `operation_cancel` stops renders not yet sent to the model.
4. **Bring it home.** `creative_get` for each new creative's URL. Download it into the plate folder as `rN.jpg` (Kommerce images can be WebP: convert to JPEG so `measure_plate.py` and Figma can read them). Write `rN.meta.json` with the creative id, operation id, model, resolution and price.

Models and prices (per image, from Kommerce's creation guide):
- `fal-ai/nano-banana-pro/edit` (default): best product identity. $0.15 at 1K or 2K, $0.30 at 4K. Label text degrades below 4K, so the compiler picks 4K when the product has label lines, 2K otherwise.
- `openai/gpt-image-2/edit`: when printed label text must read exactly. Max 2K, $0.15.
- `fal-ai/bytedance/seedream/v5/lite/edit`: cheap fallback when the default is rate-limited. Max 2K, $0.15.

The quote is the number to report: it's the real price.

Test one plate first. When it passes self-review, run the rest of the batch the user approved.

Don't use Kommerce's `edit` mode or `creative_comment` to fix a generated plate: that patches the image and breaks "fix the card, generate fresh". Kommerce's own QA (`creative_review` with no decision, or with `regions` for magnified label crops) is welcome in stage 7 as a second check.

## Stage 7 · Self-review

Score every plate on every marker before a person sees it. Read `references/self-review.md` for the full marker list, how to check each one, and the fix that goes with each failure.

1. **Look at the plate yourself.** Check product shape, label, colour, count, stray text and logos, AI tells, and whether the one idea reads at a glance. For a small label, `creative_review` with `regions` or `boxes` around the pack gives a magnified crop, and its rubric adds brand guardrail checks that direct mode never applied.
2. **Run the measurements:**
   ```bash
   python3 scripts/measure_plate.py <plate>/r1.jpg --layout <plate>/plate.json --out <plate>/r1.measure.json
   ```
   This gives:
   - whether the copy zone is calm, and whether one text colour works across it
   - a colour cast reading
   - a rough salience map for the blur test
   - the 4:5 crop
   - a size estimate when you pass boxes for the product and its anchor
3. **Write `r1.review.json`:** each marker as pass, flag or fail, with evidence, plus one suggested prompt fix per failure. The fix is a card change.
4. **Remember that markers warn; they never block.** A product mismatch (shape, label, colour, size) gets a red "product mismatch" badge and sorts last, but it can still be picked.

## Stage 8 · The pick, and notes

Post everything to the Figma file the user names (see "Posting to Figma" below), then show the user the plates with their review sheets, rejects included.

For each plate the user can:
- pick or reject it, with a reason chip: product, scene, layout, colour, too busy, other
- write a note in their own words
- accept, edit or skip the suggested fix

**A note edits the cards, never the prompt.** For each note:
1. **Interpret** it: which card and line it touches.
2. **Check** it against the product truth, brand rules and the backfire list. "Lose the book" means removing the prop, not writing "no book".
3. **Show the change:** the old line next to the new line (`compile_prompt.py --previous` prints the diff), plus the scope.
4. **Ask.** Generate one plate after a yes.
5. **Add a marker** for the request, so the redo is checked against it.

Scope decides where the note is saved:
- this plate
- this batch (the default)
- this product: the truth card
- this brand: `learning.json`

If the same note comes up twice, offer to save it one level wider. A note that clashes with product truth or brand rules is shown with the clash, and the user chooses. Append every note and its outcome to `notes.jsonl` and to the brand's `learning.json`.

## Stage 9 · Hand-off to the ad build

Approved plates move to the ad frames with their layout map: copy zone, product band, read pattern and beats. That way whoever builds the frame puts the headline where the plate left room for it. If the user asks you to build the frames, follow the hierarchy in `references/layout-and-read.md`. The headline is about twice the subhead and the subhead about twice the offer text, with at least 64 px between the creative block and the offer zone.

## Posting to Figma

Post every round to the Figma file the user names, in a **new section** per round. Never overwrite or delete earlier sections. For each round:
- Caption every plate with its id, model and resolution, Kommerce creative id, and flags.
- Mark picks as PICK.
- Put rejects in a "not used" section, each with its reason.

Gotchas:
- Call `setCurrentPageAsync` on the right page in every `use_figma` call. The current page resets to the first page each call.
- `upload_assets` can report success without placing the image. Print the response and re-upload if `placedOnNodeId` is null.
- Image hashes are content SHA-1s, so the same file uploaded twice keeps its hash.

## Reference files

| File | Read it when |
|---|---|
| `references/cards.md` | Before writing any card. Exact JSON shapes. |
| `references/scene-decisions.md` | Stages 1, 3, 4: the input-to-decision matrix, shot types, overrides, copy load, evidence. |
| `references/layout-and-read.md` | Stage 4 and the ad hand-off: layout numbers, safe zones, the 1-2-3 read, rhythm rules. |
| `references/prompt-and-lint.md` | Stage 5: the nine lines, the negatives rule, the backfire words. |
| `references/self-review.md` | Stage 7: markers, how to check them, measuring size, verdicts. |
| `references/brand-lessons.md` | When the brand is Omi, YES Cacao or Ruth+Bo, or the product is similar (tiny worn device, food with true colour, bottle with a printed label). |

## Scripts

| Script | What it does |
|---|---|
| `scripts/compile_prompt.py` | Builds `prompt.txt`, `refs.json` and `kommerce.json` (the `creative_generate` call) from `plate.json` and the product lock. `--previous` prints a line diff. |
| `scripts/lint_prompt.py` | Checks the nine-line structure, negatives, number sizes, backfire words, brand bans and the word budget. Exits 1 on errors. |
| `scripts/measure_plate.py` | Copy-zone calm, text colour, colour cast, salience, the 4:5 crop and a size estimate. Works without Pillow on macOS (uses `sips`). |

Script paths in this file are relative to this skill's folder. Every script takes `--help`. Generation itself is a Kommerce MCP call, not a script: no keys live in this skill.
