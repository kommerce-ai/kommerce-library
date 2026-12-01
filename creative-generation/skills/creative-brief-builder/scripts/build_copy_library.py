#!/usr/bin/env python3
"""Validate one or more extracted collections and merge them into references/copy-library/.

Each collection directory holds the four record files produced by extraction (see
references/copy-library/README.md § Adding a collection):
  principles.jsonl  headlines.jsonl  ads.jsonl  teachings.jsonl  (any may be empty)
plus source.json describing the PDF.

Usage:
  build_copy_library.py <collection dir> [<collection dir> ...]   validate + merge
  build_copy_library.py --dry <collection dir> ...                validate the merge, write nothing
  build_copy_library.py --check                                   validate the library as is

Merging replaces every existing record of that collection's copywriter, so re-running a
collection updates it in place. Nothing is written if any check fails.
"""
import json
import re
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent.parent / "references" / "copy-library"
KINDS = ["principles", "headlines", "ads", "teachings"]
SLOTS = {"headline", "subhead", "lead", "body", "proof", "offer", "cta", "layout", "length", "any"}
AWARE = {"unaware", "problem-aware", "solution-aware", "product-aware", "most-aware", "any"}
MEDIA = {"static_image", "ad_text", "video", "landing_page", "any"}
APPEALS = {"self-interest", "news", "curiosity", "fear", "social", "status", "offer"}
PREFIX = {"principles": "CL-", "headlines": "CL-H-", "ads": "CL-A-", "teachings": "CL-T-"}
LIMITS = {"short_quote": 120, "cta": 120, "lead": 300, "headline": 350}  # verbatim caps
TAG = re.compile(r"^[a-z0-9$]+(-[a-z0-9$]+)*$")


def read(path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]


def lst(v):
    return v if isinstance(v, list) else [v]


def check(kind, r, errs):
    rid = r.get("id", "?")
    e = lambda m: errs.append(f"{kind} {rid}: {m}")
    if not str(rid).startswith(PREFIX[kind]) or (kind == "principles" and rid[3:5] in ("H-", "A-", "T-")):
        e(f"id must start with {PREFIX[kind]}")
    if not r.get("copywriter"):
        e("copywriter missing")
    if not isinstance(r.get("source"), dict) or not r["source"].get("drive_file_id"):
        e("source.drive_file_id missing")
    for s in lst(r.get("slot", [])):
        if s not in SLOTS:
            e(f"slot '{s}' not in {sorted(SLOTS)}")
    for s in lst(r.get("awareness", "any")):
        if s not in AWARE:
            e(f"awareness '{s}' not allowed")
    for s in lst(r.get("medium", "any")):
        if s not in MEDIA:
            e(f"medium '{s}' not allowed")
    for s in lst(r.get("appeal", [])):
        if s not in APPEALS:
            e(f"appeal '{s}' not in {sorted(APPEALS)}")
    for d in r.get("devices", []):
        if not TAG.match(d):
            e(f"device '{d}' must be lowercase-hyphenated")
    for f, n in LIMITS.items():
        v = r.get(f)
        if isinstance(v, str) and len(v) > n:
            e(f"{f} is {len(v)} chars; verbatim limit {n}")
    for q in r.get("notable_lines", []) or []:
        if len(q) > 120:
            e("notable_lines entry over 120 chars")
    if kind == "principles":
        for f in ("framework", "principle", "modern_use", "slot", "rubric", "evidence"):
            if not r.get(f):
                e(f"{f} missing")
        crit = (r.get("rubric") or {}).get("criteria", [])
        if not 1 <= len(crit) <= 4:
            e("rubric needs 1-4 criteria")
        elif abs(sum(c.get("weight", 0) for c in crit) - 1) > 0.02:
            e("rubric weights must sum to 1")
    if kind == "headlines" and not (r.get("headline") and r.get("why")):
        e("headline and why required")
    if kind == "ads" and not r.get("headline"):
        e("headline required")
    if kind == "teachings" and not r.get("rule"):
        e("rule required")


def validate(rows):
    errs, ids = [], set()
    for kind in KINDS:
        for r in rows[kind]:
            check(kind, r, errs)
            if r.get("id") in ids:
                errs.append(f"duplicate id {r.get('id')}")
            ids.add(r.get("id"))
    for p in rows["principles"]:
        for ev in p.get("evidence", []):
            if ev not in ids:
                errs.append(f"principles {p['id']}: evidence {ev} does not exist")
    return errs


def main(argv):
    lib = {k: read(LIB / f"{k}.jsonl") for k in KINDS}
    sources = read(LIB / "sources.jsonl")
    if argv == ["--check"]:
        errs = validate(lib)
        print("\n".join(errs) or f"OK: {sum(map(len, lib.values()))} records")
        return 1 if errs else 0
    dry = argv[:1] == ["--dry"]
    argv = argv[1:] if dry else argv
    for d in map(Path, argv):
        src = json.loads((d / "source.json").read_text())
        new = {k: read(d / f"{k}.jsonl") for k in KINDS}
        writers = {r["copywriter"] for k in KINDS for r in new[k]} | {src["copywriter"]}
        for k in KINDS:
            lib[k] = [r for r in lib[k] if r.get("copywriter") not in writers] + new[k]
        src["contents"] = {k: len(new[k]) for k in KINDS}
        sources = [s for s in sources if s.get("copywriter") not in writers] + [src]
    errs = validate(lib)
    if errs:
        print(f"{len(errs)} problems; nothing written:\n" + "\n".join(errs[:60]))
        return 1
    if dry:
        print("OK (dry run, nothing written): " + ", ".join(f"{k} {len(lib[k])}" for k in KINDS))
        return 0
    for k in KINDS:
        lib[k].sort(key=lambda r: r["id"])
        (LIB / f"{k}.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in lib[k]))
    sources.sort(key=lambda s: s["copywriter"])
    (LIB / "sources.jsonl").write_text("".join(json.dumps(s, ensure_ascii=False) + "\n" for s in sources))
    print("OK: " + ", ".join(f"{k} {len(lib[k])}" for k in KINDS))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
