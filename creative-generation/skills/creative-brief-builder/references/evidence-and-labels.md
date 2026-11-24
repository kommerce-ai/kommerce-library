# Evidence & labels

## Evidence reads (run before any creative thinking)

| Read | Kommerce tool | What you get | Tag it as |
|---|---|---|---|
| Brand basics | `brand_get` | personas (ids), products (ids), voice, guardrails, unit economics | `BRAND` |
| Winning ads + competitor angles | `brand_get` evidence | top ads with ROAS/CTR/spend/copy, account insight, angles competitors re-run (already citation-tagged) | keep its tags |
| Learnings | `learning_list` | L-n sentences, how they're known, confidence | `L-n` |
| Patterns | `pattern_get` (all dimensions; also `traffic: cold` for cold-only) | persona / awareness / angle / page groups with Winning / Front-runner / Promising / Losing / Too early, chance_pays, funnel leak | `PAT` |
| Ads behind a pattern | `pattern_ad_list` | the actual ads in a cell, with tag sources and confidence | `PAT` |
| Past & live tests | `test_list` → `test_get` | T-n results; avoid repeating an answered question | `T-n` |
| Account numbers | `get_meta_performance` (window 7d/14d/30d) | spend, ROAS, AOV, CTR, orders | `META-7`, `META-14`, `META-30` |
| Funnel | `test_get` / patterns funnel fields | clicks → ATC → checkout → orders | `META-FUNNEL` |
| Bar & budget | `test_idea_list` | break-even ROAS/CPA, engine budget, stop rule | `COGS` / `BAR` |
| Account audit | `get_meta_audit` (if one exists) | structural or tracking findings | `AUDIT` |
| Competitors | `get_competitor_ads`, `search_foreplay_ads`, `find_foreplay_brand`, `get_swipefile_ads`, `get_foreplay_board_ads` | live/archived ads, what they repeat, how long they run | `COMP` |

When competitor research is thin in Kommerce, web search of the Meta Ad Library or other public
sources is allowed. Tag it `COMP` and name the source.

### Evidence rules
- **Every claim carries a tag.** A line with no tag doesn't go into Why, Hypothesis or Evidence.
- **Quote real numbers, with spend or sample size.** "4 purchases at $32.08" is fine; "converts
  well" isn't.
- **Say how strong it is.** Under ~10 orders or under Kommerce's 30% own-data threshold counts
  as *directional*. Patterns marked "Too early" are directional too. A competitor pattern counts
  only if several brands repeat it or one brand keeps an ad running a long time.
- **Instinct isn't evidence.** If an idea has no supporting tag, it may still be worth testing,
  but label it **"Exploratory: no account or competitor evidence yet"** and keep its budget to
  the engine's minimum.
- **Never contradict a learning silently.** If a test goes against an L-n, cite it and say why
  re-testing is worth the money.
- Mapping to Kommerce `evidence.kind`: L-n → `learning`, T-n → `test`, META-* / PAT /
  META-FUNNEL → `meta`, COMP → `competitor`, AUDIT → `audit`, BRAND / COGS → `brand`.

---

## Labels: build the label sheet first

Before writing any test, write down (for yourself) the brand's real options:

```
PERSONAS   value (from pattern_get)  ·  persona_id (from brand_get)  ·  label/state
AWARENESS  Unaware · Problem Aware · Solution Aware · Product Aware · Most Aware
ANGLES     value (from pattern_get, angle dimension)  ·  label/state
GOALS      angle · audience · leak
```

### Labelling rules
1. **Awareness uses only these 5 strings**, with this exact capitalisation: `Unaware`,
   `Problem Aware`, `Solution Aware`, `Product Aware`, `Most Aware`. Not "cold", "warm",
   "TOF", "product aware at best", or "L3". Traffic temperature (cold/warm) is an audience
   setting, and it goes in Money & engine, never in awareness.
2. **Personas and angles are copied exactly** from `pattern_get` `value`s and the
   `brand_get` persona names and ids. Don't paraphrase ("The Event Enthusiast" is
   not "event women").
3. **Pick awareness from what the ad opens with**, not from who sees it:
   - Opens on a situation or story with no problem named → Unaware
   - Opens on the pain or problem → Problem Aware
   - Opens on the solution type or the mechanism → Solution Aware
   - Opens on the brand or product and why it's different → Product Aware
   - Opens on the offer, price or deal → Most Aware
   An offer-led static (like "3 free gifts") is **Most Aware**, even when it runs to cold
   traffic. Say that tension out loud in the plan; it's often the point of the test.
4. **Angle is the belief or message the ad argues**, matched to one existing Kommerce angle
   value. OLSEN levers describe *how* it's argued, and they live in the creative block, not in
   the angle label.
5. **Missing label → flag it; don't invent it.** If no existing persona or angle fits, write the
   nearest existing value as the label, and add a "**Blocker:**" line to Test QA proposing the new
   one (`persona_save` for personas; angles become real once ads are tagged with
   `ad_tag_update`). Never put a new label into `test_create`.
6. **Check existing tags when you cite them.** If an ad used as evidence looks mislabelled in
   `pattern_ad_list` (for example an offer ad tagged Problem Aware), note it and offer
   `ad_tag_update` to fix it. Don't change it without Kendall's OK.
7. One test, one primary persona, one awareness level, one angle in Kommerce. A test that
   deliberately contrasts two (angle-led vs offer-led) is still saved with the control's labels,
   and the contrast is stated in the hypothesis and the version labels.
