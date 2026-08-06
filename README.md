# Kommerce Library

How Kommerce works, written down in plain markdown — the processes we run, the procedures inside
them, and the maps we make before deciding what to build.

Everything here is readable by Claude, Benjamin, and Kenny. That's the point: one source, whichever
tool you're working in.

## What's in here

The top level is the five jobs we do, plus `other/`. Everything about a job lives in one place.

```
.
├── README.md                      ← how to use this repo (you are here)
├── RUBRIC.md                      ← how we tell a process from a procedure
├── meta-audit/
├── angle-competitor-research/
├── creative-generation/
├── media-buying/
├── reporting/
└── other/
```

Every job folder has the same three inside it:

```
meta-audit/
├── skills/        ← procedures: single tasks, ready to copy into Claude or Benjamin
├── sops/          ← processes: multi-step, multi-person, with approvals
└── processes/     ← maps of how something works, before it's been turned into anything
```

So a finished skill lands at `meta-audit/skills/account-audit/SKILL.md`. Nothing sits loose at the
top of a job folder, and nothing sits outside one.

## The five jobs

| Folder | The job | What belongs here |
|---|---|---|
| `meta-audit/` | Meta Audit | Account audits, structural checks, wasted-spend reviews |
| `angle-competitor-research/` | Angle & Competitor Research | Angle mining, competitor teardowns, market and offer research |
| `creative-generation/` | Creative Generation | Briefs, scripts, hooks, static and video production |
| `media-buying/` | Media Buying | Launches, scaling, budget changes, kill rules, optimisation |
| `reporting/` | Daily & Weekly Reporting | Recurring client and internal reporting, dashboards, alerts |
| `other/` | Other — not a delivery job | Agency ops, onboarding, hiring, finance |

**Picking one:** go by the job it serves, not the tool it touches. A competitor teardown that happens
to read Meta Ad Library is `angle-competitor-research/`, not `meta-audit/`. If two genuinely fit,
pick the one whose outcome the work exists for and say so in the file. If nothing fits, it's
`other/` — don't invent a sixth job.

## Three ways to use it

**1. Use something that's already here.** Open the job folder, look in `skills/`, and copy the file
into your Claude project or Benjamin setup. It works as-is. Or just point Claude at this repo:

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

## The duplicate rule — applies to Job A and Job B

**Never create a second file for something we already have. Check first, every time.**

Before you write anything, search the repo for what they're describing:

1. Look in the job folder you'd file it under — both `skills/` and `sops/`.
2. Then check the other five job folders. Things get filed under the job they serve, so the same
   skill can be sitting somewhere you didn't expect.
3. Match on **what it does**, not what it's called. "Account audit", "Meta health check" and
   "wasted spend review" are very likely the same skill under three names.

**If nothing matches**, carry on — it's new. Say so briefly: *"Nothing like this in the library yet,
so this'll be a new one."*

**If something matches, stop and ask.** Don't write a file, don't create a v2, don't rename around
it. Put it to them plainly:

> *"We already have `meta-audit/skills/account-audit` — it does [one line on what it does]. Is what
> you're describing an update to that one, or a genuinely different thing?"*

Then:

| They say | Do this |
|---|---|
| It's an update | **Update the existing file in place.** Bump `version`, set `updated`, add a line to `## Version history` saying what changed and why. Never fork it. |
| It's genuinely different | Write a new file — and make the names and `description` fields clearly distinguish the two, so the next person doesn't hit the same question. |
| They're not sure | Read them the existing file's `## What good looks like`. That's usually enough to settle it. If it isn't, leave it and flag it for Som — an unresolved duplicate is better than two files nobody trusts. |

**Only treat something as new when it's genuinely new.** A different client, a different account, or
a slightly different threshold is not a new skill — that's the existing skill with a variable in it.
Prefer updating.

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

**First, run the duplicate rule** on whatever they've said they want to map. If we already have it,
that conversation happens now — not after you've spent twenty minutes interviewing them for a file
you can't write.

Then, one at a time, in your own words:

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
- Which job does it belong to? Go by the job it serves, not the tool it touches.
- If a process — which steps inside are self-contained procedures? (Usually several. Most useful
  part of the output.)
- Ready, or still changing / too vague to build on?

A process and the procedures inside it usually share a job, but not always — a media buying process
can contain a reporting procedure. File each piece under the job it serves, not under its parent's.

Give the verdict in plain language, no jargon:

> *"This runs over about a week and Rafael signs off before anything goes live, so it's a process
> rather than a single task. Inside it, three pieces stand on their own — the account audit, the
> angle research, and the weekly report. Those are the parts most worth pulling out. Match how you
> think about it?"*

If they disagree with the shape, they know something you don't. Back to Phase 2.

### Phase 5 — Write the map

Write to `<job>/processes/<kebab-case-name>.md`. Keep it tight — a map, not a specification.

````markdown
---
name: <kebab-case-name>
job: <meta-audit | angle-competitor-research | creative-generation | media-buying | reporting | other>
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
2. **Classify it** with `RUBRIC.md`. Process → `sops/`. Procedure → `skills/`. Then pick the job
   it belongs to — that's the top-level folder. If you can't tell from what they've given you, ask
   which of the six it's for; don't guess and don't default to `other/`.
3. **Run the duplicate rule.** Now that you know the job, search it — and the other five. If we
   already have this, stop and ask whether it's an update. Do not skip this because their version
   looks more polished than ours; a better draft of an existing skill is still an update to it.
4. **Check it has what it needs to be loadable** (below). Fill gaps by asking — one question at a
   time, same rules as Job A. Never invent.
5. **Ask the two questions people always leave out**, because a working-in-my-head skill almost
   never has them written down:
   - *"How would you know this worked?"*
   - *"Show me three times it went well and three times it went badly, and why."*
6. **Write the file**, preserving their wording wherever it's already clear. You're filing, not
   editing.
7. **Tell them what you filed, where, and anything still `OPEN:`.** Then PR.

### Minimum a file needs

Not a template — this is what Claude needs in order to find and load a skill at all:

```yaml
---
name: account-audit                 # kebab-case, matches the folder
job: meta-audit                     # one of the six — must match the folder it's in
description: >                      # one line: what it does AND when to use it.
  Audit a Meta ad account for wasted spend and structural issues.
  Use before any budget change or at the start of a monthly review.
owner: kendall
status: draft                       # draft | ready | live
version: 1                          # bump on every update to an existing file
updated: 2026-08-06                 # date of the last change
---
```

`description` is the field that decides whether the skill ever gets used — it's the only part always
in context, so write it as a trigger, not a summary. Everything below the frontmatter is theirs.

`job` must match the folder the file sits in. If they disagree, the folder is wrong or the
frontmatter is — fix it, don't leave both.

`version` starts at `1` and goes up by one each time the file changes meaningfully. Typo fixes don't
count. Every bump gets a line in `## Version history` at the bottom of the file:

```markdown
## Version history
| Version | Date | What changed |
|---|---|---|
| 2 | 2026-08-14 | Added the $50 spend floor before pausing — was pausing new ad sets too early |
| 1 | 2026-08-06 | First version, filed from Kendall's Claude project |
```

One line, saying what changed **and why**. The why is the part that stops someone re-introducing a
problem you already solved.

### Where it goes

```
<job>/skills/<name>/SKILL.md    ← plus resources/ or examples/ if they have them
<job>/sops/<name>.md
<job>/processes/<name>.md
```

For example:

```
meta-audit/skills/account-audit/SKILL.md
media-buying/sops/new-client-launch.md
reporting/processes/weekly-client-report.md
```

---

## Job C — Use something that's already here

1. Work out which job the request falls under, then look in that folder's `skills/` and `sops/`
   first. Check the other five before giving up — things get filed under the job they serve, which
   isn't always the one the request names. If nothing matches anywhere, say so — don't improvise a
   procedure and present it as ours.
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
