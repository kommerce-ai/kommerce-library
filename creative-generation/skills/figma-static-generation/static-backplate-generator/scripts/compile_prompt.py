#!/usr/bin/env python3
"""Compile the nine-line backplate prompt from a plate card and a product lock.

The prompt is never typed by hand: a note at the pick edits a card, and this script
rebuilds the prompt from the cards, so every later run inherits the change.

Usage:
  compile_prompt.py plate.json product_lock.json [--out prompt.txt] [--previous old_prompt.txt]

Writes prompt.txt (default: next to plate.json), refs.json (the ordered reference
images, resolved to absolute paths) and kommerce.json (the arguments for Kommerce's
creative_generate in direct mode: the prompt and the references' hosted URLs in the same
order, so "Image 1" in the prompt is reference_urls[0]). With --previous, prints a line diff against the
older prompt so the change can be shown before anything is generated.
"""
import argparse
import difflib
import json
import os
import sys

DEFAULT_OPENER = "For cinematic high-quality product photo shoot."
DEFAULT_COLOUR = ("Colour: daylight-balanced, neutral true-to-life white balance, "
                  "natural saturation, clean editorial colour.")
STYLE_LABEL = ("style reference only: take its {take}. "
               "Use none of its objects, people or layout.")
SIDE_WORD = {"above": "Above", "below": "Below", "left": "To the left of", "right": "To the right of"}


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def sentence(s):
    s = (s or "").strip()
    if not s:
        return ""
    return s if s[-1] in ".!?" else s + "."


def join_items(items):
    items = [i for i in items if i]
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]


def pct(x):
    return f"{round(float(x) * 100)}%"


def run_root(plate_path):
    # plates/<id>/plate.json -> run root is two levels up from the plate folder.
    plate_dir = os.path.dirname(os.path.abspath(plate_path))
    return os.path.dirname(os.path.dirname(plate_dir))


def resolve(path, root):
    if not path:
        return path
    path = os.path.expanduser(path)
    return path if os.path.isabs(path) else os.path.normpath(os.path.join(root, path))


def compile_prompt(plate, lock, root):
    brief = plate.get("brief", {})
    direction = plate.get("direction", {}) or {}
    scene = plate.get("scene", {})
    layout = plate.get("layout", {})
    noun = lock.get("noun", "product")
    lines, refs, problems = [], [], []
    urls = []

    # 1 Opener
    lines.append(direction.get("opener") or DEFAULT_OPENER)

    # 2 Reference labels
    product_refs = lock.get("references", [])
    if not product_refs:
        problems.append("product_lock has no references: the prompt will run text-only.")
    for ref in product_refs:
        refs.append(resolve(ref.get("image"), root))
        urls.append(ref.get("url"))
        lines.append(f"Image {len(refs)}: {ref.get('label', 'the product reference').rstrip('.')}.")
    style = direction.get("style_reference")
    if style and style.get("image"):
        refs.append(resolve(style["image"], root))
        urls.append(style.get("url"))
        lines.append(f"Image {len(refs)}: " + STYLE_LABEL.format(take=style.get("take", "light, colour and texture")))

    # 3 Product truth
    truth = " ".join(sentence(x) for x in [lock.get("truth", "")] + list(lock.get("label_lines", [])) if x)
    if not truth:
        problems.append("product_lock.truth is empty.")
    lines.append(f"The product: {truth}")

    # 4 Scene
    props = join_items([p.get("item", "") for p in scene.get("props", [])])
    scene_line = f"Scene: {scene.get('subject', '').strip()}"
    if scene.get("setting"):
        scene_line += f", {scene['setting'].strip()}"
    if props:
        scene_line += f" beside {props}"
    scene_line = sentence(scene_line)
    if scene.get("light"):
        scene_line += " " + sentence(scene["light"])
    lines.append(scene_line)

    # 5 Copy zone content
    side = SIDE_WORD.get(layout.get("copy_zone_side", "above"), "Above")
    if scene.get("copy_zone_content"):
        lines.append(f"{side} the {noun}: {sentence(scene['copy_zone_content'])}")
    else:
        problems.append("scene.copy_zone_content is empty: describe the real, quiet content there.")

    # 6 Match
    keep = join_items(lock.get("keep", []))
    count = int(brief.get("count", 1) or 1)
    match = f"Match: copy the {noun} exactly from Image 1"
    match += f": {keep}." if keep else "."
    match += f" Only this one {noun}." if count == 1 else f" Exactly {count} {noun}s, each true to the reference."
    lines.append(match)

    # 7 Colour
    colour = direction.get("colour_line") or DEFAULT_COLOUR
    if not colour.lower().startswith("colour:"):
        colour = "Colour: " + colour
    lines.append(sentence(colour))

    # 8 Lettering
    lettering = (f"Lettering: only the printing already on the {noun}. "
                 "The rest of the photo carries no words, labels or logos.")
    if scene.get("lettering_extra"):
        lettering += " " + sentence(scene["lettering_extra"])
    lines.append(lettering)

    # 9 Frame
    aspect = layout.get("aspect", "9:16")
    a, b = (float(x) for x in layout.get("product_band", [0.42, 0.64]))
    orient = "vertical" if aspect in ("9:16", "4:5", "2:3", "3:4") else ("square" if aspect == "1:1" else "horizontal")
    frame = f"Frame: {orient} {aspect} photograph. The {noun} sits between {pct(a)} and {pct(b)} of the frame height"
    if layout.get("product_width"):
        frame += f", about {pct(layout['product_width'])} of the frame width"
    frame += "."
    cz = layout.get("copy_zone")
    if cz and layout.get("copy_zone_side", "above") == "above":
        frame += f" The top {pct(cz[1])} is calm, softly lit background."
    elif cz and layout.get("copy_zone_side") in ("left", "right"):
        frame += f" The {layout['copy_zone_side']} side is calm, softly lit background."
    clear = float(layout.get("clear_below", max(b, 0.65)))
    surface = scene.get("surface_below") or "the same surface, softly out of focus"
    frame += f" The bottom {pct(1 - max(clear, b))} is {surface.rstrip('.')}."
    scale = scene.get("scale_phrase") or (lock.get("size") or {}).get("scale_phrase")
    if scale:
        frame += f" Scale: {sentence(scale)}"
    lines.append(frame)

    for i, u in enumerate(urls, 1):
        if not u:
            problems.append(f"Image {i} has no url: Kommerce can't see it. Add its hosted url to the card "
                            "(Kommerce product image, store CDN or the creative's url).")
    return "\n".join(lines) + "\n", refs, urls, problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plate")
    ap.add_argument("lock")
    ap.add_argument("--out", help="prompt path (default: prompt.txt beside plate.json)")
    ap.add_argument("--previous", help="older prompt to diff against")
    ap.add_argument("--root", help="run folder for relative image paths (default: two levels above the plate folder)")
    args = ap.parse_args()

    plate, lock = load(args.plate), load(args.lock)
    if plate.get("product") and lock.get("slug") and plate["product"] != lock["slug"]:
        print(f"warning: plate.product={plate['product']} but lock.slug={lock['slug']}", file=sys.stderr)
    root = os.path.abspath(os.path.expanduser(args.root)) if args.root else run_root(args.plate)
    prompt, refs, urls, problems = compile_prompt(plate, lock, root)

    out = args.out or os.path.join(os.path.dirname(os.path.abspath(args.plate)), "prompt.txt")
    previous_text = None
    if args.previous and os.path.exists(args.previous):
        with open(args.previous, encoding="utf-8") as f:
            previous_text = f.read()
    with open(out, "w", encoding="utf-8") as f:
        f.write(prompt)
    refs_path = os.path.join(os.path.dirname(out), "refs.json")
    with open(refs_path, "w", encoding="utf-8") as f:
        json.dump(refs, f, indent=2)

    layout = plate.get("layout", {}) or {}
    has_label = bool(lock.get("label_lines"))
    call = {
        "mode": "direct",
        "model": "fal-ai/nano-banana-pro/edit",
        "resolution": "4K" if has_label else "2K",
        "aspect_ratio": layout.get("aspect") or (plate.get("brief", {}).get("formats") or ["4:5"])[0],
        "count": 1,
        "prompt": prompt.strip(),
        "reference_urls": [u for u in urls if u],
    }
    kommerce_path = os.path.join(os.path.dirname(out), "kommerce.json")
    with open(kommerce_path, "w", encoding="utf-8") as f:
        json.dump(call, f, indent=2)

    missing = [r for r in refs if r and not os.path.exists(r)]
    print(f"wrote {out} ({len(prompt.split())} words), {refs_path} ({len(refs)} images) "
          f"and {kommerce_path} ({len(call['reference_urls'])} urls, {call['resolution']} {call['aspect_ratio']})")
    for p in problems:
        print("problem: " + p)
    for m in missing:
        print("missing image: " + m)
    if previous_text is not None:
        diff = difflib.unified_diff(previous_text.splitlines(), prompt.splitlines(),
                                    fromfile="before", tofile="after", lineterm="", n=0)
        body = [d for d in diff if not d.startswith(("---", "+++", "@@"))]
        print("\nchanged lines:" if body else "\nno line changed.")
        for d in body:
            print(d)


if __name__ == "__main__":
    main()
