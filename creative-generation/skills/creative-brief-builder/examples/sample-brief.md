# Omi · Creative test plan · Developers new hooks

## TL;DR overview

One test for Omi this week: fresh hooks on the only angle selling under break-even. Build your own apps brings Software Developers in at $106 per order, but one static carries nearly all of it.

- **Test 1 · New hooks on Build your own apps:** 3 new statics against break-even · $106 per order, 30 orders (PAT-9); one static made 27 of them (META-2)

## Brand guidelines for creatives

Omi is a wearable AI pendant: plainspoken and confident in voice, Apple-like minimal in look.

- **Voice:** Short, punchy, human-first: "Wear it. Talk. Done." · "Stay in the conversation. Omi keeps the details."
- **Look:** White and #F7F7F7 surfaces, Inter 700 headlines, soft natural light, Omi Blue #0171E4 only on the CTA.
- **Product on screen:** A brushed-silver pebble with one small blue LED dot, worn openly at the neckline or shown clean on white.
- **Claims:** Safe proof only (open source, works offline, encrypted in transit and at rest, no subscription required, 30-day money-back guarantee); never "always listening", "never forget" or "every conversation".
- **Never:** Purple, dark sci-fi or brain imagery, a hidden device, people unaware they're recorded, competitor names or devices.

## Creative tests

### Test 1 · T-16 · Software Developers · Build your own apps · New hooks vs break-even

**1 ad set × 3 statics = 3 ads | Total budget $269 ($45/day)**

#### 1. Hypothesis

We believe 3 new hooks on Build your own apps will keep Software Developers under $107 per order compared with break-even, because the angle already sells there at $106 (PAT-9) and developers complete the order more often than other personas (L-139). Against it: the same static on LP-f-builders made 0 orders on $236 (PAT).

#### 2. Why

Build your own apps is the only angle under the bar: $106 per order over 30 orders (PAT-9). One static, build-own-omi, made 27 of those orders (META-2), and an angle resting on one creative tires.

#### 3. Evidence

| Tag | Fact | Strength |
| --- | --- | --- |
| PAT-9 | Build your own apps: $3,173, 30 orders, $106 per order | Strong |
| META-2 | build-own-omi: 19 orders at $94; its copy 8 orders at $27 | Strong |
| L-139 | Developers add to cart and complete the order more often | Leaning |
| PAT | The same static on LP-f-builders: 0 orders on $236 | Against |

#### 4. Plan

| Field | Value |
| --- | --- |
| Mode | Statics · `static_design` · 4:5 and 1:1 |
| Product | Omi (`f0408f1e4882`) |
| Persona | Software Developers (`1tVZrA5Um58rvAsUqaUi`) |
| Awareness | A: Solution Aware |
| Angle | A: Build your own apps |
| Variable | The hook · build-own-omi's look, page and audience held constant |
| Offer | None. |
| Landing page | The page build-own-omi V1 links to (not LP-f-builders) |
| Budget | $269 total · $269 per ad set · $45/day |
| Dates | Nov 25 – Nov 30 |
| Campaign | New: Omi · T-16 · Developers new hooks |
| Budget type | ABO · `lifetime_abo` |
| Ad names | KE_T16_DEV_AW3_C5_ST-CD_open-source-data_V1 (A1), _inspect_V1 (A2), _standup-tools_V1 (A3), following build-own-omi's pattern |
| Additional settings | US, CA, UK, AU · Advantage+ placements · exclude purchasers · engine shadow, balanced |
| Stop rule | Pause at $215 spent with no order under $107 |

#### 5. Success

| Field | Value |
| --- | --- |
| Primary | The engine's chance the ad set costs at or under $107 per order |
| Supporting | Click rate (1.6% today) · add-to-cart rate (8.5%) · cost per order vs build-own-omi |
| Bar (current best) | Break-even 1.57x · about $107 per order · current best: build-own-omi at $94 per order (META-2) |

#### 6. Creative briefs

**Shared direction:** Keep build-own-omi's system: white surfaces, Inter 700 headline top-left, the pendant as the one subject, Omi Blue only on the CTA. No price on the image.

| ID | Format | Ad headline · CTA | Image visual | Image copy | Lever · reference | Ad copy |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | Code card | Open source. Yours to build on. (31 chars) · Shop Now | A light editor card beside the pendant on a desk | **Open hardware. Open source. Your data.** / Run it locally or pick your transcription provider / — | Logic · build-own-omi · No link: Meta returned no preview · [Ad Library search: Omi AI](https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&q=Omi%20AI&search_type=keyword_unordered) | Open hardware, open source, runs locally. Omi turns standups into transcripts, summaries and to-dos you control. (112 chars) |
| A2 | Feature callouts | Run it locally. Own your data. (30 chars) · Shop Now | The pendant on white, 4 short callouts around it | **A wearable you can actually inspect.** / Open hardware · Open source · Runs locally · AES-256 / — | Novelty · [Ad Library search: Omi AI](https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&q=Omi%20AI&search_type=keyword_unordered) | Hardware and software you can inspect. Run Omi locally and choose your own transcription provider. (98 chars) |
| A3 | Workflow interface | Standups, straight to your tools. (33 chars) · Shop Now | A standup's to-dos landing in a task app, the pendant in a neckline crop | **Your standup, piped into your own tools.** / Summaries and to-dos, synced to your apps / — | Self-interest · [Ad Library search: Omi AI](https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&q=Omi%20AI&search_type=keyword_unordered) | Wear Omi to standup. Get the summary and to-dos, synced to the apps you already use. (84 chars) |

#### 7. QA checklists

##### Creative QA

- [x] Every creative follows the brand guidelines above (look, product on screen, never-list).
- [x] The product is shown accurately; no banned imagery.
- [x] Paired creatives differ only in the variable.
- [x] Every reference link is real and opens.

##### Copy QA

- [x] Openings match each creative's awareness label.
- [x] Every headline passes the gate: visualise, falsify, only us.
- [x] Every number is claimable (product facts or the brand's safe-proof list).
- [x] No banned words or claims.
- [x] Product names exactly as in the catalogue.
- [x] Character counts within limits (primary ≤400, aim ≤125; headline ≤40).

##### Test QA

- [x] One variable; everything else held constant.
- [x] Labels are exact Kommerce values (persona, awareness, angle).
- [ ] The offer and the landing page price are confirmed and match the copy.
- [ ] The budget fits the account's safe test spend, or the overage is noted.
- [x] No live test already answers this question.
- [ ] Ads go in **paused**.
- [ ] **Blocker:** confirm the page build-own-omi V1 links to.
