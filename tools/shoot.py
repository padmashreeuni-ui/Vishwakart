#!/usr/bin/env python3
"""Screenshot pages of the local build for visual review."""
import sys, os, pathlib, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "shots"
OUT.mkdir(exist_ok=True)

# serve over http so fonts and CORS behave like a real host
Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(("127.0.0.1", 0), Handler)
PORT = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()

pages = sys.argv[1:] or ["index.html"]
width = int(os.environ.get("W", 1440))
full = os.environ.get("FULL", "1") == "1"

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": width, "height": 1000}, device_scale_factor=1)
    errors = []
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    for name in pages:
        pg.goto(f"http://127.0.0.1:{PORT}/{name}", wait_until="networkidle")
        pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-in'))")
        # full-page capture drops lazily-loaded images, so force them all eager
        pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>{i.loading='eager';i.src=i.src;})")
        pg.evaluate("document.querySelectorAll('.marquee__track').forEach(e=>e.style.animation='none')")
        # walk the page so lazy images actually load before the capture
        pg.evaluate("""async () => {
            const step = window.innerHeight * 0.8;
            for (let y = 0; y < document.body.scrollHeight; y += step) {
                window.scrollTo(0, y);
                await new Promise(r => setTimeout(r, 90));
            }
            window.scrollTo(0, 0);
        }""")
        pg.wait_for_load_state("networkidle")
        try:
            pg.wait_for_function(
                "() => Array.from(document.images).every(i => i.complete && i.naturalWidth > 0)",
                timeout=12000,
            )
        except Exception:
            print("  note: some images still pending at capture")
        pg.wait_for_timeout(900)
        pg.wait_for_timeout(400)
        stem = name.replace(".html", "")
        pg.screenshot(path=str(OUT / f"{stem}-{width}.png"), full_page=full)
        print(f"shot {stem} @{width}")
    if errors:
        print("CONSOLE ERRORS:")
        for e in errors[:15]:
            print(" -", e)
    else:
        print("no console errors")
    b.close()
