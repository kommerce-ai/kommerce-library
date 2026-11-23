# Board spec

The page-by-page layout every board follows. It matches both reference boards (Bruised LA
`0Rh9SnpVMuVHvFauCVpUzE`, YES Cacao `qSqsCTNv2geCqNYCUXPGP9`). When this file and a reference board
disagree, the reference board wins; update this file.

## Contents
- File setup
- Page order
- Cover
- Brand Book (01–04)
- Components
- Meta Ad Library
- Asset Library
- Ad Statics

## File setup

- Name: `<Brand> — Static Ad Creative System`. Create with `create_new_file`, then `create_session`
  and pass the sessionId on every Figma call.
- **Colour variables** (one collection, `<Brand> · Color`): every hex in the Kommerce guide palette
  (description "guide"), plus derived tones: pressed accent, secondary text, tertiary text, light
  ground, card ground, white (description "derived"). Set `scopes` to fills, text and strokes.
- **Font:** the brand's own if `listAvailableFontsAsync` has it. Otherwise the closest Google font,
  called a stand-in on the Foundations page so it's easy to swap.
- **Text styles:** `Ad/Display, Ad/Headline, Ad/Title, Ad/Price, Ad/Subhead, Ad/Body, Ad/CTA,
  Ad/Eyebrow, Ad/Legal` and `Board/H1, Board/H2, Board/Lead, Board/Card title, Board/Card body,
  Board/Label`.

## Page order

`Cover · —— Context Engine · Brand Book · Components · Meta Ad Library · Asset Library ·
—— Creative Outputs · Ad Statics · Archives`. The two divider pages and Archives stay empty.

## Cover

1920×1080, ink ground. Left: logo, eyebrow "Kommerce × `<Brand>`", title "`<BRAND>` STATIC AD
CREATIVE SYSTEM", one-line lead, five rule chips taken from the brand's hardest rules (guide
`imageAvoid` / `copyAvoid`), a version and source line. Right: one real lifestyle photo, 720×920.

## Brand Book

Four frames side by side, each with an H2 label 200 px above it.

| Frame | x | Width | Contents |
|---|---|---|---|
| 01 Mood board | 0 | 2400 | Identity card (logo on light and dark, one-liner), hero photo, palette circles, type specimen, one tile per main product line, textures/props in circles, a brand-elements card, review-theme words, a row of 5 lifestyle photos, top 6 Meta statics with spend and ROAS |
| 02 Brand guidelines | 2800 | 2400 | Card rows: Voice · What's working (each card cites L-n) · Claims (safe / never / watch) · Products + prices from the catalogue · Offers · Imagery (good / avoid / formats) · Who we're talking to (active personas) · Competitor angles (reference only) · Pre-launch checklist |
| 03 Foundations | 5600 | 1900 | Swatches bound to the variables, the type ramp with on-brand sample lines, layout rules |
| 04 Mood board detail | 7900 | 3400 | Real ads with spend and ROAS, store photography from the website, "the look" cards, a packaging and catalogue check |

Everything in 02 comes from `brand_get`: voice, rules, approved claims, offers, personas,
learnings, competitor research. Quote the guide; don't paraphrase rules into new ones.

## Components

Variant sets, stacked down the page in this order:

| Set | Variants |
|---|---|
| Logo | On light, On dark (image fill of the real logo) |
| Button | 3 styles: accent, ink, light |
| Chip | 4 styles |
| Offer stamp | 3 styles |
| Price tag | Text = ink / light |
| Review card | one (quote and attribution as text properties) |
| Benefit row | Text = ink / light |
| Legal line | Text = ink / light |
| Concept tag | one (test · version · persona · awareness · angle, then hypothesis) |
| Ad overlay 4:5 and 1:1 | Text Light/Dark × Copy Top/Bottom |
| Ad overlay 9:16 | Text Light × Copy Top/Bottom, with the top 250 / bottom 340 safe zones |

Ad overlays are auto-layout frames: image, scrim, logo and eyebrow absolute; the Copy block anchored
to the bottom or top edge so long headlines grow inward. Headline and support line are text
properties.

## Meta Ad Library

Title, then one paragraph saying where the data came from (account id, lifetime, spend floor, how
many videos were left out). Then sections grouped by the Kommerce label of each picture's angle
(`pattern_get`: Winning, Front-runner, Promising, Losing, Too early). Each card: the image (360×450),
"$spend · ROASx · N orders", "N ads · ad name", "label · angle". Say plainly the label belongs to the
angle. Mark 64 px thumbnails.

## Asset Library

One section per source, in this order:
1. Product photos: every Kommerce product hero, with price and product id
2. Store photography: from the brand's website (newest hero shots first)
3. Logos & brand
4. Approved uploads in the Kommerce library
5. Generated in Kommerce (AI): label each one AI-generated
6. Generated plates for the first test
7. Reference only: templates showing other brands' products, competitor references

## Ad Statics

Title and lead, then one section per test, newest first: the first test from this skill, then every
Kommerce test (T-n). Each section follows the Kommerce record order:

`status tag · title` → left column cards: Hypothesis · Evidence · Plan · Success criteria ·
Money & engine · Where it stands → right column: each version as a labelled row of its ads.

Existing tests show their real creatives (`test_get` creative_ids matched to uploaded hashes).
The first test shows the 10 finished ads, each with a concept tag under it.
