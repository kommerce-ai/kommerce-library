# Rubric — Process or Procedure?

Applied in Phase 4, against a **confirmed** process map. Don't classify from a half-finished
interview; the signals below all come from details people only give up when pushed.

---

## The distinction

**Process** — a business process. Runs over time, involves more than one person, has handoffs and
usually an approval. Finishing it changes the state of the business.
*Media buying. Client onboarding. Monthly reporting cycle.*

**Procedure** — a single self-contained task. One person or system, one sitting, one clear output,
nobody signing off in the middle.
*Audit a Meta account. Write an ad brief. Pull last month's spend by ad set.*

## The primary test

> **Can one person or system do this in one sitting and end up with one clear output, with nobody
> needing to approve anything partway through?**

Yes → **Procedure.** No → **Process.**

That resolves most cases. Use the signals below when it doesn't, or to sanity-check.

---

## Six signals

| Signal | Leans **Procedure** | Leans **Process** |
|---|---|---|
| **Duration** | Minutes to a few hours | Days or weeks |
| **People** | One | Two or more, with work passing between them |
| **Approval** | None partway through | Someone signs off before it can continue |
| **Waiting** | Runs start to finish uninterrupted | Waits on a client, a platform, or data to accumulate |
| **Output** | One artifact you could point at | A changed state in the business |
| **Branching** | A handful of conditions | Many paths depending on client, budget, or situation |

**Reading it:** 4+ in one column decides it. A 3–3 split almost always means it's a process with a
big procedure sitting inside it — go to the mixed case.

---

## The mixed case — expect this most of the time

Most real things people bring will be **a process containing two to six procedures.** That is the
normal result, not a failure of the interview, and it's the most useful output this repo produces.

When it happens:

1. Classify the whole thing as a **process**.
2. Walk each step and apply the primary test to it individually.
3. List every step that passes under `## Self-contained pieces`, with one line on why.

Those pieces are the handoff list — the parts most worth pulling out and building first.

**A step is a self-contained piece if:** one person does it start to finish, it has a clear input and
a clear output, and you could hand it to someone else with a page of instructions.

**A step is NOT self-contained if:** it's mostly waiting, it's just "get approval," it's a judgment
call with no procedure behind it, or it only makes sense in the context of the step before it.

---

## Readiness — a separate question

Classification says *what it is.* Readiness says *whether it's worth building on yet.* Don't conflate
them: a perfectly-classified process that's still changing weekly is not ready, and a messy-sounding
one that's been stable for a year might be.

Three checks:

| Check | Not ready if |
|---|---|
| **Stability** — has the method changed in the last month? | It changed, and they expect it to change again |
| **Success criterion** — can they say how they'd know it worked? | Still vague after two attempts at the question |
| **Examples** — can they give three real good and three real bad outcomes, with reasons? | They can't produce real ones, only hypotheticals |

Any failure → `ready: no`, and name exactly what's missing. **Still write the map.** A map of an
unstable process is useful; building on one is not.

---

## Common traps

| Sounds like | Actually is | Why |
|---|---|---|
| "Launching a campaign" | **Process** | Sounds like one task, but a client or media buyer approves before it goes live |
| "Client onboarding" | Often a **procedure** | Sounds huge, but if one person does it in an afternoon from a checklist, it's one task |
| "Weekly reporting" | Depends entirely | Auto-generated and sent = procedure. Someone reviews and adds commentary before it goes out = process |
| Anything with *"then I check with…"* | **Process** | That's a handoff, even when it's informal |
| Anything on a schedule | **Not automatically a process** | Recurrence isn't the same as multi-step. A daily task is still one task |
| Anything they call "the X system" | Usually a **process** | People name processes, not tasks |
| *"It depends on the client"* | Unfinished interview | Go back and get the branches. Don't classify around a gap |

---

## Worked examples

| Thing | Signals | Verdict |
|---|---|---|
| **Audit a Meta ad account** | ~1 hour · one person · no approval · one output (findings) · no waiting | **Procedure** |
| **Media buying** | Ongoing · buyer + client + creative · approval before launch · waits for data to accumulate · branches by budget | **Process** — contains audit, angle research, launch, reporting |
| **Write a video ad brief** | ~30 min · one person · reviewed after, not during · one output | **Procedure** |
| **Take a client from signed to live** | ~1 week · 3+ people · multiple sign-offs · waits on client assets | **Process** — contains Brand Brain build, audit, first creative batch |
| **Pause ads breaching kill rules** | Minutes · automated · but spend is involved and someone must approve | **Procedure with an approval gate** — note the gate prominently |
| **Monthly client report** | 2 hours · one person pulls, one reviews · goes to client | **Process** if the review is a real gate; **Procedure** if the reviewer just glances |

---

## Output

Whatever the verdict, write it into `<job>/processes/<name>.md` with:

- the verdict and the one-line reason
- the job it belongs to, and the one-line reason if it wasn't obvious
- the six signals and what you found for each
- readiness, and what's missing if not ready
- the self-contained pieces, if it's a process

The six job folders are listed in `README.md`. Classification and job are independent: the verdict
says *what kind of thing it is* and decides whether the file lands in `skills/` or `sops/`; the job
says *which folder it lives under*. A process and a procedure can share a job; a process can contain
procedures belonging to another one.

State the verdict plainly and give the reason. If it's genuinely borderline, say so and say what
would tip it — a borderline call that's flagged is fine; a confident wrong one is not.
