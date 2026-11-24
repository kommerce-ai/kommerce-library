# Self-review

Before a person sees a plate, score it on every marker in `plate.json → markers`. Each marker traces back to the stage that set it, and each failure maps to a fix made at a card.

## Contents
- How to look
- The markers
- Measuring size
- The measure script's numbers
- Writing the verdict

---

## How to look

- **Open the plate at full size.** Use the Read tool on the image. For small details (a label, an LED, fingers), crop the area first with `sips -c <h> <w> --cropOffset <y> <x> in.jpg --out crop.jpg`, then look at the crop.
- **Look at the 4:5 crop too:** `measure_plate.py` writes it.
- **Compare against the hero reference side by side,** not from memory.
- **Report what you see.** If you're unsure, the result is `flag` with your uncertainty in the evidence, not `pass`.

## The markers

| Group | Marker | Set by | How to check | If it fails, change |
|---|---|---|---|---|
| Product | Shape and proportions | product_lock | Side by side with the reference | `truth`: plainer physical words; send fewer references |
| Product | Colour | product_lock | Compare the product's colour with the sampled true colour | Add the neutral colour line; drop warm light words |
| Product | Label and printing | product_lock | Read the label; compare its layout with the reference | `label_lines`: write the label out line by line |
| Product | Size | product_lock | Measure against the anchor (below) | `layout`/`scene`: frame wider, add a known object; never numbers |
| Product | Count | plate_brief | Count the products | `brief.count`; per row if there's a grid |
| Brand | No banned colours or objects | brand_rules | Scan against the never-show list | `scene.props`: swap for an allowed object |
| Brand | No stray text, logos or brand marks | brand_rules | Read all text; look at clothes, devices, cars | Name an unbranded alternative, or move the item out of frame |
| Brief | One idea, at a glance | plate_brief | Describe the plate in one sentence; does it match `brief.idea`? | Cut props; simplify `scene` |
| Brief | Shot type, persona, setting | plate_brief | Compare with the plate brief | Rewrite `scene.setting` / `subject` |
| Layout | The copy zone is calm | layout | `measure`: zone tone and edge numbers, and the text-colour test | `scene.copy_zone_content`: describe real, quiet content |
| Layout | Product in its band, in both crops | layout | Product's top and bottom against the band, in 9:16 and 4:5 | Tighten `layout.product_band` and `product_width` |
| Layout | Meta's strips are clear | layout | Nothing important below `clear_below` or in the right rail | Move the product up, or frame wider |
| Layout | The read is 1-2-3 | layout | Blur test: the top salient areas match the beats; no fourth stop | One key light on the product; quieten props; keep copy in its zone |
| Craft | No AI tells | always | Hands, warped geometry, melted text, extra items, doubled parts | Simplify the scene and generate fresh |
| Craft | No colour cast | brand_rules | `measure`: the colour cast reading on neutrals | Use the default colour line |
| Note | Each note's request | note | Whatever the note asked for | The card the note edited |

## Measuring size

The truth card stores the real size and an anchor: a common object of similar shape whose size everyone knows.

| Product shape | Anchor | Size |
|---|---|---|
| Round, coin-like | US quarter | 24 mm |
| Flat card or rectangle | Bank card | 86 × 54 mm |
| Bottle, jar, tin | Adult palm width | about 85 mm |
| Worn on the body | Thumb width / brow to chin | about 20 mm / about 125 mm |
| Small handheld | Phone width | about 72 mm |

**In the prompt:** never the number. Put the anchor in frame, or frame wide enough to show the body part, and use a words-only scale phrase ("about the size of a US quarter, small and discreet on his chest").

**In the review:**
1. Estimate pixel boxes for the product and the anchor by looking at the plate. Use widths in the same axis.
2. Run:
   ```bash
   python3 scripts/measure_plate.py r1.jpg --layout plate.json --product-box x,y,w,h --anchor-box x,y,w,h --anchor-mm 125 --target-mm 25
   ```
   It converts the ratio to millimetres. Within ±20% of the target passes; outside it is a size flag.
3. Say how you measured it in the evidence: "pendant 31 px vs face 140 px brow to chin → about 28 mm".

**Why ±20%:** eyeballed boxes carry about 10% error. A tighter band would flag plates that are fine.

**Learned on Omi:** in close hand or glove shots, models sized the pendant to the hand (35–50 mm for a 25 mm product), whatever the words said. Wider framing with the anchor phrase held 25–35 mm. A round-three note said 30 mm when the pendant was really 45–50 mm, so measure every plate before calling its size.

## The measure script's numbers

`measure_plate.py` gives indicative numbers. Use them as evidence, not as verdicts on their own. The thresholds are first guesses to be tuned as plates are reviewed.

- **`copy_zone.edge_mean`:** fine detail in the zone. Under about 6 is calm; over 10 is detailed.
- **`copy_zone.text`:** for dark (#1E1E1E) and light (#FFFFFF) text, the share of zone cells where contrast reaches 4.5:1. A colour that works on 95% or more passes.
- **`copy_zone.reading`:**
  - **calm:** low detail, and one text colour passes.
  - **busy:** high detail, or neither colour works on 80%.
  - **borderline:** anything in between. Look at the zone yourself.
- **`copy_zone.luma_stdev`:** for information only. A smooth light falloff (the Eve wall measures 25) raises it without hurting the copy.
- **`colour_cast.r_minus_b`:** the mean of red minus blue on near-neutral pixels. Above about +12 reads warm or yellow; below about −12 reads cool.
- **`salience.top_cells`:** the three strongest cells (brightness × local contrast) on a coarse grid, as frame fractions. The first should fall in the product band, and none should sit in the clear strip.
- **`crop_4x5`:** the path to the centre crop, for looking at, not for scoring.

## Writing the verdict

1. Fill in `rN.review.json` (shape in `cards.md`).
2. If any product marker fails, add the `"product mismatch"` badge. That plate sorts last when you present results.
3. Set the verdict:
   - `usable`: everything passes
   - `usable with flags`: flags only
   - `not usable`: a fail
4. Suggest one fix per failure, as a card change, and stop. Don't regenerate: present the plates and ask.
