# Creative modes

Every test runs in exactly one mode. Format is held constant inside a test; if Kendall picks two
modes, make two tests with the same question.

| Mode | Kommerce `format` | `brief_kind` | Who makes it | Lead time |
|---|---|---|---|---|
| Statics | `image` | `static_design` (designer) or `ai_image` (only product-only scenes the brand allows) | Designer / Kommerce generator | Fastest |
| Video | `video` | `video_edit` (re-cut or edit existing footage) or `ai_video` (only if the brand allows it) | Editor | Medium |
| Trybe creators | `video` | `creator_script` | Creators sourced through Trybe | Slowest: casting, shipping, filming |
| Motion | `video` | `video_edit` (animated by a designer or editor from stills and product cutouts) | Motion designer | Medium |

## Choosing a mode (for the strategy check)

Recommend from evidence, in this order:
1. **The format the evidence ran in.** If the winning ad was a static, test the angle as statics
   first. Check the `format` on `pattern_ad_list`, and flag it when an ad's name and its logged
   format disagree.
2. **Brand rules.** If the brand bans AI people (check `rules.imageAvoid` / `videoAvoid`),
   rule out `ai_image` / `ai_video` with people, and favour real photos, real footage or creators.
3. **Timeline.** Count days to launch. Under about 5 days → Statics, or Motion/Video from
   existing assets. Trybe creators need casting, product shipping and filming: recommend them only
   when there's time, and say how much time they need.
4. **Budget.** Video and creators cost more to make, so they're worth it when the test can fund
   a real read (`test_idea_list`), or when the creative will be reused after the test.

Round 1 always lists all four modes; the person picks. These rules decide which one is
recommended and what each option's reason says, never which modes appear: a poor fit stays on
the card with its reason ("Trybe needs about 3 weeks; launch is in 5 days").

State the reason in the recommendation line, for example: "Statics (recommended): the winner,
New UGC Reset V.1, is logged as an image (PAT); 2 days to launch."

## Layout
The creative briefs table and the detail blocks for Video, Trybe creators and Motion are fixed in
`brief-template.md` §6. Statics use Image visual and Image copy; Video, Trybe creators and Motion
use Hook frame and On-screen hook, because there is no image to describe, only a first second
and the words on it. This file only says what goes in them.

## Content rules per mode

**Statics.** "Format" names the static format (see `copywriting.md` §4). "Headline" is the pick
from the copy brief. "Shows" is the composition: the photo, the product's role, where the offer
sits. Matched pairs (A1/B1) share one image and differ only in the variable's words. Sizes: 4:5
and 1:1, plus 9:16 if Stories or Reels placements are on.

**Video, Trybe creators and Motion: the main table.** "Format" names the video format (9:16
creator to camera, product demo, founder story…), never a static format. "Hook frame" is the
first second: who or what is on screen, where, what they hold or do. "On-screen hook" is the one
line that reads over it: 8 words or fewer (Motion: 5), no headline / subline / offer stack.
One row is one finished ad, and its detail block is written for that row: the row's On-screen
hook opens it, and its hooks and talking points carry that row's lever and angle.

**Video.** When re-cutting a proven ad, keep its body untouched and change only the variable
(usually the hook or the end card). Never write VO for footage you haven't seen; write
"[original VO]". The three hooks each pull a different lever, unless the lever is the variable.

**Trybe creators.** A direction brief, not a word-for-word script. The profile matches the
Kommerce persona. Talking points are customer phrases she says her own way, written for that
ad's angle, so A1 and A2 don't get the same three points. "Must say" holds the approved claims
verbatim; "Never say" holds the brand's banned words; both go once, in the shared creator brief,
with the deliverables (one video per ad; the 3 hook takes are spares, not extra ads). A talking
point never breaks Never say: no coupon or price in a point when Never say bans prices. For matched pairs, each
creator films both leads in one session, so the creator is held constant. If a Trybe connector
is connected, load its tools with the tool search, show Kendall the brief, and post it only on
his OK.

**Motion.** Built from real stills, product cutouts and type. The hook frame reads with sound
off within 1 second, with 5 words or fewer per frame and one movement idea per frame. Describe the
motion an editor would build, never model-prompt language.
