# Scene decisions

How the four inputs (brief, product truth, brand rules, evidence) set every scene decision, and what marker each decision becomes.

## Contents
- The order when inputs disagree
- The matrix
- Picking the shot type
- Product truth overrides
- Copy load sets the room
- Evidence: what to pull and where it lands

---

## The order when inputs disagree

1. **Product truth.**
2. **Brand rules.**
3. **The brief.**
4. **Evidence.**

A scene can change; the product can't. If the brief asks for something the product truth rules out, such as a tight hand shot of a 25 mm pendant, follow the truth, and record the conflict in `brief.conflicts` so the user sees it.

## The matrix

Read across a row. Each decision draws on all four inputs, and becomes the marker in the last column.

| Decision | From the brief | From product truth | From brand rules | From evidence | Marker |
|---|---|---|---|---|---|
| Shot type | Awareness stage and angle | Size; whether the label carries identity; number of variants | Allowed formats (e.g. no faces, no models) | Shot types that won or lost | Shot type matches the plate brief |
| Setting | The persona's moment: who, where, when | Where the product is really used | Style family: candid, editorial, studio | Settings that won | The setting reads as the brief's moment at a glance |
| Props | The angle's story | Ingredients, notes, how it's used | Banned objects; anything that looks like another brand | Props that stole focus | Two or three props, each traced to the product story; nothing branded |
| Light | Mood and time of day | Finish (glass, frost, matte, gloss) and how light shows it | Colour grade, never-colours | The yellow-cast lesson: no warm grade on warm sources | One key light on the product; neutral white balance |
| Backdrop and palette | Emotional register | True colour, so the backdrop contrasts or matches on purpose | Brand palette, never-colours | Palettes of past winners | Product stands out from the backdrop; no banned colour |
| Placement | Formats; offer-led or angle-led | Shape; the face that must show (label front) | Space for a logo or legal line | Crops that cut the product | Product in its band in both crops, label to camera |
| Copy zone | Copy load: headline, subhead, offer items | The product never enters it | Type styles, Meta's safe zones | Text lost in shadows (YES Cacao) | The zone is calm, even in tone, and big enough for the copy |

**Worked example: Ruth+Bo Eve.**
- **Shot type:** a close single-bottle shot, because the label is the identity.
- **Setting:** a bedside table in the morning.
- **Props:** pale roses for the rose note, white linen, an open book.
- **Light:** soft daylight from the left.
- **Backdrop:** a pale blush wall, tone on tone with the rose label.
- **Placement:** centred, 42–64% of the height, 40% of the width.
- **Copy zone:** the top 35%, a blush wall out of focus.

## Picking the shot type

The awareness stage sets the default:

| Stage | Default shot |
|---|---|
| Unaware | A person in a moment. The product is there, but small. |
| Problem-aware | The problem moment, with the product as the answer. |
| Solution-aware | The product in use: worn, held, poured. |
| Product-aware | The product as hero, in its own world. |
| Ready to buy | A clean product hero with big room for the offer. |

Write the reason into `brief.shot_reason`, so a reviewer can disagree with the reasoning rather than the outcome.

## Product truth overrides

- **A tiny product:** frame waist-up or wider, avoid tight hand shots, and put a known object in the frame. Models size a product to the hand holding it. A 25 mm Omi pendant came out at 35–50 mm in close hand shots, whatever the words said.
- **The identity is on the label:** use a front-facing close shot, with the label readable.
- **Several variants:** use a lineup, or an edit of a real group photo. Generated lineups drift in shape.
- **The texture sells it (food, skincare):** use a macro, or a broken piece. On YES Cacao, say "piece", because the bar breaks into long pieces, not squares.
- **The box is part of the gift:** show the box, with the product beside it.

## Copy load sets the room

| Lead | What the copy carries | Calm room the plate leaves |
|---|---|---|
| Angle-led | Headline and subhead | About 30% of the frame |
| Offer-led | Plus cards, badge, price | About 40% |
| Review-led | Plus a review card | A pocket beside the product for the card, never over it |

## Evidence: what to pull and where it lands

Pull only the slice each stage needs ("which settings and props won for this persona?"), not everything.

| Kind | What it holds | Where it lands | Example |
|---|---|---|---|
| Ad performance | Winners and losers, tagged by shot type, setting, palette, props, layout | Defaults in stages 1, 3 and 4 | Omi's hand-on-warm-beige winner (T24) set BFCM wave one's direction |
| Plate verdicts | Picks and rejects with reasons | The truth card's `backfires` and the product markers | The Eve label miss became a label line and a marker |
| Layout misses | Text lost in shadows, crops that cut the product, copy that didn't fit | Layout map rules | YES text lost in hand shadows became "text sits on a solid or calm backing" |

**Sources:**
- Kommerce performance evidence, patterns and learnings (tool names vary by MCP version)
- `<brand>/learning.json`
- "not used" captions in the brand's Figma backplates file

For a new brand with no evidence, use the defaults in this file and start `learning.json` with the first pick.
