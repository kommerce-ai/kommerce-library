# Test content guide

**Layout lives only in `brief-template.md`.** This file explains what to write in each part. It
never adds headings, rows or columns; if it ever seems to, the template wins. The gold-standard
filled example is `examples/sample-brief.md`.

## TL;DR overview
1–2 sentences on what the plan tests and the one number behind it, then one bullet per test:
what it tests · its key metric with a tag.

## Test title
`Test N · T-[next Kommerce label] · [Kommerce persona] · [Kommerce angle] · [What is tested]`.
The next label is the highest `T-n` in `test_list` + 1. "What is tested" names the contrast
("Offer-led vs angle-led", "New hooks vs break-even").

## Volume line
Ad sets × creatives per ad set = total ads, in the mode's unit, then the total budget and the
per-day figure from `test_idea_list`.

## 1. Hypothesis
One line: "We believe [change] will [result] compared with [control or break-even]." Counter-
evidence goes in the Evidence table, not here. Saved to Kommerce it must fit 600 characters.

## 2. Why
One line: the gap or opportunity, with one number and its tag.

## 3. Evidence
5–6 rows. Metrics are numbers only (spend, orders, ROAS, cost per order, CTR, add-to-cart rate).
Takeaway is one short sentence on what it means for this test. Include the strongest piece of
counter-evidence as one of the rows.

## 4. Creative briefs
**Shared direction:** one or two sentences. Then one row per ad (rules in `creative-modes.md`,
words in `copywriting.md`):
- **Ad headline · CTA:** the Meta headline under the image with its character count, then the
  CTA button.
- **Statics: Image visual:** the composition. **Image copy:** bold on-image headline / subline /
  offer line.
- **Video, Trybe creators, Motion: Hook frame:** the first second on screen. **On-screen hook:**
  the hook line over it, 8 words or fewer (Motion: 5), which also opens the ad's detail block.
- **Lever · reference:** the OLSEN lever, then the one copy legend (copywriter, principle,
  exact model headline, how it's applied; `copywriting.md` §3), then real links. Own ads: the
  brand's Meta Ad Library search link, with the ad name. Never invent an ad-specific ID.
- **Ad copy:** the Meta primary text with its character count (aim ≤125, hard limit 400).
No model-prompt syntax, lens or render settings, seeds or negative prompts anywhere.

## 5. Plan
- **Persona / Awareness / Angle:** exact Kommerce values (`evidence-and-labels.md`).
- **Variable:** the one thing that changes, then what's held constant.
- **Campaign / Budget type:** an existing campaign by its exact Meta name, or "New: [name]";
  ABO by default (`lifetime_abo`), because a CBO may starve one side.
- **Ad names:** copy the pattern from the brand's live ads (`pattern_ad_list` names).
- **Additional settings:** audience, placements, exclusions, bid strategy, engine mode.
Keep values short: a phrase, not a paragraph.

## 6. Success
Primary is how the engine reads the test. Bar (current best) gives break-even and the best
current ad or group to beat, with its cost per order and tag.

## 7. QA checklists
Keep the template's fixed items word for word, and tick only what's true. Add each open blocker
to Test QA as "**Blocker:** …" in one line.

## Brand guidelines for creatives (bottom of the plan)
Four visual bullets from `brand_get` guide: Palette (with hex), Type, Look (surfaces, materials,
light, composition), Product on screen. No copy rules here: banned words, claims and offer rules
are checked in Copy QA, so they don't block tests (for example, offer-led creatives) they don't
apply to.

## Saving to Kommerce (only on Kendall's OK)

1. `test_idea_list` (goal, persona_id, awareness, number of versions): use its bar, budget and
   stop rule in §6–7 *before* writing them.
2. Show Kendall the versions, budget and bar, then call `test_create`:
   - `title`, `goal`, `format`, `hypothesis` (≤600), `persona_id`, `product_id`
   - `awareness`: exactly one of the 5 levels
   - `angle`: an exact Kommerce angle value
   - `format`: from the mode (Statics → `image`; Video, Trybe creators, Motion → `video`)
   - `versions[]`: `label` (≤60) + `brief_kind` from the mode table
   - `evidence[]`: ≤10 of `{tag, kind, excerpt ≤400, ref}`, where kind is one of
     test / learning / meta / competitor / audit / brand / other
   - `page_url`, `offer_name`, `price`, `budget_type`, `total_budget` as planned
3. `test_get` to read the version asset ids, then `brief_write` per version with `kind` and
   `creatives[]` of `{says, shows}` (≤6 each) and `notes` for the rationale.
4. Stop there. Generating creatives (`generate_test_creatives`) and `publish_test` (always
   paused) happen only when Kendall asks.

If a test needs two awareness levels or two personas, Kommerce stores one each. Either split it
into two tests or record the primary one and note the second in the hypothesis.


Worked example: `examples/sample-brief.md`.
