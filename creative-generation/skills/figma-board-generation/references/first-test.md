# First test: 2 versions × 5 ads, shaped by Kommerce

Kommerce decides what the test is. This skill only turns Kommerce's record into finished ads in
Figma. Never write a hypothesis, evidence line, bar or budget yourself.

## 1. Get the shape from Kommerce

1. `test_idea_list` for the brand. Take the first idea whose goal is `angle` or `audience`. If the
   only ideas are `leak` tests, still use the first one.
2. Size it with 2 versions: `test_idea_list` with `goal`, `persona_id`, `awareness` from that idea
   and `versions: 2`.
3. `test_create` with the idea's `idea_id`, the 2 version labels, and **`validate_only: true`**.
   It returns Kommerce's full record without saving anything: hypothesis, evidence ids, bar
   (break-even and target ROAS, break-even cost per order), budget, dates, engine sizing, and the
   "why" lines. This is the record you put in Figma.
4. The two versions are the two sides of the idea's variable: two angles for an angle test, two
   personas for an audience test, today's offer or page vs the new one for a leak test.

Save the test in Kommerce (`test_create` without `validate_only`) only if the user asks for it.

## 2. Write the briefs (one per version, 5 hooks each)

`brief_write` kind `ai_image`:
- `product_ids`: the idea's product, else the guide's focus product
- `persona_id`, `awareness_levels`: from the idea
- `hooks_per_level: 5`
- `key_message` (600 characters max): the version's angle in one line, the evidence ids from the
  record, the live hooks it must not repeat (from `meta_get` ad names), the visual direction from
  the guide, and one offer from the guide's offer list.

Then read all 10 hooks. Use `brief_update` (`replace_hooks`, `angle`) when:
- a hook appears in both briefs, or repeats a live ad
- a hook doesn't match its version's angle
- a hook breaks `neverSay` / `copyAvoid` or frames a medical or personal condition

Ask Kommerce for text-free visuals (the copy goes on in Figma).

## 3. Generate the backplates

1. `creative_generate` mode `brief`, both briefs, `hook_indexes: [0,1,2,3,4]`, `aspect_ratio: "4:5"`,
   `count_per_hook: 1`, no `confirm`. Show the user the quote (creatives, dollars, wallet balance).
2. After their yes, call again with `confirm: true` and a `request_id`.
3. `operation_get` until done, then `creative_get` for the image URLs.
4. `creative_review` each one (QA). Fix failures with mode `edit` and a note that says what to do.
   Check: the product and packaging match the hero photo, nothing from `imageAvoid`, no baked-in text.

## 4. Build the 10 ads in Figma

Upload the backplates (image pipeline), add them to the Asset Library's "Generated plates" section,
then build the test section on Ad Statics:

- **Status tag:** `KOMMERCE TEST SHAPE · NOT SAVED` (or `SAVED IN KOMMERCE · DRAFT · <test id>` if saved).
- **Left column cards**, straight from the validate_only record:

| Card | Field |
|---|---|
| Hypothesis | `hypothesis`, word for word |
| Evidence | each evidence id with its Kommerce sentence (L-n, META, PAT-n, T-n) |
| Plan | goal, versions, persona · awareness, product, page, format |
| Success criteria | bar: break-even ROAS and cost per order, target ROAS, and where the bar came from |
| Money & engine | budget total, per version per day, dates, engine sizing, stop rules |
| Kommerce notes | the `why` lines |

- **Right column:** "Version A · `<label>`" and a row of 5 ads, then Version B. Each ad is an
  instance of the 4:5 overlay with the backplate as the image fill, the hook as the headline, a
  support line built from approved claims, one offer stamp, and a concept tag under it
  (`version · persona · awareness · angle`, then the hypothesis).
