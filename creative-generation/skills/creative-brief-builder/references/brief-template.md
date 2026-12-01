# Brief template (canonical: the only layout definition)

Every test plan this skill produces uses this template **exactly**. Other reference files explain
what goes *inside* each section; none of them define layout. If anything elsewhere disagrees with
this file, this file wins.

## Locking rules

1. **Headings are fixed text.** Copy every heading character for character, including numbers.
   Never rename, reorder, merge, split or skip one.
2. **Tables are fixed.** Same columns, same names, same order. `| Field | Value |` tables have
   fixed row labels in fixed order.
3. **Nothing is left out.** If something has no answer, write `None.` or
   `Not available: [reason]`. Never delete it.
4. **Every `[placeholder]` is replaced.** The only bracket allowed to stay is
   `[Exact line from video: to transcribe]`.
5. **Order of the plan:** TL;DR overview → Brand guidelines for creatives → Creative tests, with
   one `### Test N` block per test. Nothing else at `##` level.
6. **Test title = Kommerce nomenclature:**
   `### Test [N] · T-[next Kommerce label] · [Exact Kommerce persona] · [Exact Kommerce angle] · [What is tested]`.
   The next label is the highest `T-n` in `test_list` + 1, plus 1 more for each earlier test in
   this plan.
7. **The volume line sits directly under the title**, in exactly this form:
   `**[N] ad set(s) × [N] [statics|videos|creator videos|motion pieces] = [N] ads | Total budget $[N] ($[N]/day)**`
8. **Creative IDs:** `A1`, `A2`… for version A, `B1`… for version B. A single version tested
   against break-even uses `A` IDs only. Matched pairs sit on adjacent rows (A1, B1, A2, B2…).
9. **References are real links**, one or more per creative: an own-ad reference (the Kommerce ad
   name, plus a Meta Ad Library link for the brand's page) and/or a competitor reference (a
   Foreplay or Ad Library URL from Kommerce competitor research, or an Ad Library search URL for
   the competitor's name). Never invent an ad-specific archive ID.
9b. **One copy legend per creative.** "Lever · reference" names one copywriter, one of their
    principles and one of their real headlines quoted exactly, then how the line applies it
    (format in `copywriting.md` §3). Matched pairs share the legend. The checker verifies it
    against `references/copy-library/`.
10. **Before writing the doc:** fill the template in `/home/claude/brief.md`, run
    `python3 <skill folder>/scripts/check_brief.py /home/claude/brief.md`, fix everything it
    reports until it prints `OK`, then write the doc with each block copied unchanged.

---

## The template

````markdown
# [Brand] · Creative test plan · [Short plan name]

## TL;DR overview

[2–3 sentences: what we're testing across this plan, and the single most important evidence behind it.]

- **Test 1 · [Short title]:** [What it tests] · [Key evidence with tag, e.g. "$106 per order, 30 orders (PAT-9)"]

## Brand guidelines for creatives

[One sentence: the brand in a line, its voice and its look.]

- **Voice:** [Tone, with 1–2 example lines from the brand]
- **Look:** [Palette, type, surfaces, light]
- **Product on screen:** [How the product must appear, and what to avoid]
- **Claims:** [Safe proof to use · banned words and claims]
- **Never:** [The hard rules from the brand's image and copy avoid-lists]

## Creative tests

### Test 1 · T-[N] · [Persona] · [Angle] · [What is tested]

**[N] ad set × [N] statics = [N] ads | Total budget $[N] ($[N]/day)**

#### 1. Hypothesis

We believe [change] will [result] compared with [control or break-even], because [reason] ([tags]). Against it: [strongest counter-evidence, or "None found."]

#### 2. Why

[2–3 sentences: the business problem in numbers, and why current ads don't solve it. Every number carries a tag.]

#### 3. Evidence

| Tag | Fact | Strength |
| --- | --- | --- |
| [TAG] | [Fact with real numbers and spend] | [Strong / Likely / Leaning / Directional / Thin / Against] |

#### 4. Plan

| Field | Value |
| --- | --- |
| Mode | [Statics / Video / Trybe creators / Motion] · `[brief_kind]` · [sizes] |
| Product | [Exact product name] (`[product_id]`) |
| Persona | [Exact Kommerce persona] (`[persona_id]`) |
| Awareness | [A: level · B: level, from the fixed five] |
| Angle | [A: exact Kommerce angle · B: exact Kommerce angle] |
| Variable | [The one thing that differs · what's held constant] |
| Offer | [Offer mechanics, or "None."] |
| Landing page | [URL] |
| Budget | $[total] total · $[per ad set] per ad set · $[N]/day |
| Dates | [Start] – [End] |
| Campaign | [Existing: name / New: name] |
| Budget type | [ABO / CBO] · `[lifetime_abo / daily_abo / lifetime_cbo]` |
| Ad names | [The brand's pattern from its live ads, e.g. KE_T[n]_[PERSONA]_AW[n]_..._V1] |
| Additional settings | [Audience, placements, exclusions, bid strategy, engine mode and strictness] |
| Stop rule | [Pause rule from test_idea_list] |

#### 5. Success

| Field | Value |
| --- | --- |
| Primary | [The metric and how the engine reads it] |
| Supporting | [Secondary metrics with today's benchmarks] |
| Bar (current best) | Break-even [X]x · about $[N] per order · current best: [ad or group] at $[N] per order ([tag]) |

#### 6. Creative briefs

**Shared direction:** [One paragraph: the look for every creative in this test, what's always on it and what's never allowed.]

| ID | Format | Ad headline · CTA | Image visual | Image copy | Lever · reference | Ad copy |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | [Static format] | [Meta headline] ([N] chars) · [CTA button] | [Composition: subject, product's role, where the offer sits] | **[Headline]** / [Subline] / [Offer line or "—"] | [OLSEN lever] · Legend: [Copywriter] · [CL-id] [Principle name] · Model: “[Exact model headline]” ([CL-H-id]) · Applied as: [How the line uses the model] · [Reference name](https://...) | [Primary text] ([N] chars) |

[Video, Trybe creators and Motion only: one detail block per creative, as below. Statics: nothing here.]

#### 7. QA checklists

##### Creative QA

- [ ] Every creative follows the brand guidelines above (look, product on screen, never-list).
- [ ] The product is shown accurately; no banned imagery.
- [ ] Paired creatives differ only in the variable.
- [ ] Every reference link is real and opens.

##### Copy QA

- [ ] Openings match each creative's awareness label.
- [ ] Every headline passes the gate: visualise, falsify, only us.
- [ ] Every number is claimable (product facts or the brand's safe-proof list).
- [ ] No banned words or claims.
- [ ] Product names exactly as in the catalogue.
- [ ] Character counts within limits (primary ≤400, aim ≤125; headline ≤40).

##### Test QA

- [ ] One variable; everything else held constant.
- [ ] Labels are exact Kommerce values (persona, awareness, angle).
- [ ] The offer and the landing page price are confirmed and match the copy.
- [ ] The budget fits the account's safe test spend, or the overage is noted.
- [ ] No live test already answers this question.
- [ ] Ads go in **paused**.
- [ ] **Blocker:** [Any item that must clear before production; delete this line only if there are none]
````

---

## Detail blocks for Video, Trybe creators and Motion

Put them under the creative briefs table, one per creative, in ID order. In the main table,
"Image visual" is the hook frame and "Image copy" is the hook's on-screen text.

### Video

```markdown
##### A1 · Script

| Module | Script | Visual | Text overlay |
| --- | --- | --- | --- |
| Hook 1 | [VO] | [Shot] | [On-screen text] |
| Hook 2 | [VO] | [Shot] | [On-screen text] |
| Hook 3 | [VO] | [Shot] | [On-screen text] |
| Body | [VO, or "[original VO]"] | [Shots, product reveal] | [Overlays] |
| CTA | [VO] | [End card] | [CTA + offer line] |
```

### Trybe creators

```markdown
##### A1 · Creator brief

| Field | Value |
| --- | --- |
| Creator profile | [Who to cast, matched to the persona] |
| Creators · deliverables | [N] creators × [N] videos · [length] · 9:16 · raw + 1 edit · 3 hook takes |
| Hooks to film | 1. [Hook] 2. [Hook] 3. [Hook] |
| Talking points | 1. [Point] 2. [Point] 3. [Point] |
| Must say | [Approved claims, verbatim] |
| Never say | [Banned words and claims] |
| Usage & rights | [Placements, duration, whitelisting yes/no] |
| Product shipping | [What, how many, by when] |
```

### Motion

```markdown
##### A1 · Frames

| Frame | Time | On-screen text | Motion | Asset |
| --- | --- | --- | --- | --- |
| 1 · Hook | 0–2 s | [≤5 words] | [How it moves] | [Asset] |
| 2 · Proof or offer | 2–[N] s | [≤5 words] | [How it moves] | [Asset] |
| 3 · End card | [N]–[N] s | [CTA + offer line] | Hold | [Logo lockup] |
```
