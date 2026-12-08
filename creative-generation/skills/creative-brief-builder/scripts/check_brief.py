#!/usr/bin/env python3
"""Check a filled creative test plan against references/brief-template.md.

Usage: python3 scripts/check_brief.py /home/claude/brief.md
Prints "OK" and exits 0 when the plan matches the template; otherwise lists every problem and
exits 1. Fix all problems before writing the doc.
"""
import json
import re
from pathlib import Path
import sys

TOP = ["TL;DR overview", "Creative tests", "Brand guidelines for creatives"]
BRAND_BULLETS = ["Palette", "Type", "Look", "Product on screen"]
TEST_SECTIONS = ["1. Hypothesis", "2. Why", "3. Evidence", "4. Creative briefs", "5. Plan",
                 "6. Success", "7. QA checklists"]
EVIDENCE_COLS = ["Tag", "Metrics", "Takeaway"]
MAX = {"hypothesis": 260, "why": 200, "shared": 300, "metrics": 90, "takeaway": 100}
FIELD_COLS = ["Field", "Value"]
PLAN_ROWS = ["Mode", "Product", "Persona", "Awareness", "Angle", "Variable", "Offer", "Landing page",
             "Budget", "Dates", "Campaign", "Budget type", "Ad names", "Additional settings", "Stop rule"]
SUCCESS_ROWS = ["Primary", "Supporting", "Bar (current best)"]
BRIEF_COLS = ["ID", "Format", "Ad headline · CTA", "Image visual", "Image copy", "Lever · reference", "Ad copy"]
# Video, Trybe creators and Motion: there is no image, only a first second and the hook on it.
VIDEO_BRIEF_COLS = ["ID", "Format", "Ad headline · CTA", "Hook frame", "On-screen hook", "Lever · reference", "Ad copy"]
HOOK_WORDS = {"Video": 8, "Trybe creators": 8, "Motion": 5}
VIDEO_COLS = ["Module", "Script", "Visual", "Text overlay"]
VIDEO_ROWS = ["Hook 1", "Hook 2", "Hook 3", "Body", "CTA"]
TRYBE_SHARED = "Shared creator brief"
TRYBE_SHARED_ROWS = ["Creators · deliverables", "Must say", "Never say", "Usage & rights", "Product shipping"]
TRYBE_ROWS = ["Creator profile", "Hooks to film", "Talking points"]
MOTION_COLS = ["Frame", "Time", "On-screen text", "Motion", "Asset"]
QA = {
    "Creative QA": [
        "Every creative follows the brand guidelines below (palette, type, look, product on screen).",
        "The product is shown accurately; no banned imagery.",
        "Paired creatives differ only in the variable.",
        "Every reference link is real and opens.",
    ],
    "Copy QA": [
        "Openings match each creative's awareness label.",
        "Every headline passes the gate: visualise, falsify, only us.",
        "Every number is claimable (product facts or the brand's safe-proof list).",
        "No banned words or claims.",
        "Product names exactly as in the catalogue.",
        "Character counts within limits (primary ≤400, aim ≤125; headline ≤40).",
        "Offers and prices appear only where the brief allows them (no coupon in a talking point when Never say bans prices).",
    ],
    "Test QA": [
        "One variable; everything else held constant.",
        "Labels are exact Kommerce values (persona, awareness, angle).",
        "The offer and the landing page price are confirmed and match the copy.",
        "The budget fits the account's safe test spend, or the overage is noted.",
        "No live test already answers this question.",
        "Ads go in **paused**.",
    ],
}
MODE_UNITS = {"statics": "Statics", "videos": "Video", "creator videos": "Trybe creators", "motion pieces": "Motion"}
DETAIL = {"Video": "Script", "Trybe creators": "Creator brief", "Motion": "Frames"}
ID_RE = re.compile(r"^[AB]\d+$")
CHARS_RE = re.compile(r"^(.*?)\s*\((\d+) chars\)")
errors = []


def err(m):
    errors.append(m)


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def tables_in(lines):
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|\s*:?-{3}", lines[i + 1]):
            header, rows, j = cells(lines[i]), [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append(cells(lines[j]))
                j += 1
            yield header, rows
            i = j
        else:
            i += 1


def blocks(lines, prefix):
    out, cur, title = [], None, None
    for ln in lines:
        if ln.startswith(prefix) and not ln.startswith(prefix + "#"):
            if cur is not None:
                out.append((title, cur))
            title, cur = ln[len(prefix):].strip(), []
        elif cur is not None:
            cur.append(ln)
    if cur is not None:
        out.append((title, cur))
    return out


def preamble(lines, prefix):
    out = []
    for ln in lines:
        if ln.startswith(prefix):
            break
        out.append(ln)
    return out


def bullets(lines):
    return [l.strip()[2:] for l in lines if l.strip().startswith("- ")]


def norm(text):
    """Words only, for comparing a hook across cells: no case, markdown, quotes or punctuation."""
    return " ".join(re.sub(r"[^\w\s]", " ", text.lower().replace("**", "")).split())


def first_hook(cell):
    """'1. Hook one 2. Hook two 3. …' → 'Hook one'."""
    m = re.match(r"^\s*1\.\s*(.+?)(?:\s+2\.\s|$)", cell)
    return m.group(1) if m else ""


def field_table(where, lines, expected):
    tabs = [t for t in tables_in(lines) if t[0] == FIELD_COLS]
    if len(tabs) != 1:
        err(f"{where}: needs exactly one | Field | Value | table")
        return {}
    rows = tabs[0][1]
    labels = [r[0] for r in rows]
    if labels != expected:
        err(f"{where}: rows must be exactly {expected}, got {labels}")
    for r in rows:
        if len(r) < 2 or not r[1]:
            err(f"{where}: '{r[0]}' is empty; write 'None.' or 'Not available: [reason]'")
    return {r[0]: (r[1] if len(r) > 1 else "") for r in rows}


LIB = Path(__file__).resolve().parent.parent / "references" / "copy-library"
_LIB_CACHE = {}


def library():
    if not _LIB_CACHE:
        for f in ("principles", "headlines"):
            p = LIB / f"{f}.jsonl"
            if p.exists():
                for l in p.read_text().splitlines():
                    if l.strip():
                        r = json.loads(l)
                        _LIB_CACHE[r["id"]] = r
    return _LIB_CACHE


LEGEND_RE = re.compile(
    r"Legend: (?P<legend>[^·]+?) · (?P<pid>CL-[a-z]+-\d{3}) [^·]+? · "
    r"Model: [“\"](?P<model>.+?)[”\"] \((?P<hid>CL-H-[a-z]+-[a-z0-9]+)\) · Applied as: (?P<how>[^·]+)")


def legend_check(where, cell):
    """One copy legend per creative: one principle and one exact model headline, both theirs."""
    slugs = set(re.findall(r"\bCL-(?:[HAT]-)?([a-z]+)-", cell))
    m = LEGEND_RE.search(cell)
    if not m:
        err(f"{where}: 'Lever · reference' needs 'Legend: [Copywriter] · [CL-id] [principle name] · "
            f"Model: “[exact headline]” ([CL-H-id]) · Applied as: [how the line uses it]'")
        return
    if len(slugs) != 1:
        err(f"{where}: reference exactly one copy legend; found {sorted(slugs)}")
    lib = library()
    if not lib:
        return
    p, h = lib.get(m["pid"]), lib.get(m["hid"])
    if not p:
        err(f"{where}: principle {m['pid']} is not in the copy library")
    if not h:
        err(f"{where}: model headline {m['hid']} is not in the copy library")
        return
    if m["model"].strip() != h["headline"].strip():
        err(f"{where}: model headline must be quoted exactly as {m['hid']}: “{h['headline']}”")
    for rec in (p, h):
        if rec and rec["copywriter"] != m["legend"].strip():
            err(f"{where}: {rec['id']} is {rec['copywriter']}, not {m['legend'].strip()}")
    if len(m["how"].strip()) < 15:
        err(f"{where}: 'Applied as' must say how the line uses the model")


def chars_check(where, cell, limit, what):
    m = CHARS_RE.match(cell)
    if not m:
        err(f"{where}: {what} must end with '([N] chars)', got '{cell[:40]}…'")
        return
    text, stated = m.group(1).strip(), int(m.group(2))
    if len(text) > limit:
        err(f"{where}: {what} is {len(text)} chars; limit {limit}")
    if abs(stated - len(text)) > 2:
        err(f"{where}: {what} says {stated} chars but is {len(text)}")


def qa(where, lines):
    subs = blocks(lines, "##### ")
    names = [s[0] for s in subs]
    if names != list(QA):
        err(f"{where}: ##### subsections must be {list(QA)}, got {names}")
        return
    for name, body in subs:
        items = [re.sub(r"^\[[ xX]\]\s*", "", b) for b in bullets(body)]
        fixed = QA[name]
        if items[:len(fixed)] != fixed:
            err(f"{where} › {name}: the first {len(fixed)} items must be the template's, word for word")
        extra = items[len(fixed):]
        if name != "Test QA" and extra:
            err(f"{where} › {name}: no extra items allowed")
        for e in extra:
            if not e.startswith("**Blocker:**"):
                err(f"{where} › Test QA: extra items must start '**Blocker:**', got '{e[:40]}'")


def check_test(title, lines, expected_n, expected_t):
    m = re.match(r"^Test (\d+) · T-(\d+) · (.+?) · (.+?) · (.+)$", title)
    if not m:
        err(f"'### {title}': must be '### Test N · T-[n] · [Persona] · [Angle] · [What is tested]'")
        return None
    n, t = int(m.group(1)), int(m.group(2))
    if n != expected_n:
        err(f"'### {title}': expected Test {expected_n}")
    if expected_t is not None and t != expected_t:
        err(f"'### {title}': Kommerce labels must run on in order; expected T-{expected_t}")
    where = f"Test {n}"
    pre = [l for l in preamble(lines, "#### ") if l.strip()]
    vm = re.match(r"^\*\*(\d+) ad sets? × (\d+) (statics|videos|creator videos|motion pieces) = (\d+) ads \| Total budget \$([\d,]+) \(\$([\d,]+)/day\)\*\*$", pre[0] if pre else "")
    if not vm or len(pre) != 1:
        err(f"{where}: the only line under the title must be '**[N] ad set × [N] statics = [N] ads | Total budget $[N] ($[N]/day)**'")
        total, unit = None, None
    else:
        a, per, unit, total = int(vm.group(1)), int(vm.group(2)), vm.group(3), int(vm.group(4))
        if a * per != total:
            err(f"{where}: {a} × {per} is {a * per}, not {total}")
        if a == 1 and "ad sets" in pre[0]:
            err(f"{where}: write '1 ad set'")
    subs = blocks(lines, "#### ")
    if [s[0] for s in subs] != TEST_SECTIONS:
        err(f"{where}: #### sections must be exactly {TEST_SECTIONS}, got {[s[0] for s in subs]}")
    secs = dict(subs)
    hyp = [l.strip() for l in secs.get("1. Hypothesis", []) if l.strip()]
    if len(hyp) != 1 or not hyp[0].startswith("We believe"):
        err(f"{where} › Hypothesis: one line starting 'We believe'")
    elif len(hyp[0]) > MAX["hypothesis"]:
        err(f"{where} › Hypothesis: {len(hyp[0])} chars; keep it to one line (≤{MAX['hypothesis']})")
    why = [l.strip() for l in secs.get("2. Why", []) if l.strip()]
    if len(why) != 1:
        err(f"{where} › Why: one line")
    elif len(why[0]) > MAX["why"]:
        err(f"{where} › Why: {len(why[0])} chars; keep it to one line (≤{MAX['why']})")
    ev = [t for t in tables_in(secs.get("3. Evidence", []))]
    if len(ev) != 1 or ev[0][0] != EVIDENCE_COLS or not 3 <= len(ev[0][1]) <= 6:
        err(f"{where} › Evidence: one table {EVIDENCE_COLS} with 3–6 rows (aim for 5–6)")
    else:
        for r in ev[0][1]:
            if len(r) == 3 and len(r[1]) > MAX["metrics"]:
                err(f"{where} › Evidence {r[0]}: metrics over {MAX['metrics']} chars; numbers only")
            if len(r) == 3 and len(r[2]) > MAX["takeaway"]:
                err(f"{where} › Evidence {r[0]}: takeaway over {MAX['takeaway']} chars; one short sentence")
    plan = field_table(f"{where} › Plan", secs.get("5. Plan", []), PLAN_ROWS)
    field_table(f"{where} › Success", secs.get("6. Success", []), SUCCESS_ROWS)
    mode = (plan.get("Mode", "").split("·")[0]).strip()
    if mode not in DETAIL and mode != "Statics":
        err(f"{where} › Plan: Mode must start with Statics, Video, Trybe creators or Motion, got '{mode}'")
    if unit and mode and MODE_UNITS.get(unit) != mode:
        err(f"{where}: volume line says '{unit}' but Plan Mode is '{mode}'")
    cb = secs.get("4. Creative briefs", [])
    sd = [l for l in cb if l.startswith("**Shared direction:**")]
    if not sd:
        err(f"{where} › Creative briefs: '**Shared direction:**' line missing")
    elif len(sd[0]) > MAX["shared"]:
        err(f"{where} › Creative briefs: shared direction is {len(sd[0])} chars; keep it ≤{MAX['shared']}")
    cols = VIDEO_BRIEF_COLS if mode in DETAIL else BRIEF_COLS
    main = [t for t in tables_in(preamble(cb, "##### ")) if t[0] == cols]
    hooks = {}
    if len(main) != 1:
        err(f"{where} › Creative briefs: needs one table with columns {cols}")
        ids = []
    else:
        rows = main[0][1]
        ids = [r[0] for r in rows]
        for i in ids:
            if not ID_RE.match(i):
                err(f"{where} › Creative briefs: ID '{i}' must look like A1, B2…")
        if len(set(ids)) != len(ids):
            err(f"{where} › Creative briefs: duplicate IDs")
        if total is not None and len(ids) != total:
            err(f"{where} › Creative briefs: {len(ids)} rows but the volume line says {total} ads")
        for r in rows:
            if len(r) != len(cols):
                err(f"{where} › {r[0]}: needs {len(cols)} cells")
                continue
            for c, name in zip(r, cols):
                if not c:
                    err(f"{where} › {r[0]}: '{name}' is empty")
            chars_check(f"{where} › {r[0]}", r[2].split(" · ")[0], 40, "Meta headline")
            if " · " not in r[2]:
                err(f"{where} › {r[0]}: 'Ad headline · CTA' must be '[headline] ([N] chars) · [CTA]'")
            if not re.search(r"\]\(https?://[^)]+\)", r[5]):
                err(f"{where} › {r[0]}: 'Lever · reference' needs at least one real markdown link")
            legend_check(f"{where} › {r[0]}", r[5])
            chars_check(f"{where} › {r[0]}", r[6], 400, "Ad copy")
            if mode not in DETAIL:
                if not r[4].startswith("**"):
                    err(f"{where} › {r[0]}: 'Image copy' must start with the bold headline")
            else:
                hooks[r[0]] = r[4]
                if " / " in r[4]:
                    err(f"{where} › {r[0]}: 'On-screen hook' is one line, not a headline / subline / offer stack")
                n_words = len(norm(r[4]).split())
                if n_words > HOOK_WORDS[mode]:
                    err(f"{where} › {r[0]}: 'On-screen hook' is {n_words} words; keep it to {HOOK_WORDS[mode]} or fewer")
    details = blocks(cb, "##### ")
    if mode in DETAIL:
        want = ([TRYBE_SHARED] if mode == "Trybe creators" else []) + [f"{i} · {DETAIL[mode]}" for i in ids]
        if [d[0] for d in details] != want:
            err(f"{where} › Creative briefs: {mode} needs detail blocks {want}, got {[d[0] for d in details]}")
        seen = {}
        for name, body in details:
            if name == TRYBE_SHARED:
                shared = field_table(f"{where} › {name}", body, TRYBE_SHARED_ROWS)
                m = re.search(r"(\d+)\s+videos?\b", shared.get("Creators · deliverables", ""))
                if not m:
                    err(f"{where} › {name}: 'Creators · deliverables' must say '[N] videos (one per ad)'")
                elif ids and int(m.group(1)) != len(ids):
                    err(f"{where} › {name}: {m.group(1)} videos but the table has {len(ids)} ads; one video per ad (hook takes are spares)")
                continue
            ad = name.split(" · ")[0]
            hook = hooks.get(ad)
            opening = None
            if mode == "Video":
                tabs = [t for t in tables_in(body) if t[0] == VIDEO_COLS]
                if len(tabs) != 1 or [r[0] for r in tabs[0][1]] != VIDEO_ROWS:
                    err(f"{where} › {name}: needs one table {VIDEO_COLS} with rows {VIDEO_ROWS}")
                else:
                    opening, label = (tabs[0][1][0] + ["", "", "", ""])[3], "Hook 1's text overlay"
            elif mode == "Trybe creators":
                fields = field_table(f"{where} › {name}", body, TRYBE_ROWS)
                opening, label = first_hook(fields.get("Hooks to film", "")), "the first hook to film"
            elif mode == "Motion":
                tabs = [t for t in tables_in(body) if t[0] == MOTION_COLS]
                if len(tabs) != 1 or len(tabs[0][1]) < 3:
                    err(f"{where} › {name}: needs one table {MOTION_COLS} with at least 3 frames")
                else:
                    opening, label = (tabs[0][1][0] + ["", "", ""])[2], "frame 1's on-screen text"
            if hook is not None and opening is not None and norm(opening) != norm(hook):
                err(f"{where} › {name}: {label} must be the row's On-screen hook, word for word ('{hook}')")
            key = norm(" ".join(body))
            if key and key in seen:
                err(f"{where} › {name}: same as {seen[key]}; write each ad's block for its own angle")
            seen.setdefault(key, name)
    elif details:
        err(f"{where} › Creative briefs: Statics have no detail blocks")
    qa(f"{where} › QA checklists", secs.get("7. QA checklists", []))
    return t


def main(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    text = "\n".join(lines)
    h1 = [l for l in lines if l.startswith("# ")]
    if len(h1) != 1 or " · Creative test plan · " not in h1[0]:
        err("Title must be one line: '# [Brand] · Creative test plan · [Short plan name]'")
    top = blocks(lines, "## ")
    if [t[0] for t in top] != TOP:
        err(f"## sections must be exactly {TOP}, got {[t[0] for t in top]}")
    d = dict(top)
    tests = blocks(d.get("Creative tests", []), "### ")
    if not tests:
        err("No '### Test 1 · …' found under '## Creative tests'")
    tl = d.get("TL;DR overview", [])
    if not [l for l in tl if l.strip() and not l.strip().startswith("- ")]:
        err("TL;DR overview: needs a 1–2 sentence summary before the bullets")
    tb = bullets(tl)
    for n in range(1, len(tests) + 1):
        if not any(b.startswith(f"**Test {n} · ") for b in tb):
            err(f"TL;DR overview: needs a bullet starting '**Test {n} · …:**'")
    bg = d.get("Brand guidelines for creatives", [])
    labels = [re.match(r"^\*\*(.+?):\*\*", b).group(1) if re.match(r"^\*\*(.+?):\*\*", b) else b[:20] for b in bullets(bg)]
    if labels != BRAND_BULLETS:
        err(f"Brand guidelines: exactly {len(BRAND_BULLETS)} visual bullets labelled {BRAND_BULLETS}, got {labels}")
    expected_t = None
    for n, (title, body) in enumerate(tests, 1):
        t = check_test(title, body, n, expected_t)
        expected_t = (t + 1) if t is not None else None
    for b in re.findall(r"\[[^\]\n]*\](?!\()", text):
        if b in ("[ ]", "[x]", "[X]", "[Exact line from video: to transcribe]", "[original VO]"):
            continue
        err(f"Unfilled placeholder: {b}")
    if errors:
        print(f"{len(errors)} problem(s):")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1])
