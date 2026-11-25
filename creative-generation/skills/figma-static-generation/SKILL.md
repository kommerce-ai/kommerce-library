---
name: figma-static-generation
job: creative-generation
description: >
  Adds a new test's static ads to a brand's EXISTING Figma creative board. Reads the board's
  previous tests and the brand's Kommerce tests and briefs as reference, gets the new test planned
  in Statics mode (via creative-brief-builder), makes backplates with Kommerce's generate tools
  (reuse, custom direct prompts, edits of real photos, template product bases), QAs each plate's
  product and label with creative_review crops, comments and edits, and builds the test record plus
  finished 4:5 / 1:1 / 9:16 statics on the Ad Statics page using the board's own components. Use
  when someone asks to "add a new test to the Figma board", "make the statics for T-n in Figma",
  "generate statics for [brand]'s next test", or turn a statics brief into ads on the board. Not
  for building a new board (use figma-board-generation) and not for a brief with no Figma output
  (use creative-brief-builder).
owner: som
status: draft
version: 3
updated: 2026-11-25
---

# Figma Static Generation (new test on an existing board)

Adds **one new test** to a brand's Figma creative board that `figma-board-generation` already
built. It never rebuilds the board. It reads what's there (previous tests, components, assets),
gets the next test planned from evidence, and appends that test's record and finished statics to
the **Ad Statics** page.

**Verdict:** Procedure with approval gates. One person and Claude, one sitting (about 45–90
minutes), one output (a new test section on the board). Three points need a person's yes partway
through. They are listed under **Approval gates**.

**How the three creative-generation skills fit together**

| Skill | Job |
|---|---|
| `creative-brief-builder` | Plans the test and writes the brief. No Figma. |
| `figma-board-generation` | Builds a brand's board from scratch, once, at onboarding. |
| `figma-static-generation` (this one) | Takes a statics test and puts its finished ads on the existing board. Every test after the first. |

## Approval gates (stop and ask, never approve on the user's behalf)

1. **The strategy.** The test's question, persona, angle, variable and volume are confirmed with
   the user before any brief is final (creative-brief-builder's strategy check does this).
2. **Spending from the Kommerce wallet.** `creative_generate` without `confirm` returns a quote.
   Show the image count and dollars, and call again with `confirm` only after the user says yes.
   Generated images are also added to the brand's Kommerce library; say so in the same ask. Every
   fix (edit, reroll) is a new spend and gets its own quote. Approving plates in Kommerce
   (`creative_review` decision) also waits for the user's pick.
3. **Saving the test to Kommerce.** `test_create` and `brief_write` only if the user chose that.
   Default is **Figma only**. If the test is already in Kommerce (they gave a T-n), don't create
   another one.

Never publish to Meta, unpause ads, or change a live test from this skill. Never edit, move or
delete an existing test section on the board: this skill only appends.

## What you need before starting

- **The brand name.** It must match a Kommerce brand (`brand_list`).
- **The board URL** (`figma.com/design/...`). If the brand has no board yet, stop and offer
  `figma-board-generation` instead.
- **Where the test comes from**, one of:
  - a brief already written by `creative-brief-builder` (the doc, or pasted markdown), in
    **Statics** mode;
  - a Kommerce test (T-n) that already has briefs;
  - nothing yet: run `creative-brief-builder` first, forcing Statics mode (step 3).
- **Where the test lives:** Figma only (default) or also saved in Kommerce as a draft.
- **Which Figma team.** Call `whoami` and confirm the user has a **Full** seat on the board's team.
- **The Claude desktop app open and online** on the user's computer. Every image upload goes
  through its browser (step 6). If it's offline, stop at step 6 and say so.

Ask for whatever is missing in one message.

## Steps

### 0. Load tools (batch each group in one ToolSearch call)

- **Figma:** `get_metadata, get_screenshot, create_session, use_figma, upload_assets, whoami,
  get_figma_skill`. Read `skill://figma/figma-use/SKILL.md` before the first write. Pass
  `skillNames` on every `use_figma` call.
- **Kommerce:** `brand_list, brand_get, test_list, test_get, test_idea_list, brief_list,
  brief_get, learning_list, pattern_get, pattern_ad_list, creative_list, product_list,
  template_list, template_get, creative_generate, operation_get, operation_cancel, creative_get,
  creative_review, creative_comment` (plus `test_create`,
  `brief_write`, `brief_update` only if saving in Kommerce).
- **Desktop browser:** load all `mcp__remote-devices__Claude_Browser__` tools in one ToolSearch
  call and read the built-in-browser skill first. Claude in Chrome tools work the same way.

If a Kommerce tool name is refused, call `server_get` for the current names.

### 1. Read the board

`create_session` with the board's fileKey; reuse the sessionId on every call.

- `get_metadata` with no nodeId lists the pages. Confirm the board's page order (Cover, Brand Book,
  Components, Meta Ad Library, Asset Library, Ad Statics, Archives). If Ad Statics or Components
  is missing, stop: it isn't a board this skill can extend.
- **Ad Statics:** `get_metadata` on the page, `get_screenshot` on the **last** test section. Note:
  the section's width, the record cards and their order (hypothesis, evidence, plan, success
  criteria, money & engine, then versions with creative slots), the gap between sections, and the
  highest T-n shown. The new section copies this layout exactly and goes below the last one.
- **Components:** find the ad overlay component sets (4:5, 1:1, 9:16), the Concept tag, Offer
  stamp, Button, Logo. In one `use_figma` read, return each set's `componentPropertyDefinitions`
  keys and variant names. Never hard-code a property key: they change when variants are combined.
- **Variables and styles:** list the colour variables and text styles. Use them; don't create new
  ones unless the brief needs a colour the brand guide has and the board lacks (mark it "added").
- **Asset Library:** list the image nodes and their `imageHash` per section (Product photos, Store
  photography, Logos, Approved Kommerce uploads, Generated plates). Existing hashes are reused
  without uploading again.

### 2. Read the reference tests and briefs

In parallel:
- `test_list` (detail full) and `test_get` on every test shown on the board and every live one:
  question, angle, persona, versions, hooks, status, result.
- `brief_list` / `brief_get` for those tests: the hooks and on-image copy already used.
- `learning_list`, `pattern_get` (angle and format), `pattern_ad_list`: what's winning in statics.
- `brand_get` (guide, personas, products, economics, evidence): voice, palette, `neverSay`,
  `copyAvoid`, `imageAvoid`, approved claims, offers.

Build two lists you'll use later:
- **Do not reuse:** every hook, headline and visual already on the board or live in Meta.
- **Board style:** how previous statics were built (which overlay variants, text light/dark,
  copy top/bottom, offer stamp style, plate type). The new ads should look like they belong.

### 3. Get the test (Gate 1)

- **Brief given:** check it's Statics mode and has a filled §6 Creative briefs table. If it's
  another mode, stop and say this skill only builds statics.
- **T-n given:** `test_get` + `brief_get`; rebuild the §6 rows from the briefs' `says` / `shows`.
- **Nothing given:** run `creative-brief-builder` with the reference tests from step 2, telling it
  the mode is **Statics** (skip its mode round, keep its package round). Its strategy check is
  Gate 1. If creative-brief-builder isn't available, say so and stop; don't plan the test here.

Then check the brief against the **Do not reuse** list. A repeated hook or headline goes back to
the user with a replacement from the brief's ranked options, never silently swapped.

The test label is the highest T-n across Kommerce and the board, plus one.

### 4. Plan each ad's plate

For every row in §6 (A1, A2, B1 …), pick where its image comes from. Reuse first, because it's
free and already on-brand; generate when the brief's visual doesn't exist yet.

| Option | When | Tool |
|---|---|---|
| **Reuse: board image** | The brief's "Image visual" matches a product photo, store photo or approved creative already in the Asset Library | Existing `imageHash`, no spend |
| **Reuse: Kommerce creative** | An approved creative not yet on the board fits | `creative_list`, then upload (step 6) |
| **Direct prompt** (custom plate) | A specific scene the brief describes: a setting, props, light, a hand holding the product, a flat-lay. The most control | `creative_generate` mode `direct` |
| **Edit a real photo** | A real board or website photo is close but needs a new background, crop, season or prop | `creative_generate` mode `edit` with `image_url` + `note` |
| **Template + product base** | The brief names a layout family (comparison, ingredient feature, hero product …) and a Kommerce template fits | `template_list` / `template_get`, then mode `product_base` |
| **Full Kommerce ad** (copy rendered in) | Only when the user wants a Kommerce-rendered version next to the Figma ones, and the test is saved in Kommerce | mode `brief` with `brief_ids` + `hook_indexes`, or `test_id` |

Rules for every generated plate:
- **Text-free** (except the brief option): the copy lives in the Figma overlay so it stays editable.
- **Matched pairs** (A1/B1) share one plate and differ only in the variable's words.
- **Brand rules first:** no AI people if `imageAvoid` bans them; packaging must be the current
  version (compare with the newest product photo or website image).
- **Leave room for the copy:** say where the product sits and that the top or bottom third (the
  side the overlay variant puts copy) stays calm and uncluttered.

**Writing a direct prompt.** Mode `direct` sends the prompt straight to the model: no brief, no
template, no guardrails compiled in. So the prompt carries everything:
- Describe what to SHOW: subject, the product's exact role and position, setting, props, light,
  palette (the guide's hexes in words), camera height, where the empty copy space is.
- Never name what you don't want ("no text", "no people"): naming it reliably renders it. Say
  "clean, uncluttered surface", "an empty kitchen counter" instead.
- References do the identity work: `reference_product_ids` (the hero product, always),
  `reference_creative_ids` (a winning ad's mood), `reference_urls` (a board or website photo).
  Up to 6 of each.
- Keep the scene inside the brand's photography direction from `brand_get` guide.
- The prompt lint runs with the quote: fix its findings before confirming.

**Model, size and resolution.**
- `fal-ai/nano-banana-pro/edit` (default): best product identity. Use **4K**, because label text
  degrades below 4K.
- `openai/gpt-image-2/edit`: when the label or packaging text must be legible and exact (max 2K).
- `fal-ai/bytedance/seedream/v5/lite/edit`: cheap fallback if the default is rate-limited.
- `aspect_ratio` per placement: render the 4:5 and, if Stories/Reels are on, a separate 9:16 of
  the same scene. 1:1 crops from the 4:5 in Figma unless the product would be cut.
- `count` / `candidates`: 2–3 per plate so there's a choice; more costs more.
- Pass `request_id` (test + ad id + attempt) so a retry never doubles the spend.

**Custom plates go through the backplate generator.** For every **Direct prompt** row, follow
`static-backplate-generator/BACKPLATE.md` (in this skill's folder) from its stage 1 to stage 7: plate
card, product lock, direction, scene and layout map, the compiled nine-line prompt and its lint,
Kommerce generation, and self-review. Its prompt is compiled from cards, never typed, so the
guidance below on writing a direct prompt is what its compiler already does. Use its layout map
for the copy side the board's overlay variant puts copy on. Its quotes are this skill's Gate 2.

Write the plan as a table (ad id → option → model, size → references → prompt summary) and show it
with the Gate 2 quote.

### 5. Generate and QA the plates (Gate 2)

1. **Quote.** Call `creative_generate` for each plate without `confirm`. Show the plate plan, every
   quote and any prompt-lint findings together, with the total. For `product_base`, say that every
   later ad from that template and product inherits the base.
2. **Generate** with `confirm` only after a yes. `operation_get` until done (a 4K render takes about
   two minutes), then `creative_get` for the URLs. `operation_cancel` stops renders not yet sent.
3. **Product bases first.** If a `product_base` ran, review it and approve or reject it with
   `creative_review base_ids` before generating anything that builds on it.
4. **Inspect every plate** with `creative_review` (no decision) for the QA rubric: craft, product
   truth, brand identity, claims, AI tells, the brand's own checks. Then read the product itself:
   - `regions` (e.g. `center`, `bottom-third`) or `boxes` around the pack for magnified crops;
   - check the **label**: product name, flavour/variant, size, logo and packaging version match the
     catalogue and the newest product photo; no invented or garbled text, no extra products;
   - check the copy space is clean, and there's no baked-in text, watermark or stray logo;
   - check against `imageAvoid` and the brand's photography direction.
5. **Fix, don't paint over.** A custom plate from the backplate generator is fixed its way: change
   the card, recompile, generate fresh; never `edit` the image. For the other plate types (edits
   of real photos, template product bases), for each problem, `creative_comment` pinned to the region (`anchor`),
   written as what to DO ("make the label read 'Salted Caramel 50g' as on the product photo"). Then
   `creative_generate` mode `edit` with the `comment_ids`; it re-runs QA on the new version. If the
   label still won't hold, switch that plate to `openai/gpt-image-2/edit`. Use `reroll` only when
   the whole render is wrong. Each fix is a new quote: confirm before spending.
6. **Show the plates** (thumbnails or URLs, with QA findings) and let the user pick. On their yes:
   `creative_review` decision `approve` for the chosen ones (`override_reason` if approving past a
   non-blocking finding, saying why), and `pairs` to attach each 9:16 to its 4:5. Leave the unused
   candidates untouched.

### 6. Upload the new images to Figma

Same route as `figma-board-generation` step 4, because the cloud workspace can't reach image hosts
or Figma's upload endpoint:

1. `upload_assets` with `count: N` and `currentPageId` = Archives (staging), right before
   uploading: the `submitUrl`s are single-use and expire after 10 minutes.
2. In the desktop browser, open a tab on each image's own origin (fetch is same-origin only).
3. One `javascript_tool` call per host, in parallel: `fetch` → `createImageBitmap` →
   `OffscreenCanvas` (long side capped at 2400) → `convertToBlob` `image/jpeg` 0.92 (`image/png`
   for anything needing transparency) → `FormData` field `file` → POST to the submitUrl. Return
   `{name: imageHash}`.
4. **Always re-encode.** Kommerce images are WebP, which uploads but renders blank. AVIF is
   rejected; so is anything over 10 MB.
5. Copy each new plate into the Asset Library's **Generated plates for the test** section, labelled
   with the T-n and ad id. Then delete the staging nodes on Archives.

### 7. Build the test section on Ad Statics

One `use_figma` call for the record, one for the ads. A call is all-or-nothing: if it errors,
nothing from it was saved, so fix and rerun the whole call.

- **Section frame** below the last test, same width and gap, named `T-n · Persona · Angle · What
  is tested` (the brief's test title).
- **Record cards**, in the board's order, filled from the brief: Hypothesis, Why, Evidence (tag ·
  fact · strength), Plan (persona, awareness, angle, variable, offer, landing page, ad names),
  Success / bar, Money & engine (budget, dates, stop rule). Use the board's text styles.
- **Versions:** one row per version (ad set), its label, then its ads.
- **Each ad** is an **instance** of the board's overlay component, never a detached copy:
  - size from the brief's Mode row (4:5 and 1:1; 9:16 if Stories/Reels are on, keeping the top
    250 / bottom 340 px safe zones clear);
  - the variant that matches the board style (text light/dark for the plate, copy top/bottom);
  - Image copy → overlay properties: **Headline**, support line (Subline), offer (Offer stamp
    variant, or hidden if "—"); set them by the keys read in step 1;
  - image fill = the plate's hash, `scaleMode` FILL, product kept clear of the copy block;
  - a **Concept tag** under the ad: ad id · lever · evidence tag;
  - a small **Meta text card** next to it: Ad headline (chars) · CTA · primary text (chars), from
    the brief. That copy is not on the image.

### 8. Check and report

- `get_screenshot` the new section. Look for clipped or overflowing headlines, variants rendering
  black, blank image fills, the product hidden behind copy, text inside the 9:16 safe zones.
- Re-read every on-image word against `neverSay` / `copyAvoid` and the **Do not reuse** list.
- Confirm nothing outside the new section and the Asset Library plates changed.
- If saving in Kommerce was chosen (Gate 3): `test_create` (draft, titled with the test title),
  `test_get` for version ids, `brief_write` per version. Show versions, budget and bar first.
- Report in a few lines: the link to the new section (node-id), the test title and volume line,
  which plates were reused vs generated, the generation cost, whether it's in Kommerce, and every
  flag (repeated hooks replaced, low-res images, assumed numbers, blockers from the brief's QA).

## What good looks like

- The new section sits below the last test and looks like the earlier ones: same record cards,
  same overlay components, same type and colour.
- Every ad is a live component instance with its copy in editable text, not baked into the image.
- Every ad's words match the brief's §6 row exactly, and no hook or headline repeats one already on
  the board or live in Meta.
- Every image is real or Kommerce-generated and approved; matched pairs share one plate.
- Every number on the record traces to Kommerce or Meta, with its tag.
- Spending and anything saved in Kommerce happened only after the user said yes.
- Nothing else on the board changed.
- `OPEN:` the user's own success test for this skill (e.g. "the designer ships the statics
  without rebuilding them"). (Som)

## What goes wrong

This skill hasn't run yet. These come from the `figma-board-generation` run on YES Cacao
(23 Nov 2026), and they apply here:

- **Images can't be downloaded from the cloud workspace.** Fix: the desktop-browser route (step 6).
- **WebP uploads render blank; files over 10 MB are rejected.** Fix: re-encode, cap at 2400 px.
- **Known from Kommerce's creation guide (not yet hit here):** label text degrades below 4K on the
  default model; naming what you don't want in a direct prompt renders it; direct mode applies no
  brand guardrails, so `creative_review` is the only check; a `product_base` is inherited by every
  later ad from that template and product.
- **Kommerce's brief writer repeated one hook across all briefs.** Fix: the **Do not reuse** check
  in step 3; this skill takes its copy from creative-brief-builder instead.
- **`brief_write` rejects key messages over 600 characters.**
- **Variant paints rendered black** after `combineAsVariants`. Fix: rebind the paint with the
  variable's resolved colour as the base.
- **Component property keys changed** after combining variants, and a page build failed. Fix: read
  keys from `componentPropertyDefinitions` (step 1).
- **Long headlines pushed the button off the ad.** The board's overlays are bottom-anchored
  auto-layout; if a headline still overflows, pick the brief's next-ranked headline rather than
  shrinking the type.
- **A test was saved in Kommerce before the user wanted that.** Fix: Gate 3, Figma-only default.
- **A live test had spent $0 because its ad sets were paused.** Only `test_get` showed it; flag
  it if a reference test reads that way.

## Examples

- `OPEN:` no runs yet. Three that went well and three that went badly, with the reason each was
  which, once it has run. (Som)

## Open questions

- `OPEN:` Default plate source when the brief is `static_design`: real photography from the Asset
  Library first (current rule), or always generate? (Som)
- `OPEN:` Should the test default to being saved in Kommerce, given it's not the brand's first?
  Currently Figma only. (Som)
- `OPEN:` Who approves the new statics before they go to Meta, and is that approval marked on the
  board? (Som / Kendall)

## Version history

| Version | Date | What changed |
|---|---|---|
| 3 | 2026-11-25 | Custom plates (Direct prompt rows) now run through the bundled `static-backplate-generator`: cards, compiled prompt, lint, Kommerce generation, self-review. That generator now makes images only through Kommerce, with no fal or Gemini keys |
| 2 | 2026-11-24 | Added Kommerce generation options (direct prompt, edit a real photo, template + product base, full Kommerce ad), model choice, and plate QA with label crops, comments and edits. Som wanted custom backplates and real product-label checks |
| 1 | 2026-11-24 | First version, written with Som: adds new test statics to an existing board, using creative-brief-builder for the test |
