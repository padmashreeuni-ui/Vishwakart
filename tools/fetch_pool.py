#!/usr/bin/env python3
"""Downloads a pool of candidate Unsplash photos into tools/pool/ so they can be
inspected as a contact sheet before any of them is assigned to a slot.

Nothing here is wired into the site. Assignment happens in assign_photos.py once
the images have actually been looked at.
"""
import concurrent.futures as cf
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
POOL = ROOT / "tools" / "pool"
POOL.mkdir(parents=True, exist_ok=True)

BASE = "https://images.unsplash.com/photo-"
PARAMS = "?w=900&q=70&fm=jpg&fit=max"

CANDIDATES = [
    # ceramics / pottery
    "1578662996442-48f60103fc96", "1493106641515-6b5631de4bb9",
    "1565193298357-c5b46b0cdeba", "1610701596007-11502861dcfa",
    "1565799588402-1ee7b0d9d2e5", "1604882737274-5f0e1b1b0e34",
    # baking / food
    "1558961363-fa8fdf82db35", "1606313564200-e75d5e30476c",
    "1481391319762-47dff72954d9", "1509440159596-0249088772ff",
    "1587248720327-8eb72564be1e", "1551024601-bec78aea704b",
    # printmaking / paper / zines
    "1513364776144-60967b0f800f", "1452860606245-08befc0ff44b",
    "1455390582262-044cdead277a", "1524995997946-a1c2e315a42f",
    "1519681393784-d120267933ba", "1517842645767-c639042777db",
    # workshop / making / tools
    "1581091226825-a6a2a5aee158", "1504328345606-18bbc8c9d7d1",
    "1530124566582-a618bc2615dc", "1621905251189-08b45d6a269e",
    "1565041557827-d28a81a3d0d2", "1595246140625-573b715d11dc",
    # studio / students / labs
    "1522202176988-66273c2fd55f", "1523240795612-9a054b0db644",
    "1427504494785-3a9ca7044f45", "1498243691581-b145c3f54a5a",
    "1581092160562-40aa08e78837", "1541339907198-e08756dedf3f",
    # plants / terrarium
    "1485955900006-10f4d324d411", "1459156212016-c812468e2115",
    "1416879595882-3373a0480b5b", "1470058869958-2a77ade41c02",
    # apparel / thrift / textiles
    "1489987707025-afc232f7ea0f", "1445205170230-053b83016050",
    "1441986300917-64674bd600d8", "1529720317453-c8da503f2051",
    # jewellery / small objects
    "1515562141207-7a88fb7ce338", "1611652022419-a9419f74343d",
    "1602173574767-37ac01994b2a", "1603561591411-07134e71a2a9",
    # candles / home objects
    "1602874801006-e26c4c5b5e6a", "1608181831718-c9ffd8728e5a",
    # merch / blanks
    "1556905055-8f358a7a47b2", "1521572163474-6864f9cf17ab",
    "1553062407-98eeb64c6a62", "1544441893-675973e31985",
    # counters / pickup / market
    "1556740738-b6a63e27c4df", "1534452203293-494d7ddbf7e0",
    "1567401893414-76b7b1e5a7a5", "1555529669-e69e7aa0ba9a",
]


def fetch(pid):
    out = POOL / f"{pid}.jpg"
    if out.exists() and out.stat().st_size > 4000:
        return pid, "cached"
    r = subprocess.run(
        ["curl", "-sL", "--max-time", "25", "-o", str(out), f"{BASE}{pid}{PARAMS}"],
        capture_output=True,
    )
    if r.returncode != 0 or not out.exists() or out.stat().st_size < 4000:
        if out.exists():
            out.unlink()
        return pid, "failed"
    return pid, "ok"


def main():
    ok = failed = cached = 0
    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        for pid, status in ex.map(fetch, CANDIDATES):
            if status == "ok":
                ok += 1
            elif status == "cached":
                cached += 1
            else:
                failed += 1
                print("  failed:", pid)
    print(f"downloaded {ok}, cached {cached}, failed {failed} → {POOL.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
