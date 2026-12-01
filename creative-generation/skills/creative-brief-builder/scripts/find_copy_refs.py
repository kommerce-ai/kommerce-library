#!/usr/bin/env python3
"""Look up copywriting references from the copy library. Never open the .jsonl files directly:
this script returns only the few records that fit, so the library can grow without filling
context.

Library (references/copy-library/):
  principles.jsonl  distilled, actionable rules (cite as CL-<writer>-NNN)
  headlines.jsonl   proven headlines with the reason they worked (CL-H-...)
  ads.jsonl         one record per legendary ad: structure, offer, devices (CL-A-...)
  teachings.jsonl   rules from the copywriters' own essays (CL-T-...)

How ranking works:
  1. Tag filters (--slot --awareness --medium --appeal --device --copywriter) drop records
     that don't fit. A record tagged "any" passes but scores lower than an exact match.
  2. Score = tag fit + BM25 text relevance of --q (query words expanded with copy synonyms,
     e.g. guarantee -> risk-reversal, money-back) + small quality bonus (evidence links,
     legibility).
  3. Variety: first at most --per-writer results per copywriter (default 1; 0 = no cap),
     then filled up to --limit from the rest.
  4. Top --limit results print as JSON lines, each with a "_why" explaining the match.

Examples:
  find_copy_refs.py principles --slot headline --awareness problem-aware --limit 3
  find_copy_refs.py headlines --device negative-warning --q "mistake embarrass" --limit 5
  find_copy_refs.py ads --q "free trial coupon guarantee" --limit 2
  find_copy_refs.py get CL-schwab-017
  find_copy_refs.py stats
"""
import argparse
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

LIB = Path(__file__).resolve().parent.parent / "references" / "copy-library"
FILES = {"principles": "principles.jsonl", "headlines": "headlines.jsonl",
         "ads": "ads.jsonl", "teachings": "teachings.jsonl"}
TEXT_FIELDS = ["framework", "principle", "modern_use", "rule", "section", "headline", "why",
               "lead", "offer", "cta", "product", "product_category", "body_structure",
               "devices", "proof_elements", "notable_lines", "appeal"]
TAG_FIELDS = {"slot": "slot", "awareness": "awareness", "medium": "medium",
              "appeal": "appeal", "device": "devices", "copywriter": "copywriter"}
HIDE = {"rubric"}
STOP = set("a an and the of to in for on with is are be it its this that as or by at from your you "
           "how what why who".split())

# Copy-craft synonyms: any word in a group expands to the whole group.
SYNONYMS = [
    "guarantee money-back refund risk-free risk-reversal trial free-examination no-risk",
    "testimonial testimonials review reviews social-proof endorsement quoted-testimonial",
    "proof evidence credibility believability demonstration survey-proof",
    "specific specificity number numbers exact figures specific-number",
    "free gift premium free-book free-booklet free-gift-premium",
    "urgency deadline now limited scarcity today",
    "curiosity secret mystery hidden discover open-loop",
    "fear warning mistake mistakes loss avoid negative negative-warning loss-avoidance",
    "story narrative case-study anecdote first-person testimonial-first-person",
    "offer deal price discount bargain price-bargain",
    "news new announcing launch discovery",
    "headline headlines hook hooks",
    "subhead subheads subheading subline",
    "coupon cta call-to-action order respond",
    "benefit benefits advantage result results self-interest",
    "authority expert quoted-authority celebrity credentials",
    "question questions question-lead",
]
SYN = {}
for g in SYNONYMS:
    words = g.split()
    for w in words:
        SYN.setdefault(w, set()).update(words)


def tokens(s):
    return [t for t in re.findall(r"[a-z0-9$%]+(?:-[a-z0-9]+)*", s.lower()) if t not in STOP]


def expand(qwords):
    out = set()
    for w in qwords:
        out.add(w)
        out |= SYN.get(w, set())
        for part in w.split("-"):  # hyphenated tags also match their parts
            if part not in STOP:
                out.add(part)
    return out


def text_of(item):
    parts = []
    for f in TEXT_FIELDS:
        v = item.get(f)
        parts.append(" ".join(map(str, v)) if isinstance(v, list) else str(v or ""))
    return " ".join(parts)


def load(kind):
    p = LIB / FILES[kind]
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.exists() else []


def as_list(v):
    return [str(x).lower() for x in (v if isinstance(v, list) else [v])] if v is not None else []


def tag_fit(item, want):
    """Return (passes, score, reasons)."""
    score, why = 0.0, []
    for arg, field in TAG_FIELDS.items():
        req = want.get(arg)
        if not req:
            continue
        have = as_list(item.get(field))
        req = [r.lower() for r in req]
        hit = [r for r in req if r in have]
        if hit:
            score += 2.0
            why.append(f"{arg}={','.join(hit)}")
        elif "any" in have or (field == "slot" and not have):
            score += 0.5
            why.append(f"{arg}=any")
        else:
            return False, 0.0, []
    return True, score, why


class BM25:
    def __init__(self, docs, k1=1.4, b=0.75):
        self.docs = [Counter(d) for d in docs]
        self.len = [len(d) for d in docs]
        self.avg = (sum(self.len) / len(self.len)) if self.len else 1
        df = Counter(t for d in self.docs for t in d)
        n = len(docs)
        self.idf = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}
        self.k1, self.b = k1, b

    def score(self, i, q):
        d, s, hits = self.docs[i], 0.0, []
        for t in q:
            f = d.get(t, 0)
            if f:
                s += self.idf[t] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.len[i] / self.avg))
                hits.append(t)
        return s, hits


def search(kind, a):
    items = load(kind)
    want = {k: getattr(a, k) for k in TAG_FIELDS}
    cand = []
    for it in items:
        ok, ts, why = tag_fit(it, want)
        if ok:
            cand.append([it, ts, why])
    if not cand:
        return []
    if a.q:
        q = expand(tokens(a.q))
        bm = BM25([tokens(text_of(c[0])) for c in cand])
        scored = []
        for i, c in enumerate(cand):
            s, hits = bm.score(i, q)
            if s > 0:
                c[1] += s
                c[2].append("q:" + ",".join(sorted(set(hits))[:6]))
                scored.append(c)
        cand = scored
    for c in cand:  # quality
        it = c[0]
        if it.get("evidence"):
            c[1] += min(len(it["evidence"]), 6) * 0.05
        if it.get("legible") is False:
            c[1] -= 1.0
    cand.sort(key=lambda c: (-c[1], c[0].get("id", "")))
    # Spread across copywriters first (at most per_writer each), then fill up to the limit.
    picked, per = [], defaultdict(int)
    for c in cand:
        w = c[0].get("copywriter", "")
        if a.per_writer and per[w] >= a.per_writer:
            continue
        per[w] += 1
        picked.append(c)
        if len(picked) >= a.limit:
            break
    if len(picked) < a.limit:
        picked += [c for c in cand if c not in picked][: a.limit - len(picked)]
        picked.sort(key=lambda c: (-c[1], c[0].get("id", "")))
    out = []
    for it, s, why in picked:
        rec = {k: v for k, v in it.items() if a.rubric or k not in HIDE}
        rec["_why"] = f"score {s:.2f}: " + ("; ".join(why) or "no filters")
        out.append(rec)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=list(FILES) + ["get", "stats"])
    ap.add_argument("id", nargs="?", help="with 'get': the record id")
    ap.add_argument("--slot", nargs="*", help="headline subhead lead body proof offer cta layout length")
    ap.add_argument("--awareness", nargs="*", help="unaware problem-aware solution-aware product-aware most-aware")
    ap.add_argument("--medium", nargs="*", help="static_image ad_text video landing_page")
    ap.add_argument("--appeal", nargs="*", help="self-interest news curiosity fear social status offer")
    ap.add_argument("--device", nargs="*", help="technique tag, e.g. specific-number negative-warning")
    ap.add_argument("--copywriter", nargs="*", help='e.g. "Victor Schwab"')
    ap.add_argument("--q", default="", help="free text; ranked with BM25 plus copy synonyms")
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--per-writer", type=int, default=1, help="max results per copywriter; 0 = no cap")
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
    if a.kind == "stats":
        for k in FILES:
            rows = load(k)
            print(k, len(rows), dict(Counter(r.get("copywriter") for r in rows)))
        return 0

    res = search(a.kind, a)
    for r in res:
        print(json.dumps(r, ensure_ascii=False))
    if not res:
        print("no matches; loosen a filter or the query", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
