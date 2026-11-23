"""Group a brand's Meta statics by unique picture.

Input: the saved result of Kommerce `meta_get` (view performance, level ad, time lifetime,
include [creative, tags], filter min_spend 25, limit 200). When the result is too large, the tool
saves it to a file: pass that path.

Usage: python3 group_meta_statics.py <meta_get_result.json> [out.json]

Output: one row per unique picture, biggest spend first:
  {key, url, host, names, ads, spend, orders, roas, angle, persona, thumbnail_only}
Videos (rows with a video_id) are left out and counted.
"""
import json
import re
import sys
from collections import OrderedDict


def load_rows(path):
    raw = json.load(open(path))
    if isinstance(raw, list):  # MCP result saved as [{type, text}, ...]
        texts = [r.get("text", "") for r in raw if isinstance(r, dict)]
        data = next(json.loads(t) for t in texts if t.strip().startswith("{"))
    else:
        data = raw
    return data["rows"]


def main(src, dst="statics.json"):
    groups, videos = OrderedDict(), 0
    for r in load_rows(src):
        c = r.get("creative") or {}
        if c.get("video_id"):
            videos += 1
            continue
        url = c.get("media_url")
        if not url:
            continue
        key = re.sub(r"\?.*", "", url).split("/")[-1]
        tags = r.get("tags") or {}
        g = groups.setdefault(key, {
            "key": key, "url": url, "host": re.match(r"https://([^/]+)/", url).group(1),
            "names": [], "ads": 0, "spend": 0.0, "orders": 0, "revenue": 0.0,
            "angle": (tags.get("angle") or {}).get("value"),
            "persona": (tags.get("persona") or {}).get("value"),
            "thumbnail_only": "p64x64" in url,
        })
        spend = r.get("spend") or 0
        g["names"].append(r.get("name", ""))
        g["ads"] += 1
        g["spend"] += spend
        g["orders"] += r.get("purchases") or 0
        g["revenue"] += (r.get("roas") or 0) * spend
    rows = []
    for g in groups.values():
        g["roas"] = round(g["revenue"] / g["spend"], 2) if g["spend"] else 0
        g["spend"] = round(g["spend"], 2)
        del g["revenue"]
        rows.append(g)
    rows.sort(key=lambda g: -g["spend"])
    json.dump(rows, open(dst, "w"), indent=1)
    print(f"{len(rows)} unique statics, {videos} video ads left out -> {dst}")


if __name__ == "__main__":
    main(*sys.argv[1:])
