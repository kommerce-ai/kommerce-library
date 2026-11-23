---
name: figma-board-generation
job: creative-generation
description: >
  Builds a complete, ready-to-use Figma static-ad creative board for a new Kommerce client, using the
  Figma MCP and the Kommerce MCP together: cover, brand book, components, Meta ad library and asset
  library filled with real images, plus a first test (2 versions × 5 ads) with Kommerce-generated
  backplates placed in finished ads. Use when a new brand is onboarded in Kommerce and needs its
  creative board, or when someone asks for "a Figma board like Bruised LA / YES Cacao for <brand>".
owner: som
status: ready
version: 2
updated: 2026-11-23
---

# Figma Board Generation

Turns a brand that exists in Kommerce into a finished Figma board the team can use the same day.
Every page matches the two reference boards, every image is real, every number comes from Kommerce
or Meta, and the first test is ready to launch.

## Reference boards

Copy the structure of these two boards. Open both before building.

| Board | fileKey | Shows best |
|---|---|---|
| Bruised LA — Static Ad Creative System | `0Rh9SnpVMuVHvFauCVpUzE` | Brand book depth, component variant sets, Meta ad library grouped by Kommerce label, test record layout |
| YES Cacao — Static Ad Creative System | `qSqsCTNv2geCqNYCUXPGP9` | The full build done with this skill: real-image pipeline, 4-part brand book, overlay templates, asset library sections, tests with real creatives in each version |

## Inputs

- Brand name (must match `brand_list` in Kommerce).
- Figma team: call `whoami` and use a plan where the user has a **Full** seat.
- The Claude desktop app open and online on the user's computer (images upload through its browser).

Nothing else is needed. Don't ask for anything Kommerce already holds.

## Workflow

Copy this checklist into the task list and tick it off:

```
- [ ] 1. Load tools and read both reference boards
- [ ] 2. Pull the brand's context from Kommerce and Meta
- [ ] 3. Create the file, pages, colour variables and text styles
- [ ] 4. Upload every real image through the desktop browser
- [ ] 5. Build Cover, Brand Book, Components, Meta Ad Library, Asset Library, Ad Statics
- [ ] 6. Shape the first test from Kommerce (2 versions × 5 ads)
- [ ] 7. Generate backplates in Kommerce and build the 10 finished ads
- [ ] 8. Check every page, clean up, report
```

**1. Tools and references.** Load the Figma, Kommerce and desktop-browser tools in one ToolSearch
call per server. Read the Figma skills `figma-use`, `figma-generate-design`, `figma-generate-library`
and `figma-create-new-file` before the first write. Then `get_metadata` and screenshots of every page
of both reference boards. → [references/board-spec.md](references/board-spec.md)

**2. Context.** `brand_get` (guide, personas, products, evidence, economics, learnings; full),
`test_list`, `test_get` for each live test, `test_idea_list`, `pattern_get`, `creative_list`,
`template_list`, and lifetime ad-level `meta_get` with creatives. Group the Meta statics with
[scripts/group_meta_statics.py](scripts/group_meta_statics.py).

**3. File setup.** `create_new_file` → `create_session` → 9 pages, colour variables (guide hexes plus
derived tones), text styles, brand font or a labelled stand-in. → [references/board-spec.md](references/board-spec.md)

**4. Images.** The cloud workspace can't reach image hosts or Figma uploads; the user's desktop
browser can. Stage every image on the Archives page, keep the hash map, delete staging at the end.
→ [references/image-pipeline.md](references/image-pipeline.md), [scripts/upload-images.js](scripts/upload-images.js)

**5. Pages.** One `use_figma` call per page, pages in parallel, following the page spec exactly.
→ [references/board-spec.md](references/board-spec.md), [references/figma-build-notes.md](references/figma-build-notes.md)

**6. First test.** Kommerce decides the shape, the hypothesis, the evidence, the bar and the budget.
Never write any of these yourself. → [references/first-test.md](references/first-test.md)

**7. Backplates and ads.** Quote, confirm, generate, review, upload, place.
→ [references/first-test.md](references/first-test.md)

**8. Check and report.** One screenshot per page; fix clipped text, black variants, blank fills.
Delete staging. Report what's on each page and every issue found in the account.

## Rules

- **Real only.** Product photos, logo, website photos, Meta statics and Kommerce creatives. Never
  redraw a logo or a product, never use stock or AI images where a real one exists.
- **No invented numbers or claims.** Every price, spend, ROAS, learning (L-n), test (T-n) and claim
  comes from Kommerce or Meta and passes the brand guide's `neverSay` and `copyAvoid`.
- **Spend needs a yes.** `creative_generate` without `confirm` gives the quote; show it and wait.
- **Read-only on Meta.** Never publish, unpause or change a live campaign or test.

## Done when

- All 9 pages exist in the reference order; no empty image slots, no placeholder text.
- Brand book (01 Mood board, 02 Guidelines, 03 Foundations, 04 Detail), components as variant sets,
  Meta ad library, asset library: all built with real images.
- Ad Statics has every existing Kommerce test with its real creatives, plus the first test:
  Kommerce's record (hypothesis, cited evidence, plan, bar, budget) and 2 versions × 5 finished ads
  on Kommerce-generated backplates.
- The final message lists issues found in the account (paused ad sets, products missing from the
  catalogue, packaging changes on the website, low-res logo, assumed break-even).

## Version history

| Version | Date | What changed |
|---|---|---|
| 2 | 2026-11-23 | Rebuilt as a skill with references and scripts; YES Cacao added as the second reference board; first test set to 2 versions × 5 ads shaped entirely by Kommerce; dropped draft status, open questions and sign-off |
| 1 | 2026-11-23 | First version, filed from the YES Cacao board build |
