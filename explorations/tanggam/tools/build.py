"""Build every Tanggam exploration asset from tg.py + concepts.py.

python3 -I tools/build.py   (from explorations/tanggam/)
Writes candidates/, primitives/, icons/, patterns/, illustrations/, data.json
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from tg import *
from concepts import CANDIDATES, PRIMITIVES, ICONS
from shapely.geometry import Polygon, MultiPolygon, Point
from shapely.geometry.polygon import orient

ROOT = os.path.dirname(HERE)
RECOMMENDED = ["01", "06", "02"]   # round-2 shortlist (superseded)
SELECTED = "11"                    # owner chose SIMPANG on 7 December 2026

C = dict(orange="#FB9800", hi="#FFB23E", dk="#E65D01", n0="#0B0B0C", n1="#161618", n2="#1D1D20",
         n3="#26262C", n4="#232327", n5="#2C2C31", ink="#F1F1F0", ink2="#B9B9BD", mute="#76767C",
         lbg="#F7F6F3", panel="#FFFFFF", line="#E5E4E1", link="#1D1D1D", link2="#565656")


def w(path, text):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


def glyph_svg(d, title, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" role="img" aria-labelledby="t d">'
            f'<title id="t">{title}</title><desc id="d">{desc}</desc>'
            f'<path fill="currentColor" fill-rule="evenodd" d="{d}"/></svg>\n')


def slug(s):
    return s.lower().replace(" ", "-")

data = {"candidates": [], "primitives": [], "icons": [], "recommended": RECOMMENDED}

# ---------------------------------------------------------------- candidates
for cid, name, en, meta, fn, why, prov in CANDIDATES:
    g = fn()
    full, small = g.path(True), g.path(False)
    m, ms = metrics(g, True), metrics(g, False)
    base = f"candidates/rm-{cid}-{slug(name)}"
    note = "REKA-mail candidate, exploration only. Not an approved REKA asset."
    w(base + ".svg", glyph_svg(full, f"REKA-mail candidate {cid} {name} ({en})", note))
    w(base + "-small.svg", glyph_svg(small, f"REKA-mail candidate {cid} {name} ({en}), 16 to 24 px build", note + " Holes removed for small sizes."))
    data["candidates"].append(dict(id=cid, name=name, en=en, metaphor=meta, why=why, prov=prov,
                                   d=full, ds=small, m=m, ms=ms, file=base + ".svg", rec=cid in RECOMMENDED, sel=cid == SELECTED))

# ---------------------------------------------------------------- primitives
for name, en, rule, fn in PRIMITIVES:
    g = fn()
    f = f"primitives/{slug(name)}.svg"
    w(f, glyph_svg(g.path(), f"Tanggam primitive {name} ({en})", rule + " Draft."))
    data["primitives"].append(dict(name=name, en=en, rule=rule, d=g.path(), file=f))
sprite = "".join(f'<symbol id="tg-{slug(p["name"])}" viewBox="0 0 24 24"><title>{p["name"]} ({p["en"]})</title><path fill-rule="evenodd" d="{p["d"]}"/></symbol>' for p in data["primitives"])
w("primitives/sprite.svg", f'<svg xmlns="http://www.w3.org/2000/svg" style="display:none">{sprite}</svg>\n')

# ---------------------------------------------------------------- icons (illustrative family)
from simpang import final as simpang_final, VARIANTS as SIMPANG_VARIANTS
_mf = simpang_final()
mail = dict(d=_mf.path(True), ds=_mf.path(False))
for key, label, fn in ICONS:
    if fn is None:
        d, ds = mail["d"], mail["ds"]
    else:
        g = fn(); d, ds = g.path(True), g.path(False)
    f = f"icons/{key}.svg"
    w(f, glyph_svg(d, f"REKA app icon study: {label}", "Illustrative family study. Not a confirmed product or roadmap."))
    data["icons"].append(dict(key=key, label=label, d=d, ds=ds, file=f))


def tile_svg(d, bg, fg, size=96):
    """Authored REKA app tile: square with the product-header top-right cut (28%)."""
    k = 24 * 0.28
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="{size}" height="{size}">'
            f'<path fill="{bg}" d="M0 0H{24-k:.2f}L24 {k:.2f}V24H0Z"/>'
            f'<g transform="translate(4.8 4.8) scale(.6)"><path fill="{fg}" fill-rule="evenodd" d="{d}"/></g></svg>\n')

for ic in data["icons"]:
    w(f"icons/tiles/{ic['key']}-dark.svg", tile_svg(ic["d"], C["n0"], C["orange"]))
    w(f"icons/tiles/{ic['key']}-light.svg", tile_svg(ic["d"], C["lbg"], C["link"]))

# ---------------------------------------------------------------- patterns
def pat(name, wd, ht, body, title):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {wd} {ht}" width="{wd}" height="{ht}" role="img" aria-label="{title}">'
         f'<title>{title}</title>{body}</svg>\n')
    w(f"patterns/{name}.svg", s)
    return s

P = {}
# P1 plate tessellation (sparse): outlined plates on a 20px module, one accent piece
body = '<g fill="none" stroke="currentColor" stroke-width="1" opacity=".22">'
plates = [(0, 0, 100, 60, 0, 12, 0, 0), (110, 0, 240, 60, 0, 0, 12, 0), (0, 70, 60, 170, 0, 0, 0, 12),
          (70, 70, 170, 120, 12, 0, 0, 0), (70, 130, 170, 170, 0, 0, 12, 0), (180, 70, 240, 240, 0, 12, 0, 0),
          (0, 180, 110, 240, 12, 0, 0, 0), (120, 180, 170, 240, 0, 0, 0, 12)]
for x0, y0, x1, y1, tl, tr, br, bl in plates:
    p = plate(x0 + .5, y0 + .5, x1 - 5.5, y1 - 5.5, tl, tr, br, bl)
    body += '<path d="M' + "L".join(f"{fmt(x)} {fmt(y)}" for x, y in list(p.exterior.coords)[:-1]) + 'Z"/>'
body += '</g><g fill="currentColor" opacity=".35"><circle cx="10" cy="10" r="2.5"/><circle cx="224" cy="220" r="2.5"/><circle cx="84" cy="84" r="2.5"/></g>'
body += f'<path fill="{C["orange"]}" d="M120 26H200L214 40V54H120Z" opacity=".9"/>'
P["plat"] = pat("plat-tessellation", 240, 240, body, "Tanggam pattern: plate tessellation (draft)")

# P2 seam rail band
body = '<g fill="currentColor">'
body += '<path d="M0 10H60L66 4H150L156 10H230L236 4H300L306 10H480V20H0Z" opacity=".55"/>'
for x in (20, 110, 270, 400):
    body += f'<circle cx="{x}" cy="15" r="2" fill="{C["n0"]}"/>'
body += '</g>'
body += f'<path fill="{C["orange"]}" d="M330 10H372L366 20H324Z"/>'
P["alur"] = pat("alur-seam-rail", 480, 24, body, "Tanggam pattern: seam rail band (draft)")

# P3 stencil hatch module (secondary, never instead of the official stripes)
body = '<g fill="currentColor" opacity=".6">'
for i in range(6):
    x = i * 14
    body += f'<path d="M{x} 24L{x + 10} 0H{x + 18}L{x + 8} 24Z"/>'
body += '</g><path fill="currentColor" opacity=".6" d="M100 0H184L194 12L184 24H100Z"/>'
body += f'<path fill="{C["orange"]}" d="M204 0H236L226 24H194Z"/>'
P["garis"] = pat("garis-hatch-module", 240, 24, body, "Tanggam pattern: stencil hatch module (draft, secondary to official stripes)")

# P4 registration grid
body = '<g fill="currentColor" opacity=".18">' + "".join(f'<circle cx="{x}" cy="{y}" r="1"/>' for x in range(10, 200, 20) for y in range(10, 200, 20)) + '</g>'
body += '<g fill="none" stroke="currentColor" stroke-width="1" opacity=".45"><circle cx="110" cy="110" r="6"/><path d="M110 98V104M110 116V122M98 110H104M116 110H122"/></g>'
body += f'<g fill="none" stroke="{C["orange"]}" stroke-width="1.5" opacity=".7"><path d="M10 26V10H26"/></g>'
P["rujuk"] = pat("rujuk-registration-grid", 200, 200, body, "Tanggam pattern: registration grid (draft)")

# P5 pixel field
pix = ["#.#.....", "........", "..##..#.", "..##....", ".....#..", "#.......", "...#..##", "......##"]
body = '<g fill="currentColor" opacity=".3">' + "".join(f'<rect x="{c*20+6}" y="{r*20+6}" width="8" height="8"/>' for r, row in enumerate(pix) for c, ch in enumerate(row) if ch == "#") + '</g>'
body += f'<rect x="126" y="106" width="8" height="8" fill="{C["orange"]}"/>'
P["piksel"] = pat("piksel-field", 160, 160, body, "Tanggam pattern: pixel field (draft)")

# P6 stencil sheet: primitives cut out of one plate
body = f'<path fill="currentColor" fill-rule="evenodd" d="M12 0H468L480 12V228L468 240H0V12Z'
for i, p in enumerate(data["primitives"][:12]):
    gx, gy = 18 + (i % 6) * 76, 18 + (i // 6) * 108
    gg = PRIMITIVES[i][3]()
    for piece in gg.pieces():
        pts = list(orient(piece, -1).exterior.coords)[:-1]
        body += "M" + "L".join(f"{fmt(gx + x * 2.75)} {fmt(gy + y * 2.75)}" for x, y in pts) + "Z"
body += '"/>'
P["stensil"] = pat("stensil-sheet", 480, 240, body, "Tanggam stencil sheet: the primitive library cut from one plate (draft)")

# ---------------------------------------------------------------- isometric illustrations
COS, SIN = math.cos(math.radians(30)), 0.5

def iso(x, y, z, s=8, ox=0, oy=0):
    return (ox + (x - y) * COS * s, oy + (x + y) * SIN * s - z * s)

def extrude(poly_, depth, top, side_a, side_b, s=8, ox=0, oy=0, edge=None, z0=0, holes=()):
    out = []
    poly_ = orient(poly_, 1)
    pts = list(poly_.exterior.coords)[:-1]
    faces = []
    for i in range(len(pts)):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
        nx, ny = (y2 - y1), -(x2 - x1)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        if poly_.contains(Point(mx + nx * 1e-3, my + ny * 1e-3)):
            nx, ny = -nx, -ny
        if nx + ny <= 1e-9:
            continue
        col = side_a if abs(nx) > abs(ny) else side_b
        q = [iso(x1, y1, z0, s, ox, oy), iso(x2, y2, z0, s, ox, oy), iso(x2, y2, z0 + depth, s, ox, oy), iso(x1, y1, z0 + depth, s, ox, oy)]
        faces.append((mx + my, col, q))
    for _, col, q in sorted(faces):
        out.append(f'<path fill="{col}" d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in q) + 'Z"/>')
    tp = [iso(x, y, z0 + depth, s, ox, oy) for x, y in pts]
    st = f' stroke="{edge}" stroke-width="1"' if edge else ""
    out.append(f'<path fill="{top}"{st} d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in tp) + 'Z"/>')
    for cx, cy, r in holes:
        hp = Point(cx, cy).buffer(r, 24)
        hh = [iso(x, y, z0 + depth, s, ox, oy) for x, y in list(hp.exterior.coords)[:-1]]
        out.append(f'<path fill="{C["n0"]}" d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in hh) + 'Z"/>')
    return "".join(out)

_parts = simpang_final().pieces()
key = max(_parts, key=lambda p: p.centroid.x)          # the wedge: the routed part
ul = min(_parts, key=lambda p: p.centroid.y)           # top plate
lr = max(_parts, key=lambda p: p.centroid.y)           # bottom plate
from shapely import affinity as AF

def ill(name, body, title, wd=640, ht=400, bg=None):
    b = f'<rect width="{wd}" height="{ht}" fill="{bg}"/>' if bg else ""
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {wd} {ht}" width="{wd}" height="{ht}" role="img" aria-label="{title}">'
         f'<title>{title}</title>{b}{body}</svg>\n')
    w(f"illustrations/{name}.svg", s)
    return s

ILL = {}
mono = "font-family='JetBrains Mono, ui-monospace, monospace'"
# L01 flat assembly sequence
def ovec(p, d):
    cx, cy = p.centroid.x - 12, p.centroid.y - 12
    n = math.hypot(cx, cy) or 1
    return cx / n * d, cy / n * d
body = ""
steps = [("SEPARATE", 4, 0), ("ALIGN", 2, 0), ("JOIN", 0, 0), ("CREATE", 0, 1)]
for i, (lab, dx, done) in enumerate(steps):
    ox = 22 + i * 152
    def pp(p, d):
        tx, ty = ovec(p, d)
        p = AF.translate(p, tx, ty)
        return "M" + "L".join(f"{fmt(ox + x * 4.6)} {fmt(34 + y * 4.6)}" for x, y in list(orient(p, 1).exterior.coords)[:-1]) + "Z"
    col = C["orange"] if done else "currentColor"
    body += f'<path fill="{col}" d="{pp(ul, dx)}{pp(lr, dx)}"/>'
    kx, ky = ovec(key, dx * 1.5)
    body += f'<path fill="{C["orange"] if done else C["mute"]}" fill-rule="evenodd" d="{pp(key, dx * 1.5)}M{fmt(ox + (17.3 + kx) * 4.6)} {fmt(34 + (12 + ky) * 4.6)}a{fmt(1.3*4.6)} {fmt(1.3*4.6)} 0 1 0 {fmt(2.6*4.6)} 0a{fmt(1.3*4.6)} {fmt(1.3*4.6)} 0 1 0 {fmt(-2.6*4.6)} 0Z"/>'
    body += f'<text x="{ox + 55}" y="190" text-anchor="middle" {mono} font-size="11" letter-spacing="1.4" fill="currentColor" opacity=".7">{i+1:02d} {lab}</text>'
ILL["l01"] = ill("l01-flat-assembly", body, "L01 flat: SIMPANG separate, align, join, create (draft)", 640, 210)

R = lambda p: p
ulr, lrr, keyr = R(ul), R(lr), R(key)
khole = (18.6, 12, 1.3)

def outward(p, d):
    cx, cy = p.centroid.x - 12, p.centroid.y - 12
    n = math.hypot(cx, cy) or 1
    return AF.translate(p, cx / n * d, cy / n * d)

# L02 wireframe exploded isometric
body = '<g fill="none" stroke="currentColor" stroke-width="1" opacity=".85">'
def wire(p, z, s=9, ox=300, oy=200, depth=1.4):
    o = ""
    pts = list(orient(p, 1).exterior.coords)[:-1]
    for zz in (z, z + depth):
        q = [iso(x, y, zz, s, ox, oy) for x, y in pts]
        o += '<path d="M' + "L".join(f"{a:.1f} {b:.1f}" for a, b in q) + 'Z"/>'
    for x, y in pts:
        a, b = iso(x, y, z, s, ox, oy); c, d = iso(x, y, z + depth, s, ox, oy)
        o += f'<path d="M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}"/>'
    return o
body += wire(outward(ulr, 4), 0, ox=360, oy=230) + wire(outward(lrr, 4), 0, ox=360, oy=230) + wire(keyr, 9, ox=360, oy=230)
body += '</g>'
a_, b_ = iso(khole[0], khole[1], 1.4, 9, 310, 200); c_, d_ = iso(khole[0], khole[1], 9, 9, 310, 200)
body += '' and f'<path d="M{a_:.1f} {b_:.1f}L{c_:.1f} {d_:.1f}" stroke="{C["orange"]}" stroke-width="1" stroke-dasharray="3 4" opacity=".85"/>'
labs = [("WEDGE / 90° TIP", keyr, 10.4, 1), ("SEAM 2U ON 45°", outward(ulr, 4), 1.4, 1), ("PLATE / CHAMFER 4", outward(lrr, 4), 1.4, -1)]
for txt, p, z, sd in labs:
    bx = (max if sd > 0 else min)(p.exterior.coords, key=lambda t: t[0] - t[1])
    X, Y = iso(bx[0], bx[1], z, 9, 360, 230)
    x2 = X + 54 * sd
    anc = "start" if sd > 0 else "end"
    body += f'<path d="M{X+6*sd:.1f} {Y:.1f}H{x2:.1f}" stroke="currentColor" opacity=".4"/><text x="{x2+6*sd:.1f}" y="{Y+4:.1f}" text-anchor="{anc}" {mono} font-size="10" letter-spacing="1" fill="currentColor" opacity=".75">{txt}</text>'
ILL["l02"] = ill("l02-wireframe-exploded", body, "L02 technical wireframe: exploded SIMPANG assembly (draft)", 640, 400)

# L03 matte neutral spatial, exploded in plane
body = ""
for p, z, top in sorted([(outward(ulr, 4), 0, "#3A3A40"), (outward(lrr, 4), 0, "#3A3A40")], key=lambda t: t[0].centroid.x + t[0].centroid.y):
    body += extrude(p, 1.6, top, "#232327", "#2C2C31", 10, 330, 150)
body += extrude(keyr, 1.6, "#55555D", "#26262C", "#2C2C31", 10, 330, 150, z0=5, holes=[khole])
ILL["l03"] = ill("l03-matte-spatial", body, "L03 spatial matte neutral components, exploded (draft)", 640, 400)

# L04 precision machined, assembled; orange only on the key
body = ""
for p in sorted([ulr, lrr], key=lambda q: q.centroid.x + q.centroid.y):
    body += extrude(p, 1.6, "#2C2C31", "#131315", "#1D1D20", 10, 330, 150, edge="#76767C")
body += extrude(keyr, 1.6, C["orange"], C["dk"], "#B54708", 10, 330, 150, z0=0.6, holes=[khole])
ILL["l04"] = ill("l04-machined", body, "L04 signature precision-machined material, assembled (draft)", 640, 400)

data["patterns"] = P
data["illustrations"] = ILL
data["selected"] = SELECTED
with open(os.path.join(ROOT, "data.json"), "w") as f:
    json.dump(data, f, indent=1)
print("candidates", len(data["candidates"]), "primitives", len(data["primitives"]), "icons", len(data["icons"]))
