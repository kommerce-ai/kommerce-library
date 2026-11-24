#!/usr/bin/env python3
"""Measure a backplate against its layout map. Indicative numbers for the self-review.

Reports:
  copy_zone   luma spread, edge detail, and whether dark or light text reaches 4.5:1 across it
  colour_cast red minus blue on near-neutral pixels (warm/yellow when clearly positive)
  salience    the three strongest cells (brightness x local contrast) as frame fractions,
              checked against the product band and the clear strip (the blur test, roughly)
  crop_4x5    a centre crop of a vertical plate, for looking at
  product     band check and size estimate, when --product-box (and an anchor) are given

Works with Pillow if installed; otherwise uses macOS `sips` to make a small BMP and reads it
in pure Python.

Usage:
  measure_plate.py plate.jpg --layout plate.json [--out r1.measure.json]
      [--product-box x,y,w,h] [--anchor-box x,y,w,h --anchor-mm 125 --target-mm 25]
      [--no-crop]
Boxes are in pixels of the original image. Size uses widths (same axis for both boxes).
"""
import argparse
import json
import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile

try:
    from PIL import Image  # optional
except Exception:  # pragma: no cover
    Image = None

SMALL = 360
DARK = (0x1E, 0x1E, 0x1E)
LIGHT = (0xFF, 0xFF, 0xFF)


# ---------- image loading ----------

def image_size(path):
    if Image:
        with Image.open(path) as im:
            return im.size
    out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True).stdout
    w = int(out.split("pixelWidth:")[1].split()[0])
    h = int(out.split("pixelHeight:")[1].split()[0])
    return w, h


def read_bmp(path):
    with open(path, "rb") as f:
        data = f.read()
    if data[:2] != b"BM":
        raise ValueError("not a BMP")
    offset = struct.unpack_from("<I", data, 10)[0]
    width, height = struct.unpack_from("<ii", data, 18)
    bpp = struct.unpack_from("<H", data, 28)[0]
    if bpp not in (24, 32):
        raise ValueError(f"unsupported BMP depth {bpp}")
    top_down = height < 0
    height = abs(height)
    step = bpp // 8
    row = ((width * bpp + 31) // 32) * 4
    px = []
    for y in range(height):
        src_y = y if top_down else height - 1 - y
        base = offset + src_y * row
        line = []
        for x in range(width):
            i = base + x * step
            b, g, r = data[i], data[i + 1], data[i + 2]
            line.append((r, g, b))
        px.append(line)
    return width, height, px


def load_small(path):
    if Image:
        with Image.open(path) as im:
            im = im.convert("RGB")
            im.thumbnail((SMALL, SMALL))
            w, h = im.size
            flat = list(im.getdata())
            return w, h, [flat[y * w:(y + 1) * w] for y in range(h)]
    if not shutil.which("sips"):
        sys.exit("Need Pillow (pip install pillow) or macOS sips to read images.")
    tmp = tempfile.mkdtemp()
    bmp = os.path.join(tmp, "small.bmp")
    subprocess.run(["sips", "-Z", str(SMALL), "-s", "format", "bmp", path, "--out", bmp],
                   check=True, capture_output=True)
    try:
        return read_bmp(bmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- colour maths ----------

def luma(p):
    r, g, b = p
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def rel_lum(p):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = p
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(l1, l2):
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def stdev(vals):
    if not vals:
        return 0.0
    m = sum(vals) / len(vals)
    return math.sqrt(sum((v - m) ** 2 for v in vals) / len(vals))


# ---------- measurements ----------

def region(w, h, layout):
    side = layout.get("copy_zone_side", "above")
    cz = layout.get("copy_zone") or [0.13, 0.35]
    if side in ("above", "below"):
        return 0, int(cz[0] * h), w, int(cz[1] * h)
    # side zones: the half of the frame, over the copy zone's height range
    x0, x1 = (0, w // 2) if side == "left" else (w // 2, w)
    return x0, int(cz[0] * h), x1, int(cz[1] * h)


def copy_zone(px, w, h, layout):
    x0, y0, x1, y1 = region(w, h, layout)
    vals, edges = [], []
    for y in range(y0, max(y0 + 1, y1)):
        for x in range(x0, x1):
            l = luma(px[y][x])
            vals.append(l)
            if x + 1 < x1 and y + 1 < y1:
                edges.append(abs(l - luma(px[y][x + 1])) + abs(l - luma(px[y + 1][x])))
    cell = 8
    cells = []
    for cy in range(y0, y1, cell):
        for cx in range(x0, x1, cell):
            block = [px[y][x] for y in range(cy, min(cy + cell, y1)) for x in range(cx, min(cx + cell, x1))]
            if block:
                cells.append(sum(rel_lum(p) for p in block) / len(block))
    ld, ll = rel_lum(DARK), rel_lum(LIGHT)
    dark_share = sum(1 for c in cells if contrast(c, ld) >= 4.5) / max(1, len(cells))
    light_share = sum(1 for c in cells if contrast(c, ll) >= 4.5) / max(1, len(cells))
    sd, em = stdev(vals), (sum(edges) / len(edges) if edges else 0)
    text_ok = max(dark_share, light_share) >= 0.95
    # A smooth light falloff raises the tone spread without hurting the copy, so calm is
    # judged on fine detail plus whether one text colour works across the zone.
    calm = "calm" if em < 6 and text_ok else ("busy" if em > 10 or max(dark_share, light_share) < 0.8 else "borderline")
    best = "dark" if dark_share >= light_share else "light"
    return {
        "box_frac": [round(x0 / w, 3), round(y0 / h, 3), round(x1 / w, 3), round(y1 / h, 3)],
        "luma_mean": round(sum(vals) / max(1, len(vals)), 1),
        "luma_stdev": round(sd, 1),
        "edge_mean": round(em, 1),
        "reading": calm,
        "text": {"dark_4_5_share": round(dark_share, 3), "light_4_5_share": round(light_share, 3),
                 "best": best, "passes": max(dark_share, light_share) >= 0.95},
    }


def colour_cast(px):
    diffs = []
    for line in px:
        for (r, g, b) in line:
            mx, mn = max(r, g, b), min(r, g, b)
            l = 0.2126 * r + 0.7152 * g + 0.0722 * b
            if mx and (mx - mn) / mx < 0.12 and 40 < l < 230:
                diffs.append(r - b)
    if not diffs:
        return {"r_minus_b": None, "reading": "no near-neutral pixels", "neutral_pixels": 0}
    m = sum(diffs) / len(diffs)
    reading = "warm/yellow" if m > 12 else ("cool/blue" if m < -12 else "neutral")
    return {"r_minus_b": round(m, 1), "reading": reading, "neutral_pixels": len(diffs)}


def salience(px, w, h, layout):
    cols = 9
    rows = max(6, round(cols * h / w))
    cw, ch = w / cols, h / rows
    means, sds = {}, {}
    for r in range(rows):
        for c in range(cols):
            vals = [luma(px[y][x]) for y in range(int(r * ch), int((r + 1) * ch)) for x in range(int(c * cw), int((c + 1) * cw))]
            means[(r, c)] = sum(vals) / max(1, len(vals))
            sds[(r, c)] = stdev(vals)
    scores = []
    for (r, c), m in means.items():
        nb = [means[(r + dr, c + dc)] for dr in (-1, 0, 1) for dc in (-1, 0, 1)
              if (dr or dc) and (r + dr, c + dc) in means]
        local = abs(m - sum(nb) / len(nb)) if nb else 0
        scores.append(((m / 255) * (sds[(r, c)] + local), r, c))
    scores.sort(reverse=True)
    band = layout.get("product_band") or [0.42, 0.64]
    clear = layout.get("clear_below", 0.65)
    top = []
    for s, r, c in scores[:3]:
        cx, cy = (c + 0.5) / cols, (r + 0.5) / rows
        top.append({"x": round(cx, 2), "y": round(cy, 2), "score": round(s, 1),
                    "in_product_band": band[0] - 0.03 <= cy <= band[1] + 0.03, "in_clear_strip": cy > clear + 0.03})
    return {"grid": [cols, rows], "top_cells": top,
            "first_in_product_band": bool(top and top[0]["in_product_band"]),
            "any_in_clear_strip": any(t["in_clear_strip"] for t in top)}


def crop_4x5(path, w, h):
    target_h = round(w * 5 / 4)
    if h <= target_h:
        return None
    stem, ext = os.path.splitext(path)
    out = f"{stem}_4x5{ext}"
    if Image:
        top = (h - target_h) // 2
        with Image.open(path) as im:
            im.crop((0, top, w, top + target_h)).save(out, quality=92)
    else:
        subprocess.run(["sips", "-c", str(target_h), str(w), path, "--out", out], check=True, capture_output=True)
    return out


def parse_box(s):
    x, y, w, h = (float(v) for v in s.split(","))
    return x, y, w, h


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("image")
    ap.add_argument("--layout", required=True, help="plate.json (uses its layout) or a layout JSON")
    ap.add_argument("--out")
    ap.add_argument("--product-box")
    ap.add_argument("--anchor-box")
    ap.add_argument("--anchor-mm", type=float)
    ap.add_argument("--target-mm", type=float)
    ap.add_argument("--no-crop", action="store_true")
    args = ap.parse_args()

    with open(args.layout, encoding="utf-8") as f:
        cfg = json.load(f)
    layout = cfg.get("layout", cfg)
    W, H = image_size(args.image)
    w, h, px = load_small(args.image)

    report = {
        "image": os.path.abspath(args.image),
        "size_px": [W, H],
        "copy_zone": copy_zone(px, w, h, layout),
        "colour_cast": colour_cast(px),
        "salience": salience(px, w, h, layout),
        "thresholds_note": "first-guess thresholds; tune as plates are reviewed",
    }
    if not args.no_crop and H > W:
        report["crop_4x5"] = crop_4x5(args.image, W, H)

    if args.product_box:
        px_, py_, pw_, ph_ = parse_box(args.product_box)
        band = layout.get("product_band") or [0.42, 0.64]
        top, bottom = py_ / H, (py_ + ph_) / H
        product = {"top_frac": round(top, 3), "bottom_frac": round(bottom, 3), "width_frac": round(pw_ / W, 3),
                   "in_band": band[0] - 0.02 <= top and bottom <= band[1] + 0.02}
        crop_top, crop_bottom = (H - W * 5 / 4) / 2 / H, 1 - (H - W * 5 / 4) / 2 / H
        if H > W * 5 / 4:
            product["inside_4x5_crop"] = top >= crop_top and bottom <= crop_bottom
        if args.anchor_box and args.anchor_mm:
            ax, ay, aw, ah = parse_box(args.anchor_box)
            est = pw_ / aw * args.anchor_mm
            product["size_estimate_mm"] = round(est, 1)
            if args.target_mm:
                ratio = est / args.target_mm
                product["size_ratio"] = round(ratio, 2)
                product["size_pass"] = 0.8 <= ratio <= 1.2
        report["product"] = product

    text = json.dumps(report, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
