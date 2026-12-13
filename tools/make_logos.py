#!/usr/bin/env python3
"""Prepares the three supplied logos for the site.

The two badge logos arrive as JPEGs on solid backgrounds, so they are masked to
a clean anti-aliased circle. The MIT ADT lockup arrives as a white-background
PNG, so only the white *outside* the artwork is cleared — the white inside the
dome and the lettering is left alone.

    python3 tools/make_logos.py
"""
import pathlib
from collections import deque

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "logo-src"
OUT = ROOT / "assets" / "img" / "logos"

SS = 4  # supersample factor for a smooth circular edge


def circular(src, out, size=320):
    """Mask a centred badge to a circle and write a transparent PNG."""
    im = Image.open(src).convert("RGB")
    side = min(im.size)
    left = (im.width - side) // 2
    top = (im.height - side) // 2
    im = im.crop((left, top, left + side, top + side)).resize((size, size), Image.LANCZOS)

    big = Image.new("L", (size * SS, size * SS), 0)
    from PIL import ImageDraw

    ImageDraw.Draw(big).ellipse((0, 0, size * SS - 1, size * SS - 1), fill=255)
    mask = big.resize((size, size), Image.LANCZOS)

    out_im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out_im.paste(im, (0, 0), mask)
    out_im.save(out, "PNG", optimize=True)
    return out_im.size


def clear_outer_white(src, out, height=200, tol=18):
    """Flood-fill the white surrounding the artwork to transparent, from the
    border inwards, so interior white is preserved."""
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    px = im.load()

    def whiteish(p):
        return p[0] > 255 - tol and p[1] > 255 - tol and p[2] > 255 - tol

    seen = [[False] * h for _ in range(w)]
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if whiteish(px[x, y]) and not seen[x][y]:
                seen[x][y] = True
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if whiteish(px[x, y]) and not seen[x][y]:
                seen[x][y] = True
                q.append((x, y))

    while q:
        x, y = q.popleft()
        px[x, y] = (255, 255, 255, 0)
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < h and not seen[nx][ny] and whiteish(px[nx, ny]):
                seen[nx][ny] = True
                q.append((nx, ny))

    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    scale = height / im.height
    im = im.resize((max(1, round(im.width * scale)), height), Image.LANCZOS)
    im.save(out, "PNG", optimize=True)
    return im.size


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    print("vishwakart.png", circular(SRC / "vishwakart.jpg", OUT / "vishwakart.png"))
    print("crpf.png      ", circular(SRC / "crpf.jpg", OUT / "crpf.png"))
    print("mitadt.png    ", clear_outer_white(SRC / "mitadt.png", OUT / "mitadt.png"))


if __name__ == "__main__":
    main()
