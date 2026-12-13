#!/usr/bin/env python3
"""Crops photographs from tools/pool/ into the site's image slots.

Each pairing below was made by looking at the photograph, not by guessing from
its filename. Slots with no entry keep their placeholder.

    python3 tools/fetch_pool.py && python3 tools/assign_photos.py
"""
import json
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
POOL = ROOT / "tools" / "pool"
OUT = ROOT / "assets" / "img" / "photos"
MANIFEST = ROOT / "tools" / "photos.json"

# Slots NOT listed here hold photography supplied by the project owner. Leaving
# them out is what stops this script from overwriting it on the next run.
#   maker-01.jpg — painting studio, supplied 2026-12-13
#
# slot file  ->  unsplash photo id in the pool
MAP = {
    # makers — people at work
    "maker-02.jpg": "1504328345606-18bbc8c9d7d1",   # welding, sparks
    "maker-03.jpg": "1581092160562-40aa08e78837",   # drafting at a bench
    "maker-04.jpg": "1611652022419-a9419f74343d",   # wearing her own necklace
    "maker-05.jpg": "1621905251189-08b45d6a269e",   # wiring an enclosure
    "maker-06.jpg": "1556740738-b6a63e27c4df",   # minding a counter

    # institutes — places on a campus
    "inst-design.jpg": "1523240795612-9a054b0db644",
    "inst-engineering.jpg": "1581091226825-a6a2a5aee158",
    "inst-computing.jpg": "1522202176988-66273c2fd55f",
    "inst-management.jpg": "1427504494785-3a9ca7044f45",
    "inst-finearts.jpg": "1530124566582-a618bc2615dc",
    "inst-film.jpg": "1441986300917-64674bd600d8",
    "inst-architecture.jpg": "1524995997946-a1c2e315a42f",
    "inst-foodtech.jpg": "1587248720327-8eb72564be1e",
    "inst-manet.jpg": "1541339907198-e08756dedf3f",

    # categories
    "cat-bakes.jpg": "1551024601-bec78aea704b",
    "cat-ceramics.jpg": "1610701596007-11502861dcfa",
    "cat-prints.jpg": "1513364776144-60967b0f800f",
    "cat-apparel.jpg": "1489987707025-afc232f7ea0f",
    "cat-innovation.jpg": "1452860606245-08befc0ff44b",
    "cat-plants.jpg": "1416879595882-3373a0480b5b",
    "cat-stationery.jpg": "1455390582262-044cdead277a",
    "cat-jewellery.jpg": "1515562141207-7a88fb7ce338",

    # products
    "prod-brownies.jpg": "1606313564200-e75d5e30476c",
    "prod-truffles.jpg": "1481391319762-47dff72954d9",
    "prod-sourdough.jpg": "1509440159596-0249088772ff",
    "prod-cookies.jpg": "1558961363-fa8fdf82db35",
    "prod-succulent.jpg": "1485955900006-10f4d324d411",
    "prod-cacti.jpg": "1459156212016-c812468e2115",
    "prod-bracelet.jpg": "1602173574767-37ac01994b2a",
    "prod-ring.jpg": "1603561591411-07134e71a2a9",
    "prod-notebook.jpg": "1517842645767-c639042777db",
    "prod-overcoat.jpg": "1529720317453-c8da503f2051",
    "prod-tray.jpg": "1595246140625-573b715d11dc",
    "prod-bundle.jpg": "1555529669-e69e7aa0ba9a",

    # souvenirs
    "souv-tee.jpg": "1521572163474-6864f9cf17ab",
    "souv-sweat.jpg": "1556905055-8f358a7a47b2",
    "souv-kit.jpg": "1544441893-675973e31985",
    "souv-pack.jpg": "1553062407-98eeb64c6a62",
    "souv-apron.jpg": "1452860606245-08befc0ff44b",
    "souv-print.jpg": "1541339907198-e08756dedf3f",

    # editorial panels
    "panel-clearout.jpg": "1445205170230-053b83016050",
    "panel-pickup.jpg": "1534452203293-494d7ddbf7e0",
}

SIZES = {
    "portrait": (800, 1000),
    "landscape": (900, 600),
    "square": (700, 700),
    "wide": (1200, 800),
}

# which shape each slot prefix takes
def shape_for(name):
    if name.startswith(("maker-", "prod-")):
        return "portrait"
    if name.startswith("inst-"):
        return "landscape"
    if name.startswith("panel-"):
        return "wide"
    return "square"


def cover(im, size):
    """Centre-crop to the target ratio, then resize. Faces and objects in these
    photographs sit centrally, so a centre crop is safe."""
    tw, th = size
    sw, sh = im.size
    scale = max(tw / sw, th / sh)
    nw, nh = int(round(sw * scale)), int(round(sh * scale))
    im = im.resize((nw, nh), Image.LANCZOS)
    left, top = (nw - tw) // 2, (nh - th) // 2
    return im.crop((left, top, left + tw, top + th))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    done = missing = 0
    for slot, pid in MAP.items():
        src = POOL / f"{pid}.jpg"
        if not src.exists():
            print("  pool miss:", slot, pid)
            missing += 1
            continue
        with Image.open(src) as im:
            im = im.convert("RGB")
            cover(im, SIZES[shape_for(slot)]).save(OUT / slot, "JPEG", quality=82, optimize=True)
        done += 1

    # keep the manifest honest about which slots now hold real photography
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for s in data["slots"]:
        s["source"] = f"unsplash:{MAP[s['file']]}" if s["file"] in MAP else "placeholder"
    MANIFEST.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"assigned {done} photographs, {missing} missing from pool")


if __name__ == "__main__":
    main()
