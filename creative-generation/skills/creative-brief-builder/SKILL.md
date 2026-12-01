---
name: creative-brief-builder
job: creative-generation
description: >
  Builds evidence-led ad TESTS in Kommerce's testing structure: Why, hypothesis, tagged evidence,
  plan, success criteria, money & engine, pre-launch checklist, and a creative brief per version in
  one of four modes (statics, video, Trybe creators, motion), each with a copy brief (on-image copy,
  scripts, Meta ad text) written from customer language. Confirms strategy via multiple choice
  before writing. Labels come from the brand's Kommerce values; every claim cites Kommerce data or
  competitor research, never instinct. ALWAYS use when Kendall asks to "write a brief", "brief [N]",
  "plan a test", "what should we test next", "build a test for [brand]", "write ad copy/hooks/
  headlines for a test", "turn this angle into a test", "model this swipe", or wants statics/videos
  for Meta or TikTok. Even "just a brief" gets wrapped in its test. Distinct from
  olsen-angle-engine and hook-writer: existing angles or copy go INTO a test here.
owner: som
status: draft
version: 2
updated: 2026-12-01
---

# Creative Brief Builder: test-first

The unit of work is a **test**, not a brief. A brief only exists to supply one version of a test.
Every test answers one question with money behind it, and every creative choice traces to
evidence.

Three rules override everything else:

1. **Evidence, not instinct.** Each line in Why, Evidence and Hypothesis cites a tagged source
   from Kommerce or competitor ad research. If the evidence isn't there, say so and propose a
   cheaper test or the research that's missing. Never fill the gap with "we think customers
   probably…".
2. **Labels come from Kommerce.** Persona, awareness, angle and goal use the brand's own values,
   copied exactly. Never invent, reword or merge a label. See `references/evidence-and-labels.md`.
3. **Strategy, not prompts.** Briefs say what the ad *says* and *shows* and why. Do not write
   image- or video-model prompts (camera specs, render settings, model syntax). Kommerce's
   generator and the designer or editor turn the brief into pixels.

---

## Entry modes (kept)

Detect the mode and proceed. Don't interrogate Kendall.

1. **Loose concept** ("test for Rovina, longevity angle"). Read the evidence first, then pick the
   goal, persona, awareness and angle from Kommerce's values. State your key choices in one line
   so he can redirect.
2. **Fully specified.** Use what he gave. If a label he names isn't one of the brand's Kommerce
   values, map it to the closest real value and flag the mapping. Don't silently swap it.
3. **Swipe to model.** Keep the URL as INSPO, log it as `COMP` evidence, and model the
   structure and pacing, never the copy. Swipe links are usually login-gated, so ask for the
   transcript, or pull the ad through the Foreplay tools if it's there.
4. **"What should we test next?"** Start from `test_idea_list`, then pressure-test each
   suggestion against learnings and patterns before writing it up.

Ask only about true blockers: no brand in Kommerce, product unknown, or zero evidence for any
angle. Strategy choices (mode, volume, the close calls) are confirmed once, in the strategy check
at step 5, never through a string of questions.

---

## Workflow

### 1. Load the brand (always)
`brand_list` → `brand_get` (sections: guide, personas, products, economics, evidence) gives personas with ids, products with ids, voice and
guardrails.

### 2. Gather evidence (always, before any creative thinking)
Run the reads in `references/evidence-and-labels.md` § Evidence reads. At minimum:
`brand_get` evidence, `learning_list`, `pattern_get` (all dimensions), and `test_list`
(so you don't re-run a test that's already answered). Then add competitor research
(`competitor_research_run`, or saved research in `brand_get` competitors) whenever the angle, offer
or format is new to the account. Give every fact you'll use an evidence tag as you go.
Also pull the copy research pack (`references/copywriting.md` §1): review themes, persona
language, the winning ads' copy, claimable numbers and claim rules. Copy is evidence-led too.

### 3. Fix the labels
Build the label sheet from `pattern_get` values and the brand's personas (see the reference).
Every test uses only these. If the right label doesn't exist, add it as a "**Blocker:**" in Test QA
and propose adding it (`persona_save` for personas). Don't use it as if it existed.

### 4. Design the test(s)
For each test, decide in this order:
- **Question:** the one thing it settles.
- **Goal:** `angle` (which message pays), `audience` (is this persona worth buying), or `leak`
  (fix one funnel step with a new page or offer).
- **Variable vs constants:** change one thing; hold everything else equal and write the
  constants down.
- **Versions:** each one is an ad set, and each has a short label.
- **Mode:** Statics, Video, Trybe creators or Motion (`references/creative-modes.md` §
  Choosing a mode). Recommend one from evidence: the format the winning ads ran in, what the
  brand rules allow (no AI people, for example), and what can be produced before launch.
- **Volume:** ad sets × ads per version. Default to 3 ads per version; go up to 5 only when the
  budget from `test_idea_list` (pass goal, persona, awareness and versions to size your own shape) can feed them. More ads on the same budget means slower reads.
- **The bar and budget:** from `test_idea_list` (pass goal, persona, awareness and versions to size your own shape) (break-even ROAS, engine budget, test days,
  stop rule). Don't make up numbers.

Section content: `references/test-format.md`. Layout: `references/brief-template.md` only.

### 5. Strategy check (always, before any doc or full brief)
Don't write the doc yet. Confirm the strategy in **two short rounds**, because the right volume
and close-call options depend on the mode. Never ask a question whose options assume an answer
the user hasn't given yet.

**Round 1: mode.**
1. Show the recommendation in chat, one line each, with evidence tags: question · goal ·
   persona · awareness · angle · the variable · recommended mode · budget and dates · the biggest
   blocker. Also flag any live test that already answers this question in a given mode, for
   example "statics would repeat T-1".
2. Ask **one** tappable question (`ask_user_input_v0`, `multi_select`): Statics · Video · Trybe
   creators · Motion, with the recommended mode first, marked "(recommended)", and a few words of
   why on each. Offer only modes that the brand rules and timeline allow.
3. Stop and wait.

**Round 2: the plan, as complete packages.**
1. If the chosen mode changes the test, say so in one or two lines first. For example, when the
   recommended question only works in another mode, or a live test already covers it in this
   mode, re-pick the question from the evidence for that mode (`test_idea_list`, learnings).
2. Ask **one** `single_select` question whose options are complete packages, 2–4 of them. Each
   package is one line: test question · persona · volume in the mode's own units · budget.
   Statics → "ad sets × statics"; Video → "ad sets × hooks on one body"; Trybe creators →
   "ad sets × creators"; Motion → "ad sets × pieces". Put the recommended package first, marked
   "(recommended)". A "switch mode" package is allowed, and it carries its own volume too.
3. If several modes were picked, ask one package question per mode (each becomes its own test).
4. Stop and wait.

**Dependency rule (applies to every round).** Never put two questions in the same round when
the options of one depend on the answer to the other: a package carries both choices at once.
Two questions may share a round only when every option in one makes sense with every option in
the other. Check each pairing before sending; if any pair reads as nonsense ("how many statics"
after "use creators"), bundle them into packages or ask them in separate rounds.

Then apply the answers:
- A choice that goes against the evidence → accept it, and note the risk once as a "**Blocker:**" in
  Test QA.
- A free-text change → apply it, and re-ask only if it opens a new close call.

Skip a round only when Kendall has already given its answers in his request, or says "just write
it". Even then, state the strategy in one line before writing.

### 6. Write the creative and its copy brief for each version
Use the confirmed mode's section-8 table in `references/brief-template.md` and the content rules in `references/creative-modes.md`, plus the craft rules in
`references/creative-craft.md`. Each creative carries its own rationale line, which states the
evidence tag it builds on.

Then write the **copy brief** for every creative with `references/copywriting.md`: the headline
job by awareness level, 3 ranked headline or hook options, subline, offer line, CTA, and the Meta
ad text fields with character counts. Every line names its source (VOC, L-n, PAT, BRAND), and
every headline goes through the three-question gate. Run the copy QA checklist (§8) before
writing the doc.

### 7. Deliver (fixed format, every time)
1. Fill `references/brief-template.md` **exactly** as markdown in `/home/claude/brief.md`:
   TL;DR overview → Creative tests (one `### Test N` block per test: one-line Hypothesis,
   one-line Why, 5–6 Evidence rows, Creative briefs, Plan, Success, QA) → Brand guidelines
   (visual only), with the same headings, tables, columns and row labels for every run. Keep it
   lean: numbers and short phrases, not paragraphs.
   `examples/sample-brief.md` shows a correct fill.
2. Run `python3 <skill folder>/scripts/check_brief.py /home/claude/brief.md`. Fix every reported
   problem and re-run until it prints `OK`. Never deliver a brief that hasn't passed.
3. Write the doc (a Claude Doc when available; a Word file via the docx skill only if Kendall
   asks for Word). Plant pending sections for the TL;DR overview, one per test under "Creative
   tests", and the Brand guidelines, then fill each with its block from `brief.md` copied
   verbatim. No rewording, regrouping or extra sections.
4. In chat, give one line per test: the title, the volume line, and the key evidence.
5. **Offer, don't auto-run, the Kommerce save.** On his OK, follow § Saving to Kommerce in
   `references/test-format.md`: `test_create` (draft only, titled with the test's title), then
   `brief_write` for each version. Show versions, budget and bar before calling `test_create`.
   Once creatives exist, offer `creative_copy_write` for the ad copy. Nothing gets published to
   Meta unless he explicitly asks, and then only paused.

## Multiple tests
"3 tests" means three separate questions, each with its own goal or variable and its own
evidence. Two tests that would answer the same question get merged. Order the index by expected
value: the size of the gap the evidence shows × how cheap the test is to read.

## Reference files
- `references/brief-template.md`: **the only layout definition.** Exact headings, tables,
  columns and row labels, plus the four section-8 mode tables. **Read every time, before
  writing.**
- `scripts/check_brief.py`: enforces the template. Run it on every brief before delivering.
- `examples/sample-brief.md`: a filled brief (Ruth+Bo, T-7) that passes the checker, including one copy legend per creative.
- `references/test-format.md`: what to write in each numbered section, and how to save to
  Kommerce. **Read every time.**
- `references/creative-modes.md`: the four modes, how to choose one, their `brief_kind`, and
  content rules per mode. **Read every time.**
- `references/evidence-and-labels.md`: which Kommerce and competitor reads to run, the evidence
  tag vocabulary, how to build the label sheet, and the labelling rules. **Read every time.**
- `references/copywriting.md`: the copywriting sub-skill. Copy research pack, headline job by
  awareness (Schwartz), appeals (Caples), the three-question gate (Harry Dry), copy skeletons by
  static format, rules per mode, Meta text limits, where the copy goes and copy QA. **Read
  every time copy is written.**
- `references/copy-library/` + `scripts/find_copy_refs.py`: principles, proven headlines and
  whole-ad records extracted from the legendary copywriters' collections. Query it while
  writing copy (`copywriting.md` §3); never open the source PDFs.
- `references/creative-craft.md`: hooks, OLSEN levers as a craft lens, the module library,
  writing quality bar, and swipe modeling. Read when writing the creative.

## Kommerce tool names
Kommerce renames tools from time to time. If a name here is refused, call `server_get` for the
current names and what changed, then carry on. As of Nov 2026: `brand_list`, `brand_get`,
`learning_list`, `pattern_get`, `pattern_ad_list`, `test_list`, `test_get`, `test_idea_list`,
`test_create`, `brief_write`, `creative_generate`, `creative_copy_write`, `ad_tag_update`,
`persona_save`, `competitor_research_run`, `ad_publish` (always paused).

## What good looks like
- `OPEN:` how you'd know a brief from this skill worked (e.g. test launched unchanged, read cleanly, beat the bar). Owner to fill in.

## What goes wrong
- `OPEN:` three briefs that went well and three that went badly, and why. Owner to fill in.

## Version history
| Version | Date | What changed |
|---|---|---|
| 1 | 2026-11-24 | First version, filed from Som's Claude skill (creative-brief-builder) |
| 2 | 2026-12-01 | Copy library (`references/copy-library/`, `find_copy_refs.py`): principles, headlines and ads extracted from the Legendary Ads Vault (Schwab, Barton, Bencivenga, Karbo so far). One copy legend per creative with its exact model headline, verified by `check_brief.py`. Leaner brief: one-line hypothesis and why, 5–6 evidence rows, creative briefs before plan, visual-only brand guidelines at the bottom. Ruth+Bo sample brief. |
