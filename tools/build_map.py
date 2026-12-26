#!/usr/bin/env python3
"""Client map on the homepage, after the FAQs.

To add a client location, add a line to LOCATIONS and run:
    python3 tools/build_map.py

Each line is: name, latitude, longitude, label side ("right", "left", "above",
"below", "above-left", "below-left" or "below-right"). Two optional numbers at the end move a pin a few pixels right and down,
for places so close together that their pins would cover each other.
Below 1024px the labels are replaced by a list of names under the map.
The map widens by itself if a location falls outside the current view.
Land outlines: Natural Earth (public domain), via the world-atlas package.
"""
import json, math, re
from html import escape
from pathlib import Path

LOCATIONS = [
    ("Southern California", 33.95, -117.90, "below-left"),
    ("Vancouver", 49.28, -123.12, "left", -5, -4),
    ("Seattle area", 47.67, -122.12, "right", 8, 3),
    ("Oklahoma", 35.47, -97.52, "below"),
    ("Missouri", 38.46, -92.29, "above-left"),
    ("Ohio", 39.96, -82.80, "below-right"),
    ("Toronto", 43.65, -79.38, "right"),
    ("Mexico City", 19.43, -99.13, "right"),
    ("London", 51.51, -0.13, "left"),
    ("Geneva", 46.20, 6.14, "below"),
    ("Lithuania", 55.17, 23.88, "right"),
    ("Romania", 45.94, 24.97, "right"),
    ("UAE", 24.00, 54.00, "below"),
]
# Decorative lines between two locations (names must match the list above)
ARCS = [
    ("Vancouver", "Toronto"), ("Southern California", "London"), ("Mexico City", "Geneva"),
    ("Toronto", "London"), ("London", "Lithuania"), ("Geneva", "UAE"), ("Romania", "UAE"),
]
VIEW = dict(west=-150, east=55, south=10, north=68)  # smallest area shown
STEP = 1.45                                          # distance between dots

ROOT = Path(__file__).resolve().parent.parent
merc = lambda lat: math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))

lats, lons = [l[1] for l in LOCATIONS], [l[2] for l in LOCATIONS]
west, east = max(-180, min(VIEW["west"], min(lons) - 12)), min(180, max(VIEW["east"], max(lons) + 20))
bottom, top = merc(min(VIEW["south"], min(lats) - 12)), merc(max(VIEW["north"], min(80, max(lats) + 6)))
W, H = east - west, top - bottom


def land_edges():
    topo = json.loads((ROOT / "tools/land-110m.json").read_text())
    (sx, sy), (tx, ty) = topo["transform"]["scale"], topo["transform"]["translate"]
    arcs = []
    for arc in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arc:
            x, y = x + dx, y + dy
            pts.append((x * sx + tx, merc(max(-85, min(85, y * sy + ty)))))
        arcs.append(pts)
    # Every arc is a coastline, so counting crossings along a row gives land or sea
    return [(a, b) for pts in arcs for a, b in zip(pts, pts[1:])]


def dots():
    edges, path = land_edges(), []
    cols = int(W / STEP)
    for r in range(int(H / STEP)):
        y = (r + .5) * STEP
        my = top - y
        xs = sorted(a[0] + (my - a[1]) * (b[0] - a[0]) / (b[1] - a[1]) for a, b in edges if (a[1] > my) != (b[1] > my))
        land = [any(p <= west + (c + .5) * STEP < q for p, q in zip(xs[::2], xs[1::2])) for c in range(cols)] + [False]
        start = None
        for c, on in enumerate(land):
            if on and start is None:
                start = c
            elif not on and start is not None:
                path.append(f"M{(start + .5) * STEP:.2f} {y:.2f}h{(c - 1 - start) * STEP + .05:.2f}")
                start = None
    return "".join(path)


(ROOT / "assets/client-map.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:g} {H:.2f}" width="{W * 6:.0f}" height="{H * 6:.0f}">'
    f'<path d="{dots()}" fill="none" stroke="#565674" stroke-width=".78" stroke-linecap="round" stroke-dasharray="0 {STEP}"/></svg>\n')

pins = "\n".join(
    f'''            <li class="map-pin map-pin--{side}" style="left:{(lon - west) / W * 100:.2f}%;top:{(top - merc(lat)) / H * 100:.2f}%;--delay:{.15 + i * .1:.2f}s;--x:{(nudge or [0])[0]}px;--y:{(nudge or [0, 0])[1]}px">
              <svg viewBox="0 0 38 38" fill="none" aria-hidden="true"><path fill="#fff" d="m28.9 25.698-9.9 9.9-9.9-9.9C3.634 20.232 3.634 11.367 9.1 5.9 14.569.432 23.433.432 28.9 5.9c5.467 5.468 5.467 14.332 0 19.8Z"/><circle cx="19" cy="15.8" r="8.5" fill="#554DF1"/><circle cx="19" cy="15.8" r="3" fill="#fff"/></svg>
              <span>{escape(name)}</span>
            </li>''' for i, (name, lat, lon, side, *nudge) in enumerate(LOCATIONS))

spot = {name: (lon - west, top - merc(lat)) for name, lat, lon, *_ in LOCATIONS}


def arc(a, b, i):
    (x1, y1), (x2, y2) = spot[a], spot[b]
    d = f"M{x1:.1f} {y1:.1f}Q{(x1 + x2) / 2:.1f} {max(2, min(y1, y2) - math.hypot(x2 - x1, y2 - y1) * .22):.1f} {x2:.1f} {y2:.1f}"
    return (f'              <path class="arc" pathLength="1" d="{d}" style="--delay:{.8 + i * .15:.2f}s"/>'
            f'<path class="arc-light" pathLength="1" d="{d}" style="--delay:{2 + i * .7:.1f}s"/>')


arcs = "\n".join(arc(a, b, i) for i, (a, b) in enumerate(ARCS))
names = "\n".join(f'            <li class="rounded-full border border-white/15 bg-white/10 px-3 py-1 text-sm font-medium">{escape(l[0])}</li>' for l in LOCATIONS)

block = f'''<!-- MAP:START (generated by tools/build_map.py) -->
    <section id="locations" class="pb-16 sm:pb-32">
      <div class="mx-auto max-w-site px-4 sm:px-6 lg:px-8">
        <div class="map-card overflow-hidden rounded-3xl bg-ink pt-8 text-white sm:pt-12">
          <div class="grid gap-5 px-5 sm:px-10 lg:grid-cols-2 lg:items-end lg:gap-16">
            <h2 class="text-3xl font-semibold tracking-[-0.03em] sm:text-5xl">Wherever you are, <span class="font-serif font-normal italic">we work with you</span></h2>
            <div class="leading-relaxed text-white/70 sm:text-lg">
              <p>We're an international company. We work remotely, so we can team up with clients anywhere on Earth.</p>
              <p class="mt-2 font-medium text-white">Some of our client locations:</p>
            </div>
          </div>
          <div class="client-map mt-4" style="aspect-ratio:{W:g}/{H:.2f}" data-map>
            <img src="assets/client-map.svg" alt="" width="{W * 6:.0f}" height="{H * 6:.0f}" loading="lazy" />
            <svg class="map-arcs" viewBox="0 0 {W:g} {H:.2f}" fill="none" aria-hidden="true">
{arcs}
            </svg>
            <ul aria-label="Client locations">
{pins}
            </ul>
          </div>
          <ul class="flex flex-wrap gap-2 px-5 pb-6 pt-4 sm:px-10 lg:hidden" aria-label="Client locations">
{names}
          </ul>
        </div>
      </div>
    </section>
    <!-- MAP:END -->'''

page = ROOT / "index.html"
html = page.read_text(encoding="utf-8")
html, n = re.subn(r"<!-- MAP:START.*?MAP:END -->", lambda m: block, html, flags=re.S)
assert n == 1, "MAP markers missing in index.html"
page.write_text(html, encoding="utf-8")
print(f"{len(LOCATIONS)} locations on the map")
