# Test content guide

**Layout lives only in `brief-template.md`.** This file explains what to write in each part. It
never adds headings, rows or columns; if it ever seems to, the template wins. The gold-standard
filled example is `examples/sample-brief.md`.

## TL;DR overview
2–3 sentences on what the plan tests and the strongest evidence behind it, then one bullet per
test: what it tests · its key evidence with a tag.

## Brand guidelines for creatives
One sentence on the brand, then exactly 5 bullets (Voice, Look, Product on screen, Claims,
Never), taken from `brand_get` guide (voice, palette, typography, direction, rules). Use the
brand's own example lines and hard rules; don't invent style.

## Test title
`Test N · T-[next Kommerce label] · [Kommerce persona] · [Kommerce angle] · [What is tested]`.
The next label is the highest `T-n` in `test_list` + 1. "What is tested" names the contrast
("Offer-led vs angle-led", "New hooks vs break-even").

## Volume line
Ad sets × creatives per ad set = total ads, in the mode's unit, then the total budget and the
per-day figure from `test_idea_list`.

## 1. Hypothesis
"We believe [change] will [result] compared with [control or break-even], because [reason]
([tags]). Against it: [strongest counter-evidence]." When saved to Kommerce it must fit 600
characters.

## 2. Why
2–3 sentences: the business problem in numbers, and why current ads don't solve it.

## 3. Evidence
3–10 rows with real numbers and spend. Strength is one of: Strong, Likely, Leaning, Directional,
Thin, Against.

## 4. Plan
- **Persona / Awareness / Angle:** exact Kommerce values (`evidence-and-labels.md`).
- **Variable:** the one thing that changes, then what's held constant.
- **Campaign / Budget type:** an existing campaign by its exact Meta name, or "New: [name]";
  ABO by default (`lifetime_abo`), because a CBO may starve one side.
- **Ad names:** copy the pattern from the brand's live ads (`pattern_ad_list` names), changing
  only the test number, awareness code, slug and version.
- **Additional settings:** audience, placements, exclusions, bid strategy, engine mode and
  strictness.

## 5. Success
Primary is how the engine reads the test. Bar (current best) gives break-even and the best
current ad or group to beat, with its cost per order and tag.

## 6. Creative briefs
One row per ad (rules in `creative-modes.md`, words in `copywriting.md`):
- **Ad headline · CTA:** the Meta headline under the image with its character count, then the
  CTA button.
- **Image visual:** the composition. **Image copy:** bold on-image headline / subline / offer
  line.
- **Lever · reference:** the OLSEN lever, then links sourced as in `evidence-and-labels.md`
  § Reference links. Own ad: its `meta_get` `previews` link with the ad name, or the brand's Ad
  Library Page link (from the Page id in `meta_get` `account`) without an ad name. Competitors:
  the URL `competitor_research_run` / saved research returned, or `Ad Library search: [name]`.
  Never invent or guess a URL; with none, write `No link: [reason]`.
- **Ad copy:** the Meta primary text with its character count (aim ≤125, hard limit 400).
No model-prompt syntax, lens or render settings, seeds or negative prompts anywhere.

## 7. QA checklists
Keep the template's fixed items word for word, and tick only what's true. Add each open blocker
to Test QA as "**Blocker:** …".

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
4. Stop there. Generating creatives (`creative_generate`) and `ad_publish` with `test_id` (always
   paused) happen only when Kendall asks.

If a test needs two awareness levels or two personas, Kommerce stores one each. Either split it
into two tests or record the primary one and note the second in the hypothesis.


Worked example: `examples/sample-brief.md`.
