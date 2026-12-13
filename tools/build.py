#!/usr/bin/env python3
"""Assembles the VishwaKart pages from shared partials.

The generated .html files are committed, so the site is a plain static build
with no toolchain. This only keeps the chrome identical across pages.

    python3 tools/build.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = "assets/img/photos/"

# --------------------------------------------------------------- icons
SPRITE = """<svg style="display:none" aria-hidden="true">
  <symbol id="i-save" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M4.2 2.6h9.6v12.8L9 11.9l-4.8 3.5Z" stroke-linejoin="round"/></symbol>
  <symbol id="i-bag" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M3.6 5.6h10.8l.7 9.1a.85.85 0 0 1-.85.9H3.75a.85.85 0 0 1-.85-.9Z" stroke-linejoin="round"/><path d="M6.4 7.2V4.9a2.6 2.6 0 0 1 5.2 0v2.3" stroke-linecap="round"/></symbol>
  <symbol id="i-chev" viewBox="0 0 10 7" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M1 1.2 5 5.2l4-4"/></symbol>
  <symbol id="i-left" viewBox="0 0 16 12" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M6 1 1 6l5 5M1 6h14"/></symbol>
  <symbol id="i-right" viewBox="0 0 16 12" fill="none" stroke="currentColor" stroke-width="1.3"><path d="m10 1 5 5-5 5M15 6H1"/></symbol>
  <symbol id="i-check" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="m1.5 6.2 2.8 2.8L10.5 3"/></symbol>
  <symbol id="i-pin" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M7 12.8s4.3-4 4.3-7A4.3 4.3 0 0 0 2.7 5.8c0 3 4.3 7 4.3 7Z" stroke-linejoin="round"/><circle cx="7" cy="5.7" r="1.5"/></symbol>
  <symbol id="i-menu" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M2 5h14M2 9h14M2 13h14"/></symbol>
</svg>"""

# --------------------------------------------------------------- data
INSTITUTES = [
    ("Institute of Design", "inst-design", 47, "Studio block courtyard", True),
    ("School of Engineering", "inst-engineering", 38, "Main foyer", True),
    ("School of Computing", "inst-computing", 29, "Lab corridor", True),
    ("College of Management", "inst-management", 24, "Atrium", False),
    ("School of Fine Arts", "inst-finearts", 22, "Workshop lawn", True),
    ("School of Film &amp; Theatre", "inst-film", 18, "Black box lobby", True),
    ("School of Architecture", "inst-architecture", 16, "Model-making hall", False),
    ("School of Food Technology", "inst-foodtech", 14, "Pilot kitchen", True),
    ("MANET", "inst-manet", 10, "Quarterdeck", False),
]

MAKERS = [
    ("Aarohi Kulkarni", "Ceramicist", "Fine Arts", "maker-01"),
    ("Rohan Pawar", "Fabricator", "Engineering", "maker-02"),
    ("Arjun Mehta", "Product designer", "Design", "maker-03"),
    ("Sanya Iyer", "Jeweller", "Fine Arts", "maker-04"),
    ("Kabir Rane", "Electronics", "Computing", "maker-05"),
]

CATEGORIES = [
    ("Bakes &amp; tiffin", "cat-bakes", 64, "eat"),
    ("Ceramics", "cat-ceramics", 31, "make"),
    ("Prints &amp; art", "cat-prints", 58, "make"),
    ("Apparel &amp; thrift", "cat-apparel", 42, "make"),
    ("Student innovations", "cat-innovation", 26, "build"),
    ("Plants", "cat-plants", 19, "make"),
    ("Stationery", "cat-stationery", 27, "make"),
    ("Jewellery", "cat-jewellery", 23, "make"),
]

# name, maker, institute, price, photo, note, flag, filter-key
PRODUCTS = [
    ("Salted Brownie Slab", "Mitali Bakes", "Food Tech", "240", "prod-brownies", "Baked Mon &amp; Thu", "new", "food"),
    ("Speckled Stoneware Set", "Clay by Aarohi", "Fine Arts", "1,240", "cat-ceramics", "Four pieces", "new", "object"),
    ("Chocolate Truffle Box", "Mitali Bakes", "Food Tech", "420", "prod-truffles", "Twelve pieces", "", "food"),
    ("Flat-pack Desk Tray", "Pawar Works", "Engineering", "760", "prod-tray", "Birch ply", "innov", "build"),
    ("Gold Chain Bracelet", "Mitti Studio", "Fine Arts", "890", "prod-bracelet", "Made to order", "", "object"),
    ("Cactus Trio, Terracotta", "Green Desk", "Computing", "520", "prod-cacti", "6 left", "low", "object"),
    ("Bound Notebook &amp; Pen", "Paper Katta", "Design", "290", "prod-notebook", "120 gsm", "", "paper"),
    ("Sourdough, Weekly Loaf", "Dabba Daily", "Food Tech", "180", "prod-sourdough", "Collect Fridays", "new", "food"),
    ("Upcycled Black Overcoat", "Thrift Circle", "Architecture", "1,450", "prod-overcoat", "One of one", "", "object"),
    ("Stone-set Ring", "Mitti Studio", "Fine Arts", "1,250", "prod-ring", "Sizes 6 to 12", "", "object"),
    ("Cookie Tin, Dozen", "Mitali Bakes", "Food Tech", "320", "prod-cookies", "Three flavours", "", "food"),
    ("Desert Rose, Mint Pot", "Green Desk", "Computing", "340", "prod-succulent", "Low water", "", "object"),
]

SOUVENIRS = [
    ("Campus Tee", "souv-tee", "640"),
    ("Campus Sweatshirt", "souv-sweat", "1,450"),
    ("Daypack, Navy", "souv-pack", "1,890"),
    ("Campus Kit, Three Piece", "souv-kit", "1,100"),
]

FLAGS = {
    "new": '<span class="tag">New</span>',
    "low": '<span class="tag tag--paper">6 left</span>',
    "innov": '<span class="tag tag--accent">Innovation</span>',
}

NAV = [("catalog.html", "Shop", "shop"), ("catalog.html#institutes", "Institutes", "inst"),
       ("catalog.html#makers", "Makers", "makers"), ("souvenirs.html", "Souvenirs", "souv"),
       ("sell.html", "Sell", "sell")]


def esc(t):
    return t.replace("&amp;", "and").replace("&", "and")


# --------------------------------------------------------------- chrome
UTILITY = """<div class="utility">
  <div class="wrap utility__inner">
    <ul>
      <li>MIT ADT University · Rajbaug, Loni Kalbhor</li>
      <li>Collect on campus, no delivery fee</li>
      <li>Every maker verified by university ID</li>
    </ul>
    <ul>
      <li><a href="sell.html">Open a stall</a></li>
      <li><a href="index.html#faq">Help</a></li>
      <li>INR ₹</li>
    </ul>
  </div>
</div>"""


def header(active=""):
    links = "\n      ".join(
        '<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if k == active else "", t)
        for h, t, k in NAV)
    opts = "\n            ".join(
        '<button class="inst__opt" data-inst-opt="%s" aria-pressed="%s"><b>%s</b><span>%d</span></button>'
        % (esc(n), "false", n, c) for n, _, c, _, _ in INSTITUTES)
    return """<header class="header">
  <div class="wrap header__inner">
    <a class="lockup" href="index.html" aria-label="VishwaKart home">
      <img class="lockup__mark" src="assets/img/logos/vishwakart.png" alt="VishwaKart" width="320" height="320">
      <span class="lockup__rule" aria-hidden="true"></span>
      <span class="lockup__partners">
        <img class="lockup__crpf" src="assets/img/logos/crpf.png" alt="Crieya Research Park Foundation" width="320" height="320">
        <img class="lockup__mit" src="assets/img/logos/mitadt.png" alt="MIT ADT University, Pune" width="517" height="200">
      </span>
    </a>

    <nav class="nav" aria-label="Primary">
      %s
    </nav>

    <div class="header__tools">
      <div class="inst">
        <button class="inst__btn" data-inst-btn aria-expanded="false" aria-haspopup="true">
          <span data-inst-label>All institutes</span>
          <svg width="9" height="6" aria-hidden="true"><use href="#i-chev"/></svg>
        </button>
        <div class="inst__panel" data-inst-panel role="dialog" aria-label="Choose an institute">
          <p class="label">Shop one institute</p>
          <div class="inst__grid">
            <button class="inst__opt" data-inst-opt="All institutes" aria-pressed="true"><b>All institutes</b><span>218</span></button>
            %s
          </div>
        </div>
      </div>
      <a class="tool tool--hide" href="#search">Search</a>
      <a class="tool tool--hide" href="#saved" data-tool="saved">
        <svg width="16" height="16" aria-hidden="true"><use href="#i-save"/></svg>
        Saved <span class="tool__n" data-wish-count>0</span>
      </a>
      <a class="tool" href="#bag" data-tool="bag">
        <svg width="16" height="16" aria-hidden="true"><use href="#i-bag"/></svg>
        Bag <span class="tool__n" data-bag-count>2</span>
      </a>
      <button class="tool burger" aria-label="Menu"><svg width="18" height="18" aria-hidden="true"><use href="#i-menu"/></svg></button>
    </div>
  </div>
</header>""" % (links, opts)


FOOTER = """<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <div>
        <img src="assets/img/logos/vishwakart.png" alt="VishwaKart" width="320" height="320" style="width:56px;height:56px">
        <p class="small muted" style="margin-top:0.9rem;max-width:34ch">The campus entrepreneurship store and souvenir shop at MIT ADT University. Everything here was made by someone on this campus.</p>
        <form class="newsletter" data-demo-form="You are on the list">
          <input type="email" placeholder="Email for launch updates" aria-label="Email address" required>
          <button class="btn btn--solid" type="submit">Join</button>
        </form>
        <p class="label label--muted" style="margin-top:1.5rem">An initiative of</p>
        <div class="footer__lockup">
          <img class="lockup__crpf" src="assets/img/logos/crpf.png" alt="Crieya Research Park Foundation" width="320" height="320">
          <span class="lockup__rule" aria-hidden="true"></span>
          <img class="lockup__mit" src="assets/img/logos/mitadt.png" alt="MIT ADT University, Pune" width="517" height="200">
        </div>
      </div>

      <div>
        <h4>Shop</h4>
        <ul>
          <li><a href="catalog.html">Everything</a></li>
          <li><a href="catalog.html">Bakes &amp; tiffin</a></li>
          <li><a href="catalog.html">Ceramics</a></li>
          <li><a href="catalog.html">Prints &amp; art</a></li>
          <li><a href="catalog.html">Student innovations</a></li>
          <li><a href="souvenirs.html">Souvenir shop</a></li>
        </ul>
      </div>

      <div>
        <h4>Institutes</h4>
        <ul>
          <li><a href="catalog.html#institutes">Institute of Design</a></li>
          <li><a href="catalog.html#institutes">School of Engineering</a></li>
          <li><a href="catalog.html#institutes">School of Computing</a></li>
          <li><a href="catalog.html#institutes">College of Management</a></li>
          <li><a href="catalog.html#institutes">School of Fine Arts</a></li>
          <li><a href="catalog.html#institutes">All nine</a></li>
        </ul>
      </div>

      <div>
        <h4>Sell</h4>
        <ul>
          <li><a href="sell.html">Open a stall</a></li>
          <li><a href="sell.html#terms">Terms &amp; pricing</a></li>
          <li><a href="sell.html#how">How it works</a></li>
          <li><a href="sell.html#faq">FSSAI help</a></li>
          <li><a href="sell.html#faq">Payouts</a></li>
          <li><a href="sell.html#faq">Questions</a></li>
        </ul>
      </div>
    </div>
  </div>

  <div class="wrap footer__big" aria-hidden="true">
    <span class="footer__ghost"><span>V</span><span>I</span><span>S</span><span>H</span><span>W</span><span>A</span><span>K</span><span>A</span><span>R</span><span>T</span></span>
  </div>

  <div class="wrap">
    <div class="footer__legal">
      <p>© 2026 VishwaKart — a student initiative at MIT ADT University, Rajbaug, Loni Kalbhor, Pune</p>
      <ul>
        <li><a href="#privacy">Privacy</a></li>
        <li><a href="#terms">Terms</a></li>
        <li><a href="#accessibility">Accessibility</a></li>
        <li><a href="#contact">Contact</a></li>
      </ul>
    </div>
  </div>
</footer>"""


def page(title, desc, body, active=""):
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="assets/img/mark.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/styles.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

%s

%s

%s

<main id="main">
%s
</main>

%s

<script src="assets/js/app.js"></script>
</body>
</html>
""" % (title, desc, SPRITE, UTILITY, header(active), body, FOOTER)


# --------------------------------------------------------------- components
def card(p):
    name, maker, inst, price, photo, note, flag, cat = p
    plain = esc(name)
    flags = '\n          <div class="card__flags">%s</div>' % FLAGS[flag] if flag else ""
    return """      <article class="card" data-cat="%s">
        <div class="card__media">%s
          <button class="card__save" data-fav="%s" aria-pressed="false" aria-label="Save %s for later"><svg width="16" height="16"><use href="#i-save"/></svg></button>
          <a href="product.html" aria-label="%s"><img src="%s%s.jpg" alt="%s" loading="lazy" width="800" height="1000"></a>
          <button class="card__quick" data-add="%s">Add to bag</button>
        </div>
        <div class="card__body">
          <p class="card__maker">%s · %s</p>
          <a class="card__name" href="product.html">%s</a>
          <div class="card__row"><span class="card__price">₹%s</span><span class="card__note">%s</span></div>
        </div>
      </article>""" % (cat, flags, plain, plain, plain, P, photo, plain, plain, maker, inst, name, price, note)


def grid(items):
    return "\n".join(card(p) for p in items)


def maker_tile(m):
    name, role, inst, photo = m
    return """      <a class="maker" href="catalog.html#makers">
        <div class="maker__media">
          <span class="maker__place">%s</span>
          <img src="%s%s.jpg" alt="%s, %s" loading="lazy" width="800" height="1000">
        </div>
        <div class="maker__foot">
          <span class="maker__name">%s</span>
          <span class="maker__role">%s</span>
        </div>
      </a>""" % (inst, P, photo, name, role.lower(), name, role)


def institute_tile(i):
    name, photo, count, where, open_now = i
    status = '<b>Open now</b>' if open_now else 'Opens 4pm'
    return """      <a class="institute" href="catalog.html">
        <div class="institute__media"><img src="%s%s.jpg" alt="%s" loading="lazy" width="900" height="600"></div>
        <div>
          <div class="institute__row">
            <span class="institute__name">%s</span>
            <span class="institute__n">%d</span>
          </div>
          <p class="institute__meta">%s · %s</p>
        </div>
      </a>""" % (P, photo, esc(name), name, count, status, where)


def cat_tile(c):
    name, photo, count, key = c
    return """      <a class="cat" href="catalog.html" data-cat="%s">
        <div class="cat__media"><img src="%s%s.jpg" alt="%s" loading="lazy" width="700" height="700"></div>
        <div class="cat__foot"><span class="cat__name">%s</span><span class="cat__n">%d</span></div>
      </a>""" % (key, P, photo, esc(name), name, count)


def souvenir_tile(s):
    name, photo, price = s
    return """        <article class="card">
          <div class="card__media" style="aspect-ratio:1">
            <a href="souvenirs.html" aria-label="%s"><img src="%s%s.jpg" alt="%s" loading="lazy" width="700" height="700"></a>
            <button class="card__quick" data-add="%s">Add to bag</button>
          </div>
          <div class="card__body">
            <a class="card__name" href="souvenirs.html">%s</a>
            <div class="card__row"><span class="card__price">₹%s</span></div>
          </div>
        </article>""" % (name, P, photo, name, name, name, price)


TERMS = [
    ("One week", "Trial run, shared table", "150", False),
    ("One month", "Named stall, full listing", "450", False),
    ("One semester", "Fixed spot, storage, promotion", "1,800", True),
    ("One year", "Everything, two months free", "3,000", False),
]


def term_rows():
    return "\n        ".join(
        """<button class="term" data-choice="%s" aria-pressed="%s">
          <span><span class="term__name">%s</span><span class="term__desc">%s</span></span>
          <span class="term__price">₹%s</span>
        </button>""" % (d, "true" if f else "false", n, d, p)
        for n, d, p, f in TERMS)


# --------------------------------------------------------------- pages
def build_index():
    body = """
<section class="hero">
  <div class="wrap">
    <span class="eyebrow">MIT ADT University · Campus entrepreneurship store &amp; souvenir shop</span>
    <h1 class="mega">Made by someone<br>you <em>know</em>.</h1>
    <div class="hero__actions">
      <a class="btn btn--solid btn--lg" href="catalog.html">Shop the store</a>
      <a class="btn btn--lg" href="sell.html">Open a stall</a>
    </div>
    <p class="hero__note"><i class="live-dot" aria-hidden="true"></i> 218 makers · 7 institutes open right now</p>
  </div>
</section>

<section class="bleed" style="padding-inline:2px">
  <div class="rail rail--makers" data-rail>
%s
  </div>
  <div class="wrap" style="display:flex;justify-content:space-between;gap:1rem;padding-top:.7rem">
    <span class="label label--muted">Makers this week</span>
    <a class="arrow-link" href="catalog.html#makers">All 218 makers <span>→</span></a>
  </div>
</section>

<div class="marquee" aria-hidden="true">
  <div class="marquee__track">
    <span>Students</span><span>Teaching faculty</span><span>Research scholars</span><span>Non-teaching staff</span><span>Nine institutes</span><span>One storefront</span>
  </div>
</div>

<section class="section">
  <div class="wrap">
    <p class="statement statement-wide">VishwaKart turns what this campus makes into something it can sell. Students, research scholars, faculty and staff run their own stalls — nine institutes, one storefront, every maker a few minutes' walk from wherever you are standing.</p>
  </div>
</section>

<section class="section--tight" id="institutes">
  <div class="wrap">
    <div class="block-head">
      <div class="block-head__left"><span class="label">Shop by institute</span></div>
      <a class="arrow-link" href="catalog.html#institutes">Browse all nine <span>→</span></a>
    </div>
    <div class="institutes reveal">
%s
    </div>
  </div>
</section>

<section class="section" data-rail-group>
  <div class="wrap">
    <div class="block-head">
      <div class="block-head__left">
        <span class="label">Categories</span>
        <div class="tabs" role="tablist" data-tabs="#cat-rail">
          <button class="tab" role="tab" aria-selected="true" data-tab="all">All</button>
          <button class="tab" role="tab" aria-selected="false" data-tab="make">Handmade</button>
          <button class="tab" role="tab" aria-selected="false" data-tab="build">Built</button>
          <button class="tab" role="tab" aria-selected="false" data-tab="eat">Food</button>
        </div>
      </div>
      <div class="rail-nav">
        <button class="icon-btn" data-rail-prev aria-label="Previous"><svg width="15" height="11"><use href="#i-left"/></svg></button>
        <button class="icon-btn" data-rail-next aria-label="Next"><svg width="15" height="11"><use href="#i-right"/></svg></button>
      </div>
    </div>
    <div class="rail rail--cats" data-rail id="cat-rail">
%s
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap">
    <div class="block-head">
      <div class="block-head__left">
        <span class="label">New this week</span>
        <div class="tabs" role="tablist" data-tabs="#new-grid">
          <button class="tab" role="tab" aria-selected="true" data-tab="all">All</button>
          <button class="tab" role="tab" aria-selected="false" data-tab="food">Food</button>
          <button class="tab" role="tab" aria-selected="false" data-tab="object">Objects</button>
          <button class="tab" role="tab" aria-selected="false" data-tab="build">Innovations</button>
          <button class="tab" role="tab" aria-selected="false" data-tab="paper">Paper</button>
        </div>
      </div>
      <a class="arrow-link" href="catalog.html">All 218 products <span>→</span></a>
    </div>
    <div class="grid-products reveal" id="new-grid">
%s
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap">
    <div class="panels reveal">
      <article class="panel">
        <div class="panel__bg"><img src="%spanel-clearout.jpg" alt="" loading="lazy" width="1200" height="800"></div>
        <span class="eyebrow">This week</span>
        <h3>Final-year<br>clear-out</h3>
        <p>Graduating students are selling studio gear, drafting boards and half a wardrobe.</p>
        <a class="btn btn--invert" href="catalog.html">Browse thrift</a>
      </article>

      <article class="panel">
        <div class="panel__bg"><img src="%spanel-pickup.jpg" alt="" loading="lazy" width="1200" height="800"></div>
        <span class="eyebrow">Order ahead</span>
        <h3>Collect between<br>two lectures</h3>
        <p>Order before 11am and pick up from your own institute's counter the same afternoon.</p>
        <a class="btn btn--invert" href="catalog.html">How pickup works</a>
      </article>

      <article class="panel panel--flat">
        <span class="eyebrow" style="color:rgba(255,255,255,.75)">For makers</span>
        <h3>A stall for<br>one week</h3>
        <p style="color:rgba(255,255,255,.88)">Test an idea without committing a semester. Pick a week, get a table, keep what you earn.</p>
        <a class="btn btn--invert" href="sell.html">See the terms</a>
      </article>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="souvenir reveal">
      <div class="souvenir__intro">
        <div>
          <span class="eyebrow">Souvenir shop</span>
          <h2 style="margin-block:1rem .9rem">Something to<br>take with you.</h2>
          <p>Official university merchandise, produced on campus and sold alongside everything else. Convocation, alumni visits, or a gift for the people at home.</p>
        </div>
        <a class="btn btn--invert" href="souvenirs.html">All souvenirs</a>
      </div>
      <div class="souvenir__items">
%s
      </div>
    </div>
  </div>
</section>

<section class="section section--ink" id="sell">
  <div class="wrap">
    <div class="terms">
      <div>
        <span class="eyebrow">Sell with us</span>
        <h2 style="color:#fff;margin-block:1.1rem 1.2rem;font-size:var(--fs-display)">You decide how<br>long you <em>stay</em>.</h2>
        <p style="color:rgba(255,255,255,.72);max-width:42ch;font-size:var(--fs-sm)">Most campus stores ask for a full academic year. We don't. Take a table for a week to test one product, a semester to build regulars, or a year to run it properly — and change your mind at any renewal.</p>
        <div style="display:flex;gap:2px;margin-top:2rem;flex-wrap:wrap">
          <a class="btn btn--accent" href="sell.html">Apply for a stall</a>
          <a class="btn btn--invert" href="sell.html#how">How it works</a>
        </div>
      </div>
      <div>
        <div class="term-list" data-choice-group="#term-note">
        %s
        </div>
        <p class="label" style="margin-top:1rem;color:rgba(255,255,255,.45)">Terms renew only when you confirm · first term free on scholarship</p>
      </div>
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap">
    <div class="numbers">
      <div class="number"><p class="number__n">218</p><p class="number__l">Makers across campus</p></div>
      <div class="number"><p class="number__n">9</p><p class="number__l">Institutes with a stall zone</p></div>
      <div class="number"><p class="number__n">₹0</p><p class="number__l">Commission under ₹500</p></div>
      <div class="number"><p class="number__n">4<span class="u">min</span></p><p class="number__l">Average walk to a stall</p></div>
    </div>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap" style="text-align:center">
    <span class="eyebrow">Anyone on campus</span>
    <h2 class="display" style="margin-block:1.1rem 1.25rem;max-width:16ch;margin-inline:auto">Students, scholars, faculty and staff.</h2>
    <p class="lede" style="margin-inline:auto">Bring something you make, pick a term, and we will find you a table in your own institute.</p>
    <div style="display:flex;gap:2px;justify-content:center;flex-wrap:wrap;margin-top:2rem">
      <a class="btn btn--solid btn--lg" href="sell.html">Open a stall</a>
      <a class="btn btn--lg" href="catalog.html">Shop first</a>
    </div>
  </div>
</section>
""" % (
        "\n".join(maker_tile(m) for m in MAKERS),
        "\n".join(institute_tile(i) for i in INSTITUTES),
        "\n".join(cat_tile(c) for c in CATEGORIES),
        grid(PRODUCTS[:8]),
        P, P,
        "\n".join(souvenir_tile(s) for s in SOUVENIRS),
        term_rows(),
    )
    return page(
        "VishwaKart — campus entrepreneurship store at MIT ADT University",
        "VishwaKart is the campus entrepreneurship store and souvenir shop at MIT ADT University. Students, research scholars, faculty and staff sell what they make, from nine institute stall zones.",
        body)


def build_catalog():
    cat_filters = "\n            ".join(
        '<li><label class="check"><input type="checkbox"%s> %s <span class="n">%d</span></label></li>'
        % (" checked" if i == 0 else "", n, c) for i, (n, _, c, _) in enumerate(CATEGORIES))
    inst_filters = "\n            ".join(
        '<li><label class="check"><input type="checkbox"> %s <span class="n">%d</span></label></li>'
        % (n, c) for n, _, c, _, _ in INSTITUTES[:6])
    price_filters = "\n            ".join(
        '<li><label class="check"><input type="checkbox"> %s</label></li>' % n
        for n in ["Under ₹200", "₹200 – ₹500", "₹500 – ₹1,000", "Over ₹1,000"])
    who_filters = "\n            ".join(
        '<li><label class="check"><input type="checkbox"> %s</label></li>' % n
        for n in ["Student", "Teaching faculty", "Research scholar", "Non-teaching staff"])

    maker_rows = "\n      ".join(
        """<a class="maker-row" href="catalog.html">
        <img class="maker-row__av" src="%s%s.jpg" alt="%s" loading="lazy" width="112" height="112">
        <span><span class="maker-row__name">%s</span><span class="maker-row__meta">%s · %s</span></span>
        <span class="maker-row__n">%s</span>
      </a>""" % (P, photo, name, name, role, inst, n)
        for (name, role, inst, photo), n in zip(MAKERS, ["09 products", "14 products", "6 products", "4 products", "11 products"]))

    body = """
<section class="page-head">
  <div class="wrap">
    <ol class="crumbs">
      <li><a href="index.html">Home</a></li>
      <li><a href="catalog.html">Shop</a></li>
      <li>Everything</li>
    </ol>
    <h1 class="display" style="margin-top:1.1rem">Everything on sale<br>this week.</h1>
    <p class="lede" style="margin-top:.9rem">218 products from nine institute stall zones. Reserve online, collect from your own building.</p>
  </div>
</section>

<section class="section--tight" id="institutes">
  <div class="wrap">
    <div class="catalog">
      <aside>
        <button class="btn filter-toggle" data-filter-toggle aria-expanded="false">Filters</button>
        <div class="filters" data-filters>
          <div class="filter">
            <h4>Category</h4>
            <ul>
            %s
            </ul>
          </div>
          <div class="filter">
            <h4>Institute</h4>
            <ul>
            %s
            </ul>
          </div>
          <div class="filter">
            <h4>Price</h4>
            <ul>
            %s
            </ul>
          </div>
          <div class="filter">
            <h4>Maker is a</h4>
            <ul>
            %s
            </ul>
          </div>
          <div class="filter">
            <h4>Availability</h4>
            <ul>
              <li><label class="check"><input type="checkbox"> Open now</label></li>
              <li><label class="check"><input type="checkbox"> Order ahead</label></li>
              <li><label class="check"><input type="checkbox"> Made to order</label></li>
            </ul>
          </div>
        </div>
      </aside>

      <div>
        <div class="toolbar">
          <span class="label">218 products · 9 institutes</span>
          <div style="display:flex;gap:2px;align-items:center">
            <label class="sr-only" for="sort">Sort by</label>
            <select class="select" id="sort">
              <option>Newest first</option>
              <option>Price, low to high</option>
              <option>Price, high to low</option>
              <option>Closest to me</option>
              <option>Best selling</option>
            </select>
          </div>
        </div>

        <div class="active-filters">
          <button class="chip" aria-pressed="true">Bakes and tiffin ✕</button>
          <button class="chip">Clear all</button>
        </div>

        <div class="grid-products reveal">
%s
        </div>

        <nav class="pager" aria-label="Pagination">
          <button aria-current="page">1</button><button>2</button><button>3</button>
          <button>…</button><button>19</button><button>Next</button>
        </nav>
      </div>
    </div>
  </div>
</section>

<section class="section section--stone" id="makers">
  <div class="wrap">
    <div class="block-head">
      <div class="block-head__left"><span class="label">Makers</span></div>
      <a class="arrow-link" href="catalog.html#makers">All 218 <span>→</span></a>
    </div>
    <div style="max-width:720px">
      %s
    </div>
  </div>
</section>
""" % (cat_filters, inst_filters, price_filters, who_filters, grid(PRODUCTS), maker_rows)
    return page(
        "Shop — VishwaKart, MIT ADT University",
        "Browse everything on sale across the nine institute stall zones at MIT ADT University.",
        body, active="shop")


def build_product():
    thumbs = ["prod-brownies", "prod-truffles", "prod-cookies", "prod-sourdough"]
    thumb_html = "\n        ".join(
        '<button class="thumb" data-thumb="%s%s.jpg" aria-selected="%s" aria-label="Image %d"><img src="%s%s.jpg" alt="" loading="lazy" width="200" height="250"></button>'
        % (P, t, "true" if i == 0 else "false", i + 1, P, t) for i, t in enumerate(thumbs))

    body = """
<section class="page-head">
  <div class="wrap">
    <ol class="crumbs">
      <li><a href="index.html">Home</a></li>
      <li><a href="catalog.html">Shop</a></li>
      <li><a href="catalog.html">Bakes and tiffin</a></li>
      <li>Salted Brownie Slab</li>
    </ol>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="pdp">
      <div class="thumbs" role="tablist" aria-label="Product images">
        %s
      </div>

      <div class="gallery">
        <span class="gallery__tag tag">New this week</span>
        <img src="%sprod-brownies.jpg" alt="Salted brownie box of six" data-gallery-stage width="800" height="1000">
      </div>

      <div class="pdp__info">
        <span class="label label--muted">Mitali Bakes · Food Technology</span>
        <h1 class="pdp__title" style="margin-top:.6rem">Salted<br>Brownie Slab</h1>
        <p class="pdp__price">₹240</p>
        <p class="pdp__desc">A dense, fudgy slab with a flake of sea salt, baked in the pilot kitchen the morning it goes on sale and cut into six. No preservatives, which is a polite way of saying eat it within two days.</p>

        <span class="label" style="display:block;margin-top:1.6rem">Choose a box</span>
        <div class="swatches" data-choice-group="#variant" role="group" aria-label="Variant">
          <button class="swatch" style="background:#4A2E22" data-choice="Classic salted · ₹240" aria-pressed="true" aria-label="Classic salted"></button>
          <button class="swatch" style="background:#E8380D" data-choice="Chilli chocolate · ₹270" aria-pressed="false" aria-label="Chilli chocolate"></button>
          <button class="swatch" style="background:#0E5540" data-choice="Mint fudge · ₹260" aria-pressed="false" aria-label="Mint fudge"></button>
          <button class="swatch" style="background:#C99A3F" data-choice="Walnut and jaggery · ₹290" aria-pressed="false" aria-label="Walnut and jaggery"></button>
        </div>
        <p class="label label--muted" style="margin-top:.6rem" id="variant">Classic salted · ₹240</p>

        <div class="buy">
          <div class="qty">
            <button data-qty="down" aria-label="Decrease quantity">−</button>
            <output data-qty-value value="1">1</output>
            <button data-qty="up" aria-label="Increase quantity">+</button>
          </div>
          <button class="btn btn--solid" data-add="Salted brownie box" data-add-qty>Add to bag</button>
        </div>

        <div class="pickup">
          <svg width="14" height="14"><use href="#i-pin"/></svg>
          <span><strong>Collect today.</strong> Order before 11am and pick up from the Food Technology counter between 2pm and 6pm. Free, always.</span>
        </div>

        <a class="maker-card" href="catalog.html#makers">
          <img src="%smaker-06.jpg" alt="Mitali Deshpande" loading="lazy" width="92" height="92">
          <span>
            <span class="maker-card__name">Mitali Deshpande — Mitali Bakes</span>
            <span class="maker-card__meta">Research scholar · Selling since Aug 2026 · FSSAI on file</span>
          </span>
        </a>

        <div class="accordion">
          <button class="acc__head" data-acc aria-expanded="true">Ingredients &amp; allergens <span class="pm" aria-hidden="true"></span></button>
          <div class="acc__panel is-open"><div><ul>
            <li>Dark chocolate 55%%, wheat flour, butter, eggs, cane sugar, sea salt</li>
            <li>Contains gluten, dairy and egg</li>
            <li>Baked in a kitchen that also handles walnuts and peanuts</li>
            <li>Eggless on request, add one day</li>
          </ul></div></div>

          <button class="acc__head" data-acc aria-expanded="false">Freshness &amp; storage <span class="pm" aria-hidden="true"></span></button>
          <div class="acc__panel"><div><dl class="spec">
            <dt>Baked</dt><dd>Monday and Thursday mornings</dd>
            <dt>Best within</dt><dd>2 days at room temperature</dd>
            <dt>Chilled</dt><dd>Up to 5 days, warm before eating</dd>
            <dt>Box</dt><dd>Recycled kraft, compostable</dd>
          </dl></div></div>

          <button class="acc__head" data-acc aria-expanded="false">Pickup &amp; returns <span class="pm" aria-hidden="true"></span></button>
          <div class="acc__panel"><div>
            <p>Collect from the Food Technology counter, or from Mitali's stall in the pilot kitchen corridor on Monday and Thursday afternoons. Nothing is delivered off campus.</p>
            <p>Food is non-returnable, but if something arrives wrong, message the maker from your order page and VishwaKart refunds it within 24 hours.</p>
          </div></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="block-head">
      <div class="block-head__left"><span class="label">You may also like</span></div>
      <a class="arrow-link" href="catalog.html">Browse the institute <span>→</span></a>
    </div>
    <div class="grid-products reveal">
%s
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap">
    <div class="numbers">
      <div class="number"><p class="number__n">4<span class="u">min</span></p><p class="number__l">Walk from the design studios</p></div>
      <div class="number"><p class="number__n">11<span class="u">am</span></p><p class="number__l">Cut-off for same-day pickup</p></div>
      <div class="number"><p class="number__n">₹0</p><p class="number__l">Pickup charge</p></div>
      <div class="number"><p class="number__n">4.9</p><p class="number__l">Across 86 orders</p></div>
    </div>
  </div>
</section>
""" % (thumb_html, P, P, grid([PRODUCTS[2], PRODUCTS[7], PRODUCTS[10], PRODUCTS[6]]))
    return page(
        "Salted Brownie Slab — Mitali Bakes | VishwaKart",
        "A fudgy sea-salt brownie slab, baked on campus the morning it goes on sale. Collect from the Food Technology counter.",
        body, active="shop")


def build_souvenirs():
    merch = SOUVENIRS + [("Convocation Print, A3", "souv-print", "350"), ("Maker's Apron", "souv-apron", "890")]
    tiles = "\n".join(souvenir_tile(s) for s in merch)
    body = """
<section class="page-head">
  <div class="wrap">
    <ol class="crumbs">
      <li><a href="index.html">Home</a></li>
      <li>Souvenir shop</li>
    </ol>
    <h1 class="display" style="margin-top:1.1rem">The souvenir shop.</h1>
    <p class="lede" style="margin-top:.9rem">Official MIT ADT merchandise, produced on campus by the same makers who sell everything else here. For convocation, for alumni coming back, or for the people at home who keep asking what you actually do all day.</p>
  </div>
</section>

<section class="section--tight">
  <div class="wrap">
    <div class="block-head">
      <div class="block-head__left"><span class="label">All souvenirs</span></div>
      <span class="label label--muted">Printed and packed at the Design institute</span>
    </div>
    <div class="grid-products reveal">
%s
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="panels reveal">
      <article class="panel panel--ink">
        <span class="eyebrow" style="color:rgba(255,255,255,.6)">Bulk orders</span>
        <h3>Convocation<br>and events</h3>
        <p>Departments and committees can order 25 or more of anything here at a flat 20%% off, with two weeks' notice.</p>
        <a class="btn btn--invert" href="#bulk">Request a quote</a>
      </article>
      <article class="panel">
        <div class="panel__bg"><img src="%spanel-pickup.jpg" alt="" loading="lazy" width="1200" height="800"></div>
        <span class="eyebrow">Collect</span>
        <h3>Pick up at<br>the main gate</h3>
        <p>Souvenirs are held at the main gate counter so visitors and alumni don't have to find a building.</p>
        <a class="btn btn--invert" href="catalog.html">How pickup works</a>
      </article>
      <article class="panel panel--flat">
        <span class="eyebrow" style="color:rgba(255,255,255,.75)">Make it</span>
        <h3>Design the<br>next drop</h3>
        <p style="color:rgba(255,255,255,.88)">Students submit merchandise designs each semester. Chosen designs are produced and the designer takes a royalty.</p>
        <a class="btn btn--invert" href="sell.html">Submit a design</a>
      </article>
    </div>
  </div>
</section>
""" % (tiles, P)
    return page(
        "Souvenir shop — VishwaKart, MIT ADT University",
        "Official MIT ADT University merchandise, produced on campus. Hoodies, bottles, totes and journals, with bulk orders for convocation and events.",
        body, active="souv")


def build_sell():
    steps = [
        ("Tell us what you make", "A short form: what you sell, how much you can make in a week, and which institute you belong to."),
        ("Pick your term", "A week, a month, a semester or a year. The short terms exist so testing an idea costs almost nothing."),
        ("Get your spot", "We assign a table in your institute's zone and build your listing. Food sellers get help with FSSAI."),
        ("Start selling", "Keep what you earn. Payouts land every Friday and you can change your term at any renewal."),
    ]
    step_html = "\n      ".join(
        '<article class="step"><p class="step__n">%02d</p><h3>%s</h3><p>%s</p></article>' % (i + 1, t, d)
        for i, (t, d) in enumerate(steps))

    plans = [
        ("Week", "150", "week", False, "Testing one product",
         ["Shared table, two days", "Basic listing online", "UPI payments set up", "Cancel any time"]),
        ("Month", "450", "month", False, "Finding your people",
         ["Named stall, four days a week", "Full listing with photos", "Storage locker", "Weekly payouts"]),
        ("Semester", "1,800", "semester", True, "Where most makers land",
         ["Fixed spot in your institute", "Priority placement online", "Storage and shelving", "Campus promotion", "FSSAI application help"]),
        ("Year", "3,000", "year", False, "Running it properly",
         ["Everything in Semester", "Two months free", "Your own stall signage", "A second institute on request", "Maker workshops"]),
    ]

    def plan_card(p):
        name, price, per, feat, forwho, feats = p
        li = "\n            ".join(
            '<li><svg width="11" height="11"><use href="#i-check"/></svg> <span>%s</span></li>' % f for f in feats)
        tag = '<span class="plan__tag tag tag--accent">Most picked</span>' if feat else ""
        return """<article class="plan%s">
          %s
          <p class="plan__name">%s</p>
          <p class="plan__price">₹%s<sub>/%s</sub></p>
          <p class="plan__for">%s</p>
          <ul>
            %s
          </ul>
          <div class="plan__cta"><button class="btn btn--block" data-demo-form>Choose %s</button></div>
        </article>""" % (" plan--featured" if feat else "", tag, name, price, per, forwho, li, name.lower())

    faqs = [
        ("Who can open a stall?", "Any current student, research scholar, teaching faculty member or non-teaching staff member at MIT ADT University. You sign in with your university ID, so there is no separate verification step."),
        ("Do I need FSSAI registration to sell food?", "Yes. Basic FSSAI registration is required to sell food in India. It costs ₹100 a year and we walk you through the application — most makers are approved within a week. You can list non-food items while it is processing."),
        ("What does VishwaKart take?", "Nothing on orders under ₹500. Above that it is 4%, which covers the payment gateway and stall upkeep. The term fee is the only fixed cost."),
        ("I have a product, not a hobby. Is this for me?", "Especially. The store exists partly to give student ventures and research spin-offs a real counter and real customers. Innovation listings get their own category and we will help with pricing, packaging and an IP conversation if you need one."),
        ("Can I change my term?", "At every renewal. Start with a week, move to a semester when you are ready, drop back during exams. Nothing auto-renews without your confirmation."),
        ("When do I get paid?", "Every Friday, to the UPI ID or bank account on your maker profile. Cash taken at the stall is yours immediately and never passes through us."),
    ]
    faq_html = "\n      ".join(
        """<button class="acc__head" data-acc aria-expanded="%s">%s <span class="pm" aria-hidden="true"></span></button>
      <div class="acc__panel%s"><div><p>%s</p></div></div>""" % (
            "true" if i == 0 else "false", q, " is-open" if i == 0 else "", a)
        for i, (q, a) in enumerate(faqs))

    body = """
<section class="hero">
  <div class="wrap">
    <span class="eyebrow">For students, research scholars, faculty and staff</span>
    <h1 class="mega">Take a table for<br>a week. Or a <em>year</em>.</h1>
    <div class="hero__actions">
      <a class="btn btn--solid btn--lg" href="#terms">See the terms</a>
      <a class="btn btn--lg" href="#how">How it works</a>
    </div>
  </div>
</section>

<section class="section--tight" id="how">
  <div class="wrap">
    <div class="block-head"><div class="block-head__left"><span class="label">Four steps, about a week</span></div></div>
    <div class="steps reveal">
      %s
    </div>
  </div>
</section>

<section class="section" id="terms">
  <div class="wrap">
    <div class="block-head">
      <div class="block-head__left"><span class="label">Terms</span></div>
      <span class="label label--muted">No commission under ₹500 · 4%% above · no joining or exit fee</span>
    </div>
    <h2 class="display" style="margin-bottom:1.75rem">Pay for the time<br>you actually want.</h2>
    <div class="plans reveal">
      %s
    </div>
    <p class="label label--muted" style="margin-top:1.25rem">Per maker, per institute. Teams of two or more split one term fee. Makers on scholarship get their first term free — mention it on the form.</p>
  </div>
</section>

<section class="section section--stone">
  <div class="wrap">
    <div class="terms" style="grid-template-columns:1fr 1fr">
      <div>
        <span class="eyebrow">What sells</span>
        <h2 class="display" style="margin-block:1rem 1.5rem">Food first, then<br>things people gift.</h2>
      </div>
      <div class="feature-list">
        <div class="feature"><span class="feature__n">01</span><div><h3>Bakes and tiffin</h3><p>Half of everything sold on campus is food. Boxed bakes move fastest; weekly dabba plans earn the most per maker.</p></div></div>
        <div class="feature"><span class="feature__n">02</span><div><h3>Gifts under ₹500</h3><p>Birthdays happen constantly in a hostel. Prints, candles, earrings and sticker sheets clear quickly around them.</p></div></div>
        <div class="feature"><span class="feature__n">03</span><div><h3>Student innovations</h3><p>Prototypes from labs and final-year projects. Fewer units, far higher value, and the category reviewers notice.</p></div></div>
        <div class="feature"><span class="feature__n">04</span><div><h3>Services</h3><p>Portraits, photography, mehendi before a fest, model-making help. No stock, no storage, the best hourly rate here.</p></div></div>
      </div>
    </div>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap" style="max-width:820px">
    <span class="eyebrow">Questions</span>
    <h2 class="display" style="margin-block:1rem 2rem">Before you apply.</h2>
    <div class="accordion" style="margin-top:0">
      %s
    </div>
  </div>
</section>

<section class="section section--ink">
  <div class="wrap" style="text-align:center">
    <span class="eyebrow">Applications open</span>
    <h2 class="mega" style="color:#fff;margin-block:1.1rem 1.25rem">Bring something<br>you already make.</h2>
    <p style="color:rgba(255,255,255,.7);max-width:46ch;margin-inline:auto;font-size:var(--fs-sm)">Terms start at the beginning of every week. Apply by Thursday and you could be selling on Monday.</p>
    <form style="display:flex;gap:2px;justify-content:center;flex-wrap:wrap;margin-top:2rem;max-width:480px;margin-inline:auto" data-demo-form="Application received">
      <input type="email" required placeholder="Your university email" aria-label="University email"
             style="flex:1;min-width:220px;border:1px solid rgba(255,255,255,.3);background:transparent;color:#fff;padding:.9em 1.1em;font-size:var(--fs-sm);outline:none">
      <button class="btn btn--accent" type="submit">Apply</button>
    </form>
  </div>
</section>
""" % (step_html, "\n      ".join(plan_card(p) for p in plans), faq_html)
    return page(
        "Sell with us — VishwaKart, MIT ADT University",
        "Open a stall at MIT ADT University for a week, a month, a semester or a year. No commission under ₹500.",
        body, active="sell")


def main():
    pages = {
        "index.html": build_index(),
        "catalog.html": build_catalog(),
        "product.html": build_product(),
        "souvenirs.html": build_souvenirs(),
        "sell.html": build_sell(),
    }
    for name, html in pages.items():
        (ROOT / name).write_text(html, encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    main()
