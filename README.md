# VishwaKart

**Campus entrepreneurship store and souvenir shop — MIT ADT University, Rajbaug, Loni Kalbhor**

A storefront where students, research scholars, teaching faculty and non-teaching staff
sell what they make. Every institute runs its own stall zone. Sellers choose how long
they stay — a week, a month, a semester or a year — instead of signing up for a full
academic year.

Named for Vishwakarma, the craftsman of Indian tradition. *Vishwa*, the world; *kart*,
the cart you push through it.

**Pages:** `index.html` · `catalog.html` · `product.html` · `souvenirs.html` · `sell.html`

---

## What's here

| Page | Covers |
|---|---|
| `index.html` | Hero, maker rail, mission, the nine institutes, categories, new arrivals, editorial panels, souvenir shop, seller terms, numbers |
| `catalog.html` | Faceted browse — category, institute, price, affiliation and availability filters, sort, pagination, maker directory |
| `product.html` | Gallery, variants, quantity, campus pickup, verified-maker card, ingredient and storage accordions, related items |
| `souvenirs.html` | Official university merchandise, bulk ordering for convocation, student design submissions |
| `sell.html` | The four-step flow, four stall terms with pricing, what sells on campus, FAQ, application |

## Design system

Four rules hold the whole thing together, and nothing breaks them:

1. **Square corners.** No `border-radius` anywhere.
2. **No shadows, no gradients** — except one scrim over photographic panels so white text stays legible.
3. **Structure is hairlines, not boxes.** Sections are separated by 1px rules; grids are 1px gaps over a rule-coloured background.
4. **One accent colour**, used rarely.

**Type** — Fraunces for display, at high optical size with the WONK axis on, which gives
the headlines their sharp editorial cut. Archivo everywhere else, and at 10px uppercase
with 0.135em tracking for every label, count, price and nav item. Both self-hosted in
`assets/fonts/`, so the site makes no third-party request at runtime.

**Colour** — white paper, near-black ink, and the MIT ADT purple (`#532D7E`), sampled
directly from the institutional mark. It carries live indicators, the Innovation tag,
one editorial panel, the filled bag counter and every hover state.

Purple loses its separation against near-black, so on dark surfaces the accent switches
to the gold from the same marks (`#C0A464`). That is handled by a single scoped rule in
section 24b rather than per-component overrides, so the two can never drift apart.

**Glass** — used in exactly two places where something floats above content: the header
once it leaves the top of the page, and the institute switcher panel.

**Logos** — the header and footer carry a three-mark lockup: VishwaKart, then Crieya
Research Park Foundation, then MIT ADT University, separated by a hairline so the first
reads as the brand and the other two as the bodies behind it. The two badge logos were
supplied as JPEGs on solid grounds and are masked to clean circles by
`tools/make_logos.py`; the MIT ADT lockup has only its *outer* white cleared, so the
white inside the dome and the lettering survives. Below 860px the partner marks drop and
the VishwaKart badge stands alone.

**Photography** — 41 photographs, every one reviewed before placement, centre-cropped to
three ratios (4:5 portrait, 3:2 landscape, 1:1 square). Sources in `CREDITS.md`.

## Bag and saved items

Both counters run through one helper in `app.js` (`makeCounter`), which owns the number,
the filled state and the bump animation together, so they cannot fall out of step.

- A counter fills purple only while it actually holds something; empty reads grey.
- Adding bumps the counter, swaps the button to **Added** for 1.4s, and raises a toast.
- The save control sits on every card at rest rather than appearing on hover, uses a
  bookmark rather than a heart, and fills purple once pressed.

One thing worth knowing if you edit the cards: the card image scales on hover, which
promotes it into its own stacking context. The overlay controls therefore carry an
explicit `z-index: 2` — without it the image paints over them and swallows the clicks.

## Accessibility

- Semantic landmarks, one `h1` per page, skip link
- `:focus-visible` rings on every interactive element
- `aria-pressed` / `aria-expanded` / `aria-selected` / `aria-current` reflect real state
- Every image has alt text; every control has an accessible name
- Small grey text sits at `#7b7670` or darker, which clears 4.5:1 on white
- Full `prefers-reduced-motion` support
- Verified: no horizontal overflow at 390 / 768 / 1024 / 1440 px

## Running it

No build step, no dependencies.

```bash
python3 -m http.server 8000
# http://localhost:8000
```

Serve over HTTP rather than opening the files directly, or the browser blocks the
self-hosted fonts under its `file://` CORS rules.

## Layout

```
├── index.html · catalog.html · product.html · souvenirs.html · sell.html
├── CREDITS.md                photo attribution
├── assets/
│   ├── css/styles.css        tokens + every component
│   ├── js/app.js             header, institute switcher, rails, tabs,
│   │                         accordions, gallery, bag, toasts
│   ├── fonts/                self-hosted Fraunces + Archivo
│   └── img/
│       ├── mark.svg
│       └── photos/           41 photographs
└── tools/
    ├── build.py              regenerates pages from shared partials
    ├── photos.json           every image slot, its size and its brief
    ├── fetch_pool.py         downloads candidate photographs
    ├── assign_photos.py      crops reviewed photographs into slots
    ├── make_placeholders.py  fills any empty slot with a sized placeholder
    ├── make_logos.py         masks the supplied logos to circles / clears outer white
    ├── logo-src/             the logos exactly as supplied
    └── shoot.py              screenshots pages for review
```

The generated HTML is committed, so this works on GitHub Pages as-is. The scripts only
keep the shared header, footer and cards identical across pages.

```bash
python3 tools/build.py          # after editing a partial
python3 tools/assign_photos.py  # after changing a photo pairing
```

## Swapping in real campus photography

`tools/photos.json` lists all 41 slots with the exact pixel size and a one-line brief for
each. Replace any file in `assets/img/photos/` keeping its name and ratio, and the site
updates with no code change. `make_placeholders.py` leaves real photographs alone and only
fills slots that are empty.

## A note on branding

The layout, type system and palette are original work for this project. The three logos
were supplied by the project owner and are reproduced as given; originals are kept in
`tools/logo-src/` so the masks can be regenerated at any size.

Makers, products, prices and statistics are realistic placeholders for design purposes.

---

Designed and built by **Padmashree Naik** · B.Des, MIT Institute of Design, MIT ADT University
