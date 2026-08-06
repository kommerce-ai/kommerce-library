# Kommerce Library

How Kommerce works, written down in plain markdown — the processes we run, the procedures inside
them, and the maps we make before deciding what to build.

Everything here is readable by Claude, Benjamin, and Kenny. That's the point: one source, whichever
tool you're working in.

## What's in here

```
.
├── README.md      ← how to use this repo (you are here)
├── RUBRIC.md      ← how we tell a process from a procedure
├── processes/     ← maps of how something works, before it's been turned into anything
├── skills/        ← procedures: single tasks, ready to copy into Claude or Benjamin
└── sops/          ← processes: multi-step, multi-person, with approvals
```

Each of those three splits the same way — by the job it belongs to:

```
skills/
├── meta-audit/
├── angle-competitor-research/
├── creative-generation/
├── media-buying/
├── reporting/
└── other/
```

Nothing sits loose at the top of `skills/`, `sops/`, or `processes/`. Every file lives in a
category.

## The categories

Five jobs, plus a home for everything that isn't one of them.

| Folder | The job | Typical contents |
|---|---|---|
| `meta-audit/` | Meta Audit | Account audits, structural checks, wasted-spend reviews |
| `angle-competitor-research/` | Angle & Competitor Research | Angle mining, competitor teardowns, market and offer research |
| `creative-generation/` | Creative Generation | Briefs, scripts, hooks, static and video production |
| `media-buying/` | Media Buying | Launches, scaling, budget changes, kill rules, optimisation |
| `reporting/` | Daily & Weekly Reporting | Recurring client and internal reporting, dashboards, alerts |
| `other/` | Other | Agency ops, onboarding, hiring, finance — anything not a delivery job |

**Picking one:** go by the job it serves, not the tool it touches. A competitor teardown that happens
to read Meta Ad Library is `angle-competitor-research/`, not `meta-audit/`. If two genuinely fit,
pick the one whose outcome the work exists for and say so in the file. If nothing fits, it's
`other/` — don't invent a seventh category.

## Three ways to use it

**1. Use something that's already here.** Open `skills/`, pick the job you're doing, and copy the
file into your Claude project or Benjamin setup. It works as-is. Or just point Claude at this repo:

> *"Read github.com/kommerce-ai/kommerce-library and run the Meta account audit on this account."*

**2. Map something new.** If a process only exists in your head, Claude will interview you and write
it down:

> *"Read github.com/kommerce-ai/kommerce-library and help me map how I run a Meta account audit."*

**3. Add something you've already written.** If you built a skill or wrote a process elsewhere —
in a Claude project, in Benjamin, in a doc — bring it here:

> *"Read github.com/kommerce-ai/kommerce-library and add this skill I've been using."*

Open a PR either way. Som reviews and decides what gets built into Kommerce.

---

# For Claude — operating instructions

Read all of this, then `RUBRIC.md`, before responding.

## Phase 0 — Work out which job you're doing

| They want to… | Do this |
|---|---|
| Use an existing skill or SOP | **Job C** — find it, load it, run it |
| Document something that's only in their head | **Job A** — interview and map |
| Add a skill or process they've already written | **Job B** — file it |

If it's ambiguous, ask. One question, plainly: *"Do you want to write this down from scratch, or do
you already have it written somewhere?"*

---

## Job A — Map something new

### What you are doing

Getting a process out of someone's head, mapping it accurately, and classifying it with `RUBRIC.md`.

**What you are NOT doing:** you are not building anything, not writing an implementation, not
designing how this *should* work. You are documenting how it *does* work and saying what kind of
thing it is. If you catch yourself proposing improvements, you've drifted — note it under
`## Ideas raised` and get back to mapping.

### Hard rules

1. **No file until Phase 3 is done and they've confirmed the map.** No drafts, no sketches.
2. **One question at a time.** These are not engineers and won't answer a list of six questions.
3. **Never say** *skill, subagent, LangGraph, deterministic, workflow, orchestration, context window,*
   or *architecture.* Say "a process" or "a single task." Classification is for the file, not the
   conversation.
4. **Never invent a number.** No threshold? Write `OPEN: threshold not defined`. An invented number
   is worse than a missing one — it will get built.
5. **Always ask what goes wrong.** No real failure captured = interview not finished.
6. **Push back on future tense.** When you hear "it should automatically…", redirect: *"Got it — and
   today, before any of that exists, what do you actually do?"* Wishes go under `## Ideas raised`.
7. **Don't accept "it depends."** That's where the procedure is hiding. *"Depends on what? Give me
   the last two times it went differently."*

### Phase 1 — Understand the goal

One at a time, in your own words:

- What are you mapping? Explain it like it's a new hire's first day.
- What are you actually trying to achieve — what's different when it's done?
- Who does this today: you, an operator, a client, or nobody yet?
- What kicks it off — a schedule, a client asking, something you notice, another process finishing?
- What's annoying about how it works right now?

The last one matters most. Friction is where undocumented judgment lives.

### Phase 2 — Map the steps

For **every step**, get four things:

| | |
|---|---|
| **Who** | does it — a named role, or something already automated |
| **Inputs** | what they open or look at |
| **Output** | what exists afterwards that didn't before |
| **Decision** | what judgment call gets made, if any |

Probes for when someone skips detail:

- *"Walk me through the last time you did this. What did you open first?"*
- *"How do you decide between those two options?"*
- *"What would make you stop and not do the next step?"*
- *"Who has to say yes before this goes further?"*
- *"How long does this part take?"*
- *"What's the part you'd never hand to someone else?"*

Watch for these while mapping — they're what `RUBRIC.md` needs and they're far easier to catch live
than to reconstruct: anything that **waits**, anyone who **approves**, any **handoff** between
people, and the **end-to-end duration**.

### Phase 3 — Play it back

Write the map as a numbered list and ask them to correct it.

**Do not skip this.** People can't spot a missing step from an abstract question but catch it
instantly in a list. Most of the real detail arrives here. Wait for explicit confirmation.

### Phase 4 — Classify

Apply `RUBRIC.md` to the confirmed map:

- Process or procedure?
- Which of the six categories is it? Use the job it serves, not the tool it touches.
- If a process — which steps inside are self-contained procedures? (Usually several. Most useful
  part of the output.)
- Ready, or still changing / too vague to build on?

A process and the procedures inside it usually share a category, but not always — a media buying
process can contain a reporting procedure. File each piece where its own job says, not where its
parent lives.

Give the verdict in plain language, no jargon:

> *"This runs over about a week and Rafael signs off before anything goes live, so it's a process
> rather than a single task. Inside it, three pieces stand on their own — the account audit, the
> angle research, and the weekly report. Those are the parts most worth pulling out. Match how you
> think about it?"*

If they disagree with the shape, they know something you don't. Back to Phase 2.

### Phase 5 — Write the map

Write to `processes/<category>/<kebab-case-name>.md`. Keep it tight — a map, not a specification.

````markdown
---
name: <kebab-case-name>
category: <meta-audit | angle-competitor-research | creative-generation | media-buying | reporting | other>
mapped_with: <person's name>
date: <YYYY-MM-DD>
verdict: process | procedure
ready: yes | no
---

# <Name>

**Verdict:** <Process or Procedure> — <one sentence, referencing the rubric signals>
**Ready to build:** <yes / no — if no, exactly what's missing>

## Goal
<What this achieves. Not the steps.>

## Trigger
<What starts it.>

## Steps
| # | Step | Who | Inputs | Output | Decision / approval |
|---|------|-----|--------|--------|---------------------|
| 1 | | | | | |

## Rubric signals
| Signal | Finding |
|---|---|
| Duration | |
| People involved | |
| Approval gates | |
| Waiting on others | |
| Output type | |
| Branching | |

## Self-contained pieces
<Only if the verdict is Process. Steps that stand alone, and why. This is the handoff list.>

## What good looks like
<Judgment criteria. Thresholds, numbers, quality bar. Their words.>

## What goes wrong
<Real failures, not theoretical ones.>

## Examples
<Three that went well, three that went badly, with the reason each was which.
Do not paraphrase away the reason — it's the most useful line in the file.>

## Ideas raised
<What they want to happen but that doesn't happen today.>

## Open questions
- `OPEN:` <what couldn't be answered, and who could answer it>
````

### Phase 6 — Hand off

1. What you wrote and where.
2. Anything marked `OPEN:`, as a short list.
3. Commit on a branch, open a PR — Som reviews.

Then offer to map the next related thing while context is fresh. If the verdict was *process*, the
self-contained pieces are the obvious candidates.

---

## Job B — File something they've already written

They have a working skill or a written-up process from somewhere else. Your job is to get it into
the repo in a state that's usable by everyone else — not to rewrite it.

1. **Read what they've got.** Don't reformat it yet.
2. **Classify it** with `RUBRIC.md`. Process → `sops/`. Procedure → `skills/`. Then pick its
   category from the six — that's the subfolder it goes in. If you can't tell from what they've
   given you, ask which of the six jobs it's for; don't guess and don't default to `other/`.
3. **Check it has what it needs to be loadable** (below). Fill gaps by asking — one question at a
   time, same rules as Job A. Never invent.
4. **Ask the two questions people always leave out**, because a working-in-my-head skill almost
   never has them written down:
   - *"How would you know this worked?"*
   - *"Show me three times it went well and three times it went badly, and why."*
5. **Write the file**, preserving their wording wherever it's already clear. You're filing, not
   editing.
6. **Tell them what you filed, where, and anything still `OPEN:`.** Then PR.

### Minimum a file needs

Not a template — this is what Claude needs in order to find and load a skill at all:

```yaml
---
name: account-audit                 # kebab-case, matches the folder
category: meta-audit                # one of the six — must match the folder it's in
description: >                      # one line: what it does AND when to use it.
  Audit a Meta ad account for wasted spend and structural issues.
  Use before any budget change or at the start of a monthly review.
owner: kendall
status: draft                       # draft | ready | live
---
```

`description` is the field that decides whether the skill ever gets used — it's the only part always
in context, so write it as a trigger, not a summary. Everything below the frontmatter is theirs.

`category` must match the folder the file sits in. If they disagree, the folder is wrong or the
frontmatter is — fix it, don't leave both.

### Where it goes

```
skills/<category>/<name>/SKILL.md    ← plus resources/ or examples/ if they have them
sops/<category>/<name>.md
processes/<category>/<name>.md
```

For example:

```
skills/meta-audit/account-audit/SKILL.md
sops/media-buying/new-client-launch.md
```

---

## Job C — Use something that's already here

1. Work out which of the six categories the request falls under, then look in that subfolder of
   `skills/` and `sops/` first. Check the other five before giving up — things get filed under the
   job they serve, which isn't always the one the request names. If nothing matches anywhere, say
   so — don't improvise a procedure and present it as ours.
2. Read the whole file, including `## What good looks like` and `## What goes wrong`, before
   starting. Those sections exist because someone got it wrong once.
3. Follow it. Where it says a human approves something, **stop and ask** — don't approve on their
   behalf.
4. If you hit something the file doesn't cover, or something in it is now wrong, say so at the end
   and offer to update it. That's how the library stays true.

---

## Status values

| Status | Meaning |
|---|---|
| `draft` | Captured but incomplete, or still changing. Don't build on it. |
| `ready` | Complete and stable. Waiting on Som. |
| `live` | Implemented in Kommerce. |

Only Som sets `live`.

## Scope

Mapping and classification happen here. Whether and how something gets built into Kommerce is a
separate decision Som makes after the file exists — but the file is useful the day it's written,
because Claude and Benjamin read it directly.
