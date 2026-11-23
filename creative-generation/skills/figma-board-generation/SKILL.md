---
name: figma-board-generation
job: creative-generation
description: >
  Build a new brand's Figma static-ad creative board from the agency's reference boards, using the
  Figma MCP and the Kommerce MCP together: real images, logo, brand book, components, Meta ad
  library, asset library, and one test with Kommerce-generated backplates placed in finished ads.
  Use when a new brand is onboarded in Kommerce and needs its creative board, or when someone asks
  to "make a Figma board like Bruised/Omi for <brand>".
owner: som
status: draft
version: 1
updated: 2026-11-23
---

# Figma Board Generation (new brand)

Builds one Figma file for one Kommerce brand. It copies the page structure of the agency's existing
client boards (Bruised LA, Omi) and fills every page with real data and real images from the
Kommerce MCP, the brand's Meta account and the brand's own website. It ends with one test ready:
briefs, Kommerce-generated backplates, and finished ads in Figma.

**Verdict:** Procedure with approval gates. One person and Claude, one sitting (about 1–2 hours),
one output (the Figma board). Two points need a person's yes partway through. They are listed
under **Approval gates**.

## Approval gates (stop and ask, never approve on the user's behalf)

1. **Spending from the Kommerce wallet.** `creative_generate` without `confirm` returns a quote.
   Show the image count and dollars, and call again with `confirm` only after the user says yes.
   Generating images also adds creatives to the brand's Kommerce library; say so in the same ask.
2. **Saving anything to Kommerce besides generated images.** Tests (`test_create`) and briefs are
   saved only if the user chose that. Default is **Figma only**. If they say "not in Kommerce",
   do not create or keep a test record.

Never publish to Meta, unpause ads, or change a live test from this skill.

## What you need before starting

- **The brand name.** It must match a Kommerce brand (`brand_list`).
- **Reference board URLs** from the client folder, pasted by the user. The Figma MCP cannot list a
  Figma project folder, so ask for the links. If none are given, use the Bruised LA board
  (fileKey `0Rh9SnpVMuVHvFauCVpUzE`) as the structural reference.
- **Where the test lives:** Figma only (default) or also saved in Kommerce as a draft.
- **Which Figma team.** Call `whoami` and use a plan where the user has a **Full** seat (a View seat
  can't edit). Say which team you picked.
- **The Claude desktop app open and online** on the user's computer. Every image upload goes through
  its browser (step 4). If it's offline, stop at step 4 and say so.

Ask for whatever is missing in one message.

## Steps

### 0. Load tools (batch each group in one ToolSearch call)

- **Figma:** `get_metadata, get_screenshot, create_new_file, create_session, use_figma,
  upload_assets, whoami, get_figma_skill`. Read `skill://figma/figma-use/SKILL.md`,
  `skill://figma/figma-generate-design/SKILL.md` and `skill://figma/figma-create-new-file/SKILL.md`
  before the first write; `figma-generate-library` for component sets. Pass `skillNames` on every
  `use_figma` call.
- **Kommerce:** `brand_list, brand_get, product_list, persona_list, pattern_get, pattern_ad_list,
  meta_get, test_list, test_get, test_idea_list, creative_list, template_list, brief_write,
  brief_update, creative_generate, operation_get, creative_get, creative_review`
  (plus `test_create` / `test_archive` only if saving in Kommerce).
- **Desktop browser:** load all `mcp__remote-devices__Claude_Browser__` tools in one ToolSearch call
  and read the built-in-browser skill first. Claude in Chrome tools work the same way.

### 1. Read the reference board(s)

- `get_metadata` with no nodeId lists the pages; then `get_metadata` on each page and
  `get_screenshot` on the cover.
- Page order: **Cover / —— Context Engine / Brand Book / Components / Meta Ad Library /
  Asset Library / —— Creative Outputs / Ad Statics / Archives.** The two divider pages and
  Archives stay empty.
- Brand Book holds four frames side by side, each labelled above: **01 Mood board** (x 0),
  **02 Brand guidelines** (x 2800), **03 Foundations** (x 5600), **04 Mood board detail** (x 7900).
- Note the component families and the Ad Statics record layout (hypothesis, evidence, plan,
  success criteria, money & engine, then versions with creative slots). Mirror them; don't invent
  new page types.

### 2. Pull the brand context from Kommerce (in parallel)

- `brand_get`: sections guide, personas, products, evidence, economics, learnings; `view: full`.
  The guide has voice, palette, typography, logo_url, photography direction, `neverSay`,
  `copyAvoid`, `imageAvoid`, approved claims and offers. Every word on the board must pass these.
- `test_list` (detail full), `test_idea_list`, `pattern_get` (dimension angle), `creative_list`
  (approved uploads, approved/ready generations), `template_list` (owned_only).
- `meta_get`: view performance, level ad, time lifetime, include `[creative, tags]`,
  filter `min_spend: 25`, limit 200. The result usually overflows to a file: parse it with python,
  keep statics (rows with no `video_id`), group by image filename, sum spend / orders / revenue per
  picture, keep the angle tag.
- `test_get` on every live test: it lists each version's `creative_ids` and its Meta delivery
  state. This is how you catch paused ad sets.

### 3. Create the file and the foundations

- `create_new_file` named "`<Brand>` — Static Ad Creative System", then `create_session` with the
  new key; reuse the sessionId on every call.
- Create the 9 pages in one `use_figma` call.
- Colour variable collection: the guide's hexes (marked "guide") plus a few derived tones
  (pressed, secondary text, tertiary text, light ground, card ground, white), marked "derived".
  Set `scopes` explicitly.
- Fonts: the brand's font if `listAvailableFontsAsync` has it; otherwise the nearest Google font,
  labelled a stand-in everywhere it appears.
- Text styles: Ad/Display, Headline, Title, Price, Subhead, Body, CTA, Eyebrow, Legal and
  Board/H1, H2, Lead, Card title, Card body, Label.

### 4. Get every real image into Figma (the critical step)

Claude's cloud workspace can't reach image hosts or Figma's upload endpoint, so every image goes
through the user's desktop browser:

1. `upload_assets` with `count: N` and `currentPageId` = the Archives page (staging). It returns
   single-use `submitUrl`s that expire after 10 minutes, so request them right before uploading.
2. Open a tab on the image's own origin (`preview_start` / `navigate`). `fetch()` only works
   same-origin, so group images by host and navigate to one image of each host first. On a Shopify
   store use relative paths: `/cdn/shop/files/<file>&width=2400`.
3. One `javascript_tool` call per host, everything in parallel with `Promise.all`:
   `fetch(src)` → `createImageBitmap` → `OffscreenCanvas` (long side capped at 2400) →
   `convertToBlob` as `image/jpeg` 0.92 (`image/png` for logos, to keep transparency) →
   `FormData` field `file` with a readable filename → POST to the submitUrl. Return a
   `{name: imageHash, size}` map and save it to a file in the workspace.
4. **Always re-encode.** WebP uploads return a hash but don't render in Figma. AVIF is rejected.
   Files over 10 MB are rejected.
5. Reuse hashes anywhere with `fills = [{type: 'IMAGE', imageHash, scaleMode}]`. When every page is
   built, delete the staging nodes on Archives.

Sources:
- Kommerce product heroes (`storage.googleapis.com`) and the guide's `logo_url`
  (`firebasestorage.googleapis.com`).
- Approved Kommerce uploads and generations (`image_url` from `creative_list`).
- Meta statics (`media_url` from `meta_get`, `scontent-*.fbcdn.net`). URLs containing
  `stp=...p64x64` are 64 px thumbnails: mark them as such on the board.
- The brand's website: read hero/product `img` srcs with `javascript_tool`; take the logo from there
  if Kommerce's copy is tiny.

Screenshot the staging page once as a contact sheet so you know what each image is before placing it.

### 5. Build the pages (one `use_figma` call per page; pages in parallel)

A `use_figma` call is all-or-nothing: if it errors, nothing from that call was saved. Fix the bug
and rerun the whole call.

- **Cover** (1920×1080, ink ground): logo, eyebrow "Kommerce × `<Brand>`", title "`<BRAND>` STATIC AD
  CREATIVE SYSTEM", lead, rule chips from the brand's hardest rules, version/source line, real hero
  photo (720×920).
- **Brand Book**
  - 01 Mood board: identity card with logo on light and dark, hero photo, palette circles, type
    specimen, one tile per main product line, textures/props in circles, a brand-elements card,
    review-theme words, a lifestyle photo row, top Meta statics.
  - 02 Guidelines: card rows for Voice, What's working (cite L-n), Claims (safe / never / watch),
    Products + prices from the catalogue, Offers, Imagery, Personas, Competitor angles, a pre-launch
    checklist.
  - 03 Foundations: swatches bound to the variables, type ramp with on-brand sample lines, layout rules.
  - 04 Detail: real ads with spend and ROAS, store photography, "the look" cards, a
    packaging/catalogue check.
- **Components**, as variant sets: Logo (On light / On dark, image fill), Button (3 styles),
  Chip (4), Offer stamp (3), Price tag, Review card, Benefit row (Ink / Cream), Legal line,
  Concept tag, Ad overlay 4:5 and 1:1 (Text Light/Dark × Copy Top/Bottom), 9:16 (top 250 / bottom
  340 safe zones). Build ad templates as auto-layout frames with image, scrim, logo and eyebrow set
  to `layoutPositioning: 'ABSOLUTE'` and the Copy block anchored with `primaryAxisAlignItems`
  MAX/MIN, so long headlines grow away from the edge instead of clipping.
- **Meta Ad Library:** every unique static picture with spend, ROAS, orders and number of ads,
  grouped by the Kommerce standing of its angle (`pattern_get`). Say plainly the label belongs to
  the angle, not the single picture.
- **Asset Library** sections: Product photos (Kommerce heroes, price and product id), Store
  photography (website), Logos & brand, Approved Kommerce uploads, Generated in Kommerce (AI, flag
  before shipping), Generated plates for the test, Reference only. Templates showing other brands'
  products go in Reference only.
- **Ad Statics:** one section per Kommerce test (T-n) in record order, real creatives in each
  version slot (`creative_ids` from `test_get` matched to uploaded hashes), then the new test.

### 6. One test, ready to run

1. Pick the shape from the evidence: `test_idea_list` plus the learnings (the audience closest to
   break-even, the strongest click and checkout angles, the best landing page). Default: 3 versions,
   one angle each, one persona, one awareness level.
2. `brief_write` kind `ai_image`, one per version: `product_ids` [hero], `persona_id`,
   `awareness_levels`, `hooks_per_level: 3`. `key_message` must be **600 characters or fewer**.
   Name the angle, the evidence ids, the live hooks it must not reuse, the visual, one offer.
3. Read the hooks. Kommerce's writer often repeats a hook across briefs or drifts off-angle. Fix
   with `brief_update` (`replace_hooks`, `angle`) so each version tests one distinct angle with new
   hooks only. Remove anything that frames a condition, uses `neverSay` words, or copies a live ad.
4. **Gate 2:** only if the user chose Kommerce, run `test_create` with `validate_only` first, show
   the sizing, then save the draft. Otherwise the test record lives only in Figma.
5. Build the test section in Figma: record cards, then 3 hooks × 3 versions as instances of the 4:5
   overlay (headline, support line, offer variant), a concept tag under each ad.

### 7. Backplates through Kommerce

- `creative_generate` mode `brief` with the brief_ids and `hook_indexes` (or `product_base` for
  clean product plates, or `direct` with `reference_product_ids` for text-free scenes). Ask for
  text-free plates so the Figma overlay carries the copy.
- **Gate 1:** call once without `confirm`, show the quote, call with `confirm` only after a yes.
- Wait with `operation_get`, then `creative_get` for the image URLs. Run `creative_review` for QA.
  Check bar mold / product, packaging and copy against `imageAvoid` and `copyAvoid`; fix failures
  with mode `edit` and a note. Regenerate a render with baked-in text rather than painting over it.
- Upload approved renders through step 4 and set them as the image fill in each ad's image slot.

### 8. Check and report

- Screenshot each page once after building it. Look for clipped text, variants rendering black,
  blank image fills.
- Delete the Archives staging nodes. Divider pages and Archives stay empty.
- Report in a few lines: what's on each page, the test, the generation cost, and every flag found
  (paused ad sets, products missing from the Kommerce catalogue, packaging changes on the website,
  low-res logo, 64 px thumbnails, assumed break-even).

## What good looks like

- Every page of the reference board exists, in the same order, with no empty image slots except the
  ones the user chose to leave empty.
- Every image is real: Kommerce product heroes, the official logo, the brand's own website photos,
  the account's real Meta statics, Kommerce creatives. No redrawn logos or products.
- Every number on the board traces to Kommerce or Meta (spend, ROAS, orders, prices, learnings by
  L-n, tests by T-n). Nothing invented; missing values say so.
- Every claim on the board passes the brand guide's `neverSay` / `copyAvoid` rules.
- The test section has 3 versions × 3 distinct, new hooks, each ad built from the overlay component
  with a Kommerce-generated backplate, a concept tag, and one offer.
- Spending and anything saved in Kommerce happened only after the user said yes.
- The final message lists the flags found, so the team acts on them.

## What goes wrong

From the first run (YES Cacao, 23 Nov 2026):

- **Images couldn't be downloaded from the cloud workspace.** Its network blocks Kommerce storage,
  Meta's image servers, Shopify's CDN and Figma's upload endpoint. Fix: the desktop-browser upload
  route in step 4.
- **WebP images uploaded but showed blank in Figma.** Kommerce uploads, templates and generations are
  WebP. Fix: re-encode everything to JPEG/PNG in the browser before upload.
- **Five Kommerce product photos were over Figma's 10 MB limit.** Fix: cap the long side at 2400 px.
- **Some Meta images came back as 64 px thumbnails**, including the top spender. Not fixed; mark them.
- **Kommerce's logo file was 109×50 px** (the website's too). Flag it and ask the brand for a vector.
- **A test was saved in Kommerce before the user wanted that.** The user then said "don't create a
  test yet" and "not in Kommerce", and the draft had to be archived. Fix: Gate 2, Figma-only default.
- **The brief writer returned the same "reread that email" hook in all three briefs**, and one brief
  had no hook for its own angle. Fix: step 6.3.
- **`brief_write` rejected key messages over 600 characters.**
- **The orange button and gold offer stamp rendered black** after `combineAsVariants`, even with
  correct variable bindings. Fix: rebind the paint using the variable's resolved colour as the base.
- **Component property keys changed after combining variants** (`Label#2:0` → `Label#21:1`) and a
  whole page build failed. Fix: read keys from `set.componentPropertyDefinitions`.
- **Long headlines pushed the button off the ad.** Fix: bottom-anchored auto-layout templates.
- **`figma.createAutoLayout()` frames come with a white fill**, and `resize()` fixes the axis size
  (a 10,000 px frame collapsed to 240 px). Set `fills = []` and `primaryAxisSizingMode = 'AUTO'`.
- **The "brand templates" in Kommerce were other brands' layouts** (Kenko, a PB&J bar). They go in
  Reference only.
- **A live test had spent $0 because both ad sets were paused in Meta.** Only `test_get` showed it.

## Examples

- **Went well — YES Cacao (23 Nov 2026):** Board built from the Bruised LA reference with 100 real
  images (Kommerce heroes, website photos, 25 Meta statics, approved T-3 creatives). It surfaced
  three things the team didn't know: T-3's ad sets were paused, the site sells SOURCE FIELD (not in
  the catalogue), and the site shows 2026 packaging the Kommerce heroes predate.
  Figma: https://www.figma.com/design/qSqsCTNv2geCqNYCUXPGP9
- **Went badly — same run, first pass:** The first version had empty image slots and placeholder
  text instead of images, because the cloud workspace couldn't download anything. The user had to
  ask a second time for real images. That's why step 4 is the critical step.
- `OPEN:` Two more good and two more bad runs needed before this can be `ready` (see Open questions).

## Open questions

- `OPEN:` Steps 6.5 and 7 haven't run end to end yet. On the first run the user stopped the test
  before backplates were generated, so the backplate-to-finished-ad loop is untested. (Som)
- `OPEN:` Is the agency's reference board always Bruised LA, or does each client category have its
  own (e.g. Omi for devices)? (Som)
- `OPEN:` Default number of versions and hooks per test: 3 × 3 was used; confirm. (Som)
- `OPEN:` Who signs off a board before it's shared with the client? (Som / Kendall)

## Version history

| Version | Date | What changed |
|---|---|---|
| 1 | 2026-11-23 | First version, filed from the YES Cacao board build in Claude (Som) |
