# Copywriting sub-skill: copy briefs for every creative

Every creative in a test gets a **copy brief**: the words on the image or in the script, plus
the Meta ad text that runs beside it. The test decides *what* to learn, the mode decides the
format, and this file decides the words. The rule from the main skill holds here too: copy
comes from evidence and customers' own language, not from instinct.

## Contents
1. Copy research pack (read before writing a word)
2. What to say: the headline's job by awareness level
3. How to say it: appeals and the three-question gate
4. Copy skeletons by static format
5. Copy rules by mode (Statics, Video, Trybe creators, Motion)
6. Meta ad text fields and limits
7. Where the copy goes
8. Copy QA checklist
9. Sources

---

## 1. Copy research pack

Copy is written from customers' words, not invented. Before drafting, pull these and tag each
line you might use:

| Source | Where | Tag |
|---|---|---|
| Review themes per product | `brand_get` → `products[].facts.reviewThemes` | `VOC-REV` |
| Persona pain, objections, motivations | `brand_get` → `personas[]` | `VOC-PER` (still a hypothesis unless the persona is validated; say so) |
| Copy of the winning ads | `pattern_ad_list` / `brand_get` evidence (copy fields) | `PAT` / `L-n` |
| Claimable numbers | `brand_get` (view copy) → `claimable_numbers` | `BRAND` |
| Approved and banned claims, voice | `brand_get` → `rules`, `voice`, `direction.notes` | `BRAND` |
| Competitor wording | competitor ads (Foreplay / ad library) | `COMP`: wording to *avoid* repeating, and patterns to borrow |
| Category reviews | web: competitors' product reviews | `VOC-WEB` (name the source) |

Method (Copyhackers' review/message mining): copy-paste the exact phrases, sort them into
pain, desired outcome, objection and "rave", and star the most vivid ones. Starred phrases
become headline candidates almost verbatim. Never quote a review as a testimonial on an ad
unless it's a real, attributable review the brand can show.

## 2. What to say: the headline's job by awareness level

Eugene Schwartz (Breakthrough Advertising): the reader's awareness decides what the headline is
allowed to say. Use the creative's Kommerce awareness label, and match the *opening words* to it.

| Awareness | The headline's job | Opens on | Example skeleton |
|---|---|---|---|
| Unaware | Make her recognise herself or a moment; no product, no problem name yet | A scene, identity or story | "[Moment she knows]. [Twist]." |
| Problem Aware | Name the pain in her words, then hint there's a way out | The problem | "[Pain in VOC words]? [Promise of relief]." |
| Solution Aware | Say why this *kind* of fix beats the others she knows | The mechanism or the category | "Not a [old fix]. A [new fix] that [specific outcome]." |
| Product Aware | Prove this product: specifics, proof, differentiation | The product + proof | "[Number] [proof unit] say [specific result]." |
| Most Aware | Give the deal and the reason to act now | The offer | "[Offer]. [Deadline or condition]." |

If the headline's opening doesn't match the creative's awareness label, either the copy or the
label is wrong. Fix it before saving.

## 3. How to say it

**Appeals (John Caples, Tested Advertising Methods).** In order of pull: self-interest, news,
curiosity, plus "quick and easy". Curiosity alone is weak: always pair it with a benefit that's
visible in the headline or the image. A good headline usually stacks two of them.

**The headline carries the ad (Ogilvy).** Far more people read the headline than anything else,
so on a static the on-image headline must sell the idea alone. The rest is support.

**The three-question gate (Harry Dry, Marketing Examples).** Every headline and hook must pass:
1. **Can I visualise it?** Concrete nouns, a picture in the reader's head.
2. **Can I falsify it?** A specific claim that could be checked, not fluff.
3. **Can nobody else say it?** Only this brand could run this line.

Three "no"s means rewrite. Then cut: a great sentence is a good sentence made shorter.

**Copy library (look it up, don't read the PDFs).** `references/copy-library/` holds what the
legendary copywriters' collections teach, extracted once into small JSONL files: principles
(`CL-…`), proven headlines with why they worked (`CL-H-…`), whole-ad records (`CL-A-…`) and the
copywriters' own rules (`CL-T-…`). For each creative, after the awareness level and the
headline's job are fixed, pull 2–3 principles and a few model headlines:

```bash
python3 <skill folder>/scripts/find_copy_refs.py principles --slot headline --awareness problem-aware --limit 3
python3 <skill folder>/scripts/find_copy_refs.py headlines --device negative-warning --limit 5
python3 <skill folder>/scripts/find_copy_refs.py ads --q "free trial coupon" --limit 2
```

Never open the `.jsonl` files or the source PDFs; the script is the only way in. Results are
ranked (tag fit, then BM25 on `--q` with copy synonyms) and spread across copywriters; each
carries a `_why` line.

**One copy legend per creative, chosen before the line is written.** For each creative:
1. Pick **one** copywriter (the "legend") and **one** of their principles that fits the
   creative's job, then **one** of that same copywriter's real headlines as the model
   (`find_copy_refs.py headlines --copywriter "<name>"`). Prefer a headline in the principle's
   `evidence`.
2. Write the line *from* the model's structure: borrow its build (e.g. number + noun, then a
   "which" question; a caption naming a moment; "before you buy it"), never its words.
3. In "Lever · reference", write exactly:
   `[OLSEN lever] · Legend: [Copywriter] · [CL-id] [principle name] · Model: “[exact model
   headline]” ([CL-H-id]) · Applied as: [how this line uses the model] · [own-ad link]`.
   `check_brief.py` fails the brief if the headline isn't quoted exactly as in the library, if
   the principle or headline belongs to a different copywriter, or if more than one legend is
   cited.
4. **Matched pairs share one legend** (A1 and B1 use the same copywriter, principle and model)
   so that only the test's variable differs inside the pair. Vary legends across pairs.

Principles are craft, not evidence: they shape *how* a line is written, while *what* it says
still comes from VOC, L-n and PAT. In Copy QA, score each headline against its principle's
rubric (`--rubric`). See `references/copy-library/README.md` for the schema.

**Specifics over adjectives.** Numbers only from `claimable_numbers` or the brand's approved
claims. "$30 of gifts" beats "amazing gifts"; "3–5 hours" beats "long-lasting", but only if
it's on file.

## 4. Copy skeletons by static format

Motion's 2026 Creative Benchmarks (578K creatives, $1.29B Meta spend) rank Offer-First Banner,
Demo, Testimonial, Unboxing and Before & After highest by hit rate. Obvi's eight static types
(Lifestyle, UGC, Render, Review, Community, Us vs Them, Problem vs Solution, News/Media) are a
practical house set. Pick the format from evidence, then use its skeleton:

| Format | Best for awareness | Copy skeleton |
|---|---|---|
| Offer-First Banner | Most Aware | Offer as headline · one line of why · CTA |
| Headline (big type) | Unaware → Problem Aware | One 3–7 word line that passes the gate · product name / subline |
| Problem vs Solution | Problem Aware | Left/top: the pain in VOC words · right/bottom: the fix + one proof |
| Us vs Them | Solution Aware | 3–4 matched rows, each falsifiable; never name a competitor without a claim you can prove |
| Review / Testimonial | Product Aware | A real review quote (≤20 words) · stars and count from the store only · product |
| Statistic | Product Aware | One claimable number, huge · what it means in 5 words |
| Listicle | Solution → Product Aware | "[N] reasons [persona] [outcome]" · 3–5 short benefit lines |
| Feature/benefit callouts | Product Aware | Product centre · 3–4 callouts of ≤4 words, each a benefit |
| Post-it / Notes app / Letter | Unaware → Problem Aware | Personal, handwritten-feeling note in her voice; 1–3 lines |
| News / Press | Solution → Product Aware | Real press only: quote + outlet name |

Layout copy rules: one message per image. The headline is the biggest element. Keep on-image
text to about 5–7 words where you can (less text tends to perform better on Meta). Make
benefit callouts big enough to read on a phone; don't shrink text to win whitespace.

## 5. Copy rules by mode

**Statics.** Headline (≤7 words target, hard stop ~10) · subline (≤8 words) · offer line, if
the test needs one · CTA (2–3 words, brand's CTA text if set). Give 3 headline options per
creative, ranked, the first one being the pick.

**Video scripts.** The first 3 seconds decide the view. The hook is a line *and* a visual, and
both have to work on mute. Design for sound off: on-screen text carries the message; the VO
adds to it. Write 3 modular hooks per script that swap onto one body (each a different
appeal or lever). Body order (kept from the house format): false belief → mechanism → proof →
product as the easy fix → soft close. Short sentences, one idea per line, read-aloud test.

**Trybe creators.** Don't hand creators a script to read. Give talking points as VOC phrases
she can say her own way, 3 hook lines to try (the first is the row's On-screen hook), and the
**must-say claims verbatim**. Each ad gets its own hooks and points, from its own angle. The words
she improvises still have to stay inside the approved claims, so list the banned words too.

**Motion.** ≤5 words per frame, one idea per frame, readable in 1 second. The hook frame is a
headline that passes the gate; the last frame is offer + CTA.

## 6. Meta ad text fields and limits

Write these for every ad, because they publish with it (Kommerce's ad-copy tool saves them on
the creative):

| Field | Recommended | Notes |
|---|---|---|
| Primary text | ~125 characters visible (front-load the hook) | Longer is allowed but truncates behind "more". Reels: keep to ~40–72 |
| Headline | 40 (FB Feed shows ~27) | Below the image; restate the offer or the benefit, don't repeat the on-image line word for word |
| Description | ~30 | Often hidden; optional |
| CTA button | Shop Now / Learn More / Get Offer | Match the awareness: Most Aware → Shop Now / Get Offer |

Give 2 primary-text options per ad: one short (≤125) and one longer story version (≤400) when
the evidence says longer copy has worked for the brand.

## 7. Where the copy goes

The layout is fixed in `brief-template.md` §6 Creative briefs. Each row carries the Meta
headline with its character count and the CTA, the on-image copy (bold headline / subline /
offer line) and the primary text with its character count. Video, creator and motion detail
blocks carry scripts, talking points and frame text. Copy QA is a fixed checklist in §7.

## 8. Copy QA checklist (before the doc is written)

- [ ] Opening words match the creative's awareness label (§2).
- [ ] Every headline passes the three-question gate, or the failure is named.
- [ ] Every number is in `claimable_numbers` or the approved claims; no invented stats.
- [ ] No word from the brand's `neverSay` / `copyAvoid` list; approved claim wording used
      exactly; OTC and regulated categories checked against `rules.compliance`.
- [ ] Product names exactly as in the store / Kommerce catalogue.
- [ ] Character counts within §6 for every field.
- [ ] A/B pairs differ only in the variable's words; everything else is identical.
- [ ] No price, discount or offer copy on-image unless the brief calls for it (check brand rules).
- [ ] Read aloud: video lines sound like a person; static lines read in one glance.

## 9. Sources

- Eugene Schwartz, *Breakthrough Advertising* (1966): the five awareness levels and what the
  headline may say at each. Summary: https://www.shortform.com/blog/customer-awareness/
- John Caples, *Tested Advertising Methods*: self-interest, news, curiosity, and quick and easy;
  curiosity alone is weak. https://medium.com/@jsmathison/the-3-classes-of-successful-headlines-20c9a0015109
- David Ogilvy, *Confessions of an Advertising Man* / *Ogilvy on Advertising*: the headline
  carries most of the reading. https://referralcandy.com/blog/david-ogilvy-ads
- Harry Dry, Marketing Examples: visualise, falsify, nobody else can say it.
  https://www.demandcurve.com/newsletters/growth-newsletter-202
- Joanna Wiebe, Copyhackers: review and message mining, voice of customer.
  https://copyhackers.com/write-copy-amazon-review-mining/ · CXL template: https://cxl.com/blog/voice-of-customer/
- Motion, 2026 Creative Benchmarks and format library (578K creatives, $1.29B spend):
  https://motionapp.com/library/formats/
- Motion × Obvi, the 8 static ad types and visual hierarchy: https://motionapp.com/blog/static-ads-creative-strategy
- Meta ad text limits by placement (compiled): https://adsuploader.com/blog/meta-ad-copy-specs ·
  https://sproutsocial.com/insights/facebook-ad-sizes/
- Video: hook in the first 3 seconds, design for sound off:
  https://www.searchenginejournal.com/facebooks-11-tips-for-better-video-ads/416559/
