#!/usr/bin/env python3
"""Writes an exact-size typographic placeholder for every slot in photos.json
that does not yet have a real photograph.

These are deliberately plain: a flat tone, the slot name, the pixel size and a
crop mark. They are meant to read as an unfilled slot in a layout, never as
artwork. Drop a real .jpg over any of them, keeping the filename, and rerun —
existing photographs are left alone.

    python3 tools/make_placeholders.py          # fill empty slots
    python3 tools/make_placeholders.py --force  # redo every slot
"""
import json
import os
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img" / "photos"
MANIFEST = ROOT / "tools" / "photos.json"

INK = (10, 10, 10)
RED = (232, 56, 13)

# a quiet, desaturated rotation so a page of slots still has rhythm
TONES = [
    (237, 234, 228), (228, 233, 229), (229, 231, 236),
    (240, 231, 226), (234, 231, 239), (240, 236, 223),
]

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def load_font(size, bold=False):
    path = FONT_DIRS[1] if bold else FONT_DIRS[0]
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def tracked(draw, xy, text, font, fill, tracking=2):
    """Draw text with manual letter-spacing — PIL has no tracking."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


def tracked_width(draw, text, font, tracking=2):
    return sum(draw.textlength(c, font=font) for c in text) + tracking * (len(text) - 1)


def build(slot, sizes, force=False):
    w, h = sizes[slot["size"]]
    dest = OUT / slot["file"]

    if dest.exists() and not force:
        # leave real photography in place
        try:
            with Image.open(dest) as im:
                if im.info.get("Comment") != b"vishwakart-placeholder":
                    return "kept"
        except Exception:
            return "kept"

    tone = TONES[sum(ord(c) for c in slot["file"]) % len(TONES)]
    im = Image.new("RGB", (w, h), tone)
    d = ImageDraw.Draw(im)

    pad = max(18, int(w * 0.045))
    arm = max(10, int(w * 0.028))

    # corner crop marks
    for cx, cy, dx, dy in (
        (pad, pad, 1, 1), (w - pad, pad, -1, 1),
        (pad, h - pad, 1, -1), (w - pad, h - pad, -1, -1),
    ):
        d.line([(cx, cy), (cx + arm * dx, cy)], fill=INK, width=2)
        d.line([(cx, cy), (cx, cy + arm * dy)], fill=INK, width=2)

    label = slot["file"].rsplit(".", 1)[0].replace("-", " ").upper()
    dims = f"{w} x {h}"

    f_label = load_font(max(13, int(w * 0.030)), bold=True)
    f_dims = load_font(max(11, int(w * 0.021)))
    f_brief = load_font(max(10, int(w * 0.019)))

    tr = max(1, int(w * 0.004))
    lw = tracked_width(d, label, f_label, tr)
    bbox = d.textbbox((0, 0), label, font=f_label)
    lh = bbox[3] - bbox[1]

    cy = h // 2 - lh
    tracked(d, ((w - lw) / 2, cy), label, f_label, INK, tr)

    dw = tracked_width(d, dims, f_dims, tr)
    tracked(d, ((w - dw) / 2, cy + lh + max(12, int(h * 0.022))), dims, f_dims, (120, 116, 110), tr)

    # the photo brief, wrapped, so the slot documents itself
    brief = slot["search"].upper()
    words, lines, cur = brief.split(), [], ""
    limit = max(16, int(w / (f_brief.size * 0.72)))
    for word in words:
        trial = (cur + " " + word).strip()
        if len(trial) <= limit:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)

    by = h - pad - arm - len(lines) * (f_brief.size + 5)
    for line in lines[:3]:
        bw = tracked_width(d, line, f_brief, tr)
        tracked(d, ((w - bw) / 2, by), line, f_brief, (150, 146, 140), tr)
        by += f_brief.size + 5

    # a single accent tick, so the brand colour is present even unfilled
    d.rectangle([pad, h - pad - 4, pad + 22, h - pad], fill=RED)

    im.save(dest, "JPEG", quality=86, comment=b"vishwakart-placeholder")
    return "wrote"


def main():
    force = "--force" in sys.argv
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    tally = {"wrote": 0, "kept": 0}
    for slot in data["slots"]:
        tally[build(slot, data["sizes"], force)] += 1
    print(f"placeholders written: {tally['wrote']}   real photos kept: {tally['kept']}")
    print(f"→ {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
