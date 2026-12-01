#!/usr/bin/env python3
"""Look up copywriting references from the copy library without reading any source PDFs.

The library lives in references/copy-library/ as JSONL files:
  principles.jsonl  derived, actionable rules (cite as CL-<id>)
  headlines.jsonl   proven headlines with the reason they worked
  ads.jsonl         one record per legendary ad (structure, offer, devices)
  teachings.jsonl   raw rules from the copywriters' own essays (cite as CL-T-...)

Examples:
  find_copy_refs.py principles --slot headline --awareness problem-aware --limit 5
  find_copy_refs.py headlines --device "who-else" --limit 5
  find_copy_refs.py ads --q "free examination coupon" --limit 3
  find_copy_refs.py principles --q "specific numbers proof" --copywriter "Victor Schwab"
  find_copy_refs.py get CL-schwab-012

Filters are exact-match on controlled fields (an item whose field is "any" always matches);
--q ranks by word overlap with the text fields. Output is compact JSON lines, so only the
handful of matching records ever enters context.
"""
import argparse
import json
import re
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent.parent / "references" / "copy-library"
FILES = {"principles": "principles.jsonl", "headlines": "headlines.jsonl", "ads": "ads.jsonl",
         "teachings": "teachings.jsonl"}
TEXT_FIELDS = ["principle", "framework", "modern_use", "rule", "section", "headline", "why", "lead", "offer", "product",
               "product_category", "body_structure", "devices", "tags", "notable_lines"]
DROP_ON_OUTPUT = {"rubric"}  # pass --rubric to include grading criteria


def load(kind):
    path = LIB / FILES[kind]
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]


def words(s):
    return set(re.findall(r"[a-z0-9$%]+", s.lower()))


def text_of(item):
    parts = []
    for f in TEXT_FIELDS:
        v = item.get(f)
        parts.append(" ".join(v) if isinstance(v, list) else str(v or ""))
    return " ".join(parts)


def matches(item, field, want):
    if not want:
        return True
    have = item.get(field)
    if have is None:
        return False
    have = have if isinstance(have, list) else [have]
    have = [str(h).lower() for h in have]
    return "any" in have or any(w.lower() in have for w in want)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=list(FILES) + ["get"])
    ap.add_argument("id", nargs="?", help="with 'get': the record id")
    ap.add_argument("--slot", nargs="*", help="headline subhead lead body offer cta proof layout length")
    ap.add_argument("--awareness", nargs="*", help="unaware problem-aware solution-aware product-aware most-aware")
    ap.add_argument("--medium", nargs="*", help="static_image ad_text video landing_page")
    ap.add_argument("--appeal", nargs="*")
    ap.add_argument("--device", nargs="*", help="technique label, e.g. how-to, who-else, specific-number")
    ap.add_argument("--copywriter", nargs="*")
    ap.add_argument("--q", default="", help="free-text query, ranked by word overlap")
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--rubric", action="store_true", help="include rubric criteria")
    a = ap.parse_args()

    if a.kind == "get":
        for k in FILES:
            for it in load(k):
                if it.get("id") == a.id:
                    print(json.dumps(it, ensure_ascii=False))
                    return 0
        print(f"not found: {a.id}", file=sys.stderr)
        return 1

    items = load(a.kind)
    items = [it for it in items
             if matches(it, "slot", a.slot) and matches(it, "awareness", a.awareness)
             and matches(it, "medium", a.medium) and matches(it, "appeal", a.appeal)
             and matches(it, "devices", a.device) and matches(it, "copywriter", a.copywriter)]
    if a.q:
        q = words(a.q)
        scored = [(len(q & words(text_of(it))), it) for it in items]
        items = [it for s, it in sorted(scored, key=lambda x: -x[0]) if s > 0]
    for it in items[: a.limit]:
        out = {k: v for k, v in it.items() if a.rubric or k not in DROP_ON_OUTPUT}
        print(json.dumps(out, ensure_ascii=False))
    if not items:
        print("no matches; loosen a filter", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
