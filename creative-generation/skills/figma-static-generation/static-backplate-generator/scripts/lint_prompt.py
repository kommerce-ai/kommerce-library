#!/usr/bin/env python3
"""Lint a compiled backplate prompt before any money is spent.

Checks:
  errors   - missing or out-of-order lines; negatives outside the Lettering line;
             sizes written as numbers; "plain/empty" copy zones; brand bans
  warnings - backfire words that often go wrong; a warm grade in the colour line;
             items that tend to carry logos; skin damage; prompts over the word budget

Usage:
  lint_prompt.py prompt.txt [--ban WORD ...] [--ban-file bans.txt] [--json-out lint.json] [--max-words 280]

Exit code 1 when there are errors, so a run can stop before generating.
"""
import argparse
import json
import re
import sys

OPENER_RE = re.compile(r"^for cinematic", re.I)
IMAGE_RE = re.compile(r"^image \d+:", re.I)
COPY_RE = re.compile(r"^(above|below|to the left of|to the right of) the [^:]{1,40}:", re.I)
ORDER = ["opener", "image", "product", "scene", "copy_zone", "match", "colour", "lettering", "frame"]

NEGATIVE_RE = re.compile(r"\b(no|not|never|without|avoid|don't|do not|none|nothing|exclude|free of)\b", re.I)
SIZE_RE = re.compile(r"\b\d+(\.\d+)?\s?(mm|cm|millimet\w*|centimet\w*|inch\w*|in\b|\")", re.I)
FRACTION_SIZE_RE = re.compile(r"\b(half|twice|double|a third of|two-thirds of) (its|the) (size|diameter|width)\b", re.I)
EMPTY_RE = re.compile(r"\b(plain|empty|blank|negative space|copy space|text space|text area|headline|space for text)\b", re.I)

WARN_WORDS = [
    (r"\bhalo\b", "“halo” made glows bloom across the product; say the glow stays within a few millimetres."),
    (r"\btranslucent\b", "“translucent” rendered glassy with the insides showing; describe the finish (“solid, milky frosted”)."),
    (r"\b(tab|tabs|notch|notches|grip|grips|slot|slots)\b", "part names get drawn literally; describe the shape instead."),
    (r"\b(laptop|macbook|steering wheel|work jacket|canvas jacket|sneakers|smartphone screen)\b",
     "this item tends to carry a brand mark; use an unbranded alternative or keep it out of frame."),
    (r"\b(cut|cuts|nick|scar|scratch|scratches|wound|bruise)\b", "skin damage renders as fresh injuries; leave it out."),
    (r"\bsquare(s)?\b", "check the product language (YES Cacao breaks into pieces, not squares)."),
]
WARM_GRADE_RE = re.compile(r"\b(warm grade|orange|teal|golden grade|amber grade|warm highlights|cinematic grade)\b", re.I)


def classify(line):
    s = line.strip()
    low = s.lower()
    if OPENER_RE.match(s):
        return "opener"
    if IMAGE_RE.match(s):
        return "image"
    if low.startswith("the product:"):
        return "product"
    if low.startswith("scene:"):
        return "scene"
    if COPY_RE.match(s):
        return "copy_zone"
    if low.startswith("match:"):
        return "match"
    if low.startswith("colour:") or low.startswith("color:"):
        return "colour"
    if low.startswith("lettering:"):
        return "lettering"
    if low.startswith("frame:"):
        return "frame"
    return "other"


def lint(text, bans, max_words):
    errors, warnings = [], []
    lines = [l for l in text.splitlines() if l.strip()]
    kinds = [classify(l) for l in lines]

    # structure
    seen = [k for k in kinds if k != "other"]
    for need in ORDER:
        if need not in seen:
            errors.append({"rule": "structure", "line": None, "msg": f"missing the {need.replace('_', ' ')} line"})
    order_idx = [ORDER.index(k) for k in seen]
    if order_idx != sorted(order_idx):
        errors.append({"rule": "structure", "line": None, "msg": "lines are out of order; expected " + " → ".join(ORDER)})
    for i, k in enumerate(kinds):
        if k == "other":
            warnings.append({"rule": "structure", "line": i + 1, "msg": "line has no recognised label: " + lines[i][:60]})

    for i, (line, kind) in enumerate(zip(lines, kinds), start=1):
        style_label = kind == "image" and "style reference" in line.lower()
        # negatives
        if kind != "lettering" and not style_label:
            for m in NEGATIVE_RE.finditer(line):
                errors.append({"rule": "negative", "line": i,
                               "msg": f"“{m.group(0)}” outside the Lettering line: omit the thing, or name what is there instead"})
        # numeric sizes (percentages in the Frame line are fine)
        for m in SIZE_RE.finditer(line):
            errors.append({"rule": "size_number", "line": i,
                           "msg": f"size as a number (“{m.group(0)}”) is ignored by the model; use framing and a known object"})
        for m in FRACTION_SIZE_RE.finditer(line):
            errors.append({"rule": "size_number", "line": i, "msg": f"relative size (“{m.group(0)}”) doesn't hold; reframe instead"})
        # empty / copy-purpose words
        if kind != "lettering":
            for m in EMPTY_RE.finditer(line):
                errors.append({"rule": "empty_zone", "line": i,
                               "msg": f"“{m.group(0)}” draws flat panels or text; describe real, quiet content"})
        # brand bans
        for ban in bans:
            if ban and re.search(r"\b" + re.escape(ban) + r"\b", line, re.I) and kind != "lettering":
                errors.append({"rule": "brand_ban", "line": i, "msg": f"“{ban}” is on this brand's ban list"})
        # warnings
        if kind != "lettering":
            for pattern, msg in WARN_WORDS:
                for word in dict.fromkeys(m.group(0).lower() for m in re.finditer(pattern, line, re.I)):
                    warnings.append({"rule": "backfire", "line": i, "msg": f"“{word}”: {msg}"})
        if kind == "colour" and WARM_GRADE_RE.search(line):
            warnings.append({"rule": "warm_grade", "line": i,
                             "msg": "a warm grade stacked on warm light gave yellow casts; let the light source carry warmth"})

    words = len(text.split())
    if words > max_words:
        warnings.append({"rule": "word_budget", "line": None, "msg": f"{words} words; most good prompts land at 150–260, keep under {max_words}"})
    image_lines = kinds.count("image")
    if image_lines > 3:
        warnings.append({"rule": "references", "line": None,
                         "msg": f"{image_lines} reference images; each extra one can leak features into the product"})
    return {"ok": not errors, "words": words, "errors": errors, "warnings": warnings}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("prompt")
    ap.add_argument("--ban", action="append", default=[], help="a word or phrase this brand never wants (repeatable)")
    ap.add_argument("--ban-file", help="file with one banned word or phrase per line")
    ap.add_argument("--json-out")
    ap.add_argument("--max-words", type=int, default=280)
    args = ap.parse_args()

    with open(args.prompt, encoding="utf-8") as f:
        text = f.read()
    bans = list(args.ban)
    if args.ban_file:
        with open(args.ban_file, encoding="utf-8") as f:
            bans += [l.strip() for l in f if l.strip() and not l.startswith("#")]
    report = lint(text, bans, args.max_words)
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

    status = "OK" if report["ok"] else "ERRORS"
    print(f"{status}: {report['words']} words, {len(report['errors'])} errors, {len(report['warnings'])} warnings")
    for e in report["errors"]:
        print(f"  error   line {e['line'] or '-'}: {e['msg']}")
    for w in report["warnings"]:
        print(f"  warning line {w['line'] or '-'}: {w['msg']}")
    sys.exit(0 if report["ok"] else 1)


if __name__ == "__main__":
    main()
