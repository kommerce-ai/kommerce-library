# The prompt, and the lint

`compile_prompt.py` builds the prompt from the cards. This file explains what each line is for, so you can write good card values, and what the lint looks for.

## Contents
- The nine lines
- A full example
- The negatives rule
- Backfire words
- Word budget

---

## The nine lines

Each line has one job. Keep each short. Every extra adjective is something the model tries to draw.

| # | Line | Comes from | Its job |
|---|---|---|---|
| 1 | Opener: "For cinematic high-quality product photo shoot." | `direction.opener` or the default | Sets the quality bar. |
| 2 | `Image N: …` | `product_lock.references[].label`, then `direction.style_reference` | One line per image sent, saying what to take from it. Unlabelled images leak into the scene. |
| 3 | `The product: …` | `product_lock.truth` and `label_lines` | The real product in plain physical words. |
| 4 | `Scene: …` | `scene.subject`, `setting`, `props`, `light` | One idea: a setting, two or three props, a light direction. |
| 5 | `Above the <noun>: …` | `scene.copy_zone_content`, `layout.copy_zone_side` | Names real, quiet content where the copy will sit. |
| 6 | `Match: …` | `product_lock.keep`, `brief.count` | Says the reference wins over the scene. |
| 7 | `Colour: …` | `direction.colour_line` or the default | Neutral, true-to-life colour. Mood comes from the scene. |
| 8 | `Lettering: …` | `product_lock.noun`, `scene.lettering_extra` | The one line allowed to say "no". |
| 9 | `Frame: …` | `layout`, `scene.surface_below`, `scene.scale_phrase` | The layout map in words: aspect, product band and width, calm top, soft bottom. |

**Default colour line:** "Colour: daylight-balanced, neutral true-to-life white balance, natural saturation, clean editorial colour."

This line stopped the yellow casts that came from stacking a warm grade on warm light sources. Describe lamps and hallways as "neutral white" too.

**Style reference label:** "Image N: style reference only: take its light, colour and texture. Use none of its objects, people or layout."

## A full example

Ruth+Bo Eve, S4b, the plate that fixed the label:

```
For cinematic high-quality product photo shoot.
Image 1: the Ruth+Bo Eve bottle, the product reference, with a dusty rose label.
The product: A short, squat round bottle of thick clear glass, slightly taller than it is wide, with a heavy clear glass base and a short walnut wood cap about half the bottle’s width. The label band wraps the middle. Its upper half is a full paragraph of small, subtle, tone-on-tone printed text, with only the scent name printed in gold inside that paragraph. Below the paragraph, RUTH + BO in large dark letters. The scent name is one gold word set inside the paragraph text.
Scene: exactly one bottle, the Eve bottle, sharp, on a white linen-covered bedside table beside a small clear glass vase of pale pink garden roses and an open book. Soft bright daylight from the left.
Above the bottle: a pale blush wall in soft daylight, out of focus.
Match: copy the bottle exactly from Image 1: same shape, walnut cap, dusty rose label, liquid colour. Only this one bottle.
Colour: daylight-balanced, neutral true-to-life white balance, natural saturation, clean editorial colour.
Lettering: only the printing already on the bottle. The rest of the photo carries no words, labels or logos. No boxes, no gift wrap, no ribbons.
Frame: vertical 9:16 photograph. The bottle sits between 42% and 64% of the frame height, about 40% of the frame width. The top 35% is calm, softly lit background. The bottom 35% is the same linen, softly lit and out of focus.
```

## The negatives rule

Image models pay attention to every noun they read. "No laptop" still says laptop, so a laptop appears, often with an Apple logo.

Seen in our runs:
- "No laptop" gave an Apple logo on the lid.
- "No labels or patches" on a work jacket gave a Carhartt patch.
- "Plain, empty space" gave a flat grey panel.

The rule, in order:
1. **Omit.** If you don't name it, it usually doesn't appear.
2. **Replace.** When the scene invites the thing (a desk invites a laptop), name what is there instead, small and soft: "a closed paper notebook".
3. **Exclude in one place.** Text, logos and extra products go in the Lettering line, or in the model's negative-prompt field if it has one.

**What going positive-only costs:**
- A replacement is a new prop that competes. Use one only when the scene needs it.
- Some exclusions have no positive form, such as "no text" or "no extra bottles". They stay in the Lettering line.
- Prompts grow longer, and every extra word is something to draw.
- A very precise replacement gets copied too literally. Describe its role, not every detail.

The lint allows negatives in the Lettering line and in style-reference labels ("Use none of its objects"). Anywhere else, a negative is an error.

## Backfire words

| Wrote | The model did | Write instead |
|---|---|---|
| "no laptop" | An Apple logo on every laptop | "a closed paper notebook", or leave the desk bare |
| "plain / empty / blank space" for the copy | A flat grey panel | A real, quiet surface: "a pale blush wall in soft daylight" |
| "copy space", "text area", "headline" | Sometimes draws text or panels | Describe the content of the zone, never its purpose |
| "halo" on a light | A glow blooming across the product | "a glow that stays within a few millimetres of the dot" |
| "tabs", "grip", "notch" (part names) | Cut slots and dents | Describe the shape: "a touch flatter over a short arc" |
| "translucent" | Glassy, with the insides showing | "a solid, milky frosted body" |
| "warm grade", "orange highlights" with warm lamps | A yellow cast | The default colour line; let the light source carry warmth |
| "tan canvas work jacket" | A Carhartt patch | "a navy quilted vest" |
| Steering wheels, laptops, phones close up | Brand badges | Keep them out of frame or unbranded ("plain unbranded lid") |
| "a small healed nick on one knuckle" | Fresh red cuts | Never describe skin damage |
| "25 mm", "two inches", "half its size" | Ignored; sized to the hand | Wider framing plus a known object in frame |
| An earlier plate as a layout guide | Copied pixel for pixel, mistakes included | Send product references only |
| "a clear patch" for a box | A carton dropped from the grid | Give counts per row; add the box later in Figma |
| "square" for YES Cacao | Wrong product language | "piece" |
| "a dusty rose label" | The label read just "Eve" | The label, line by line |

The script carries the general entries. Pass brand-specific bans with `--ban` (repeatable) or `--ban-file` (one word or phrase per line).

## Word budget

Most good prompts land at 150–260 words; the Eve prompt above is 255, most of it the label description. The lint warns above 280. Spend words on the product truth, and keep the scene short; long scene lines gave the model more things to draw.
