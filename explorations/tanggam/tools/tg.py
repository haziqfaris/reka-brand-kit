"""TANGGAM geometry kit (draft v0.2).

Every glyph is built on a 24-unit grid from the same few operations:
plate (chamfered block), poly (free 45/90 polygon), cut (stencil gap of a
fixed width), notch (subtraction), hole (registration hole). This file is
the provenance of every candidate, icon and pattern in this exploration.
Requires: shapely >= 2.0 (dev only; outputs are committed SVGs).
"""
from shapely.geometry import Polygon, LineString, Point, box, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity

GRID = 24
GAP = 2.0          # default stencil gap (units)
MIT = dict(cap_style="flat", join_style="mitre", mitre_limit=6)


def plate(x0, y0, x1, y1, tl=0, tr=0, br=0, bl=0):
    """Rectangle with 45-degree chamfers on chosen corners."""
    p = []
    p += [(x0, y0 + tl), (x0 + tl, y0)] if tl else [(x0, y0)]
    p += [(x1 - tr, y0), (x1, y0 + tr)] if tr else [(x1, y0)]
    p += [(x1, y1 - br), (x1 - br, y1)] if br else [(x1, y1)]
    p += [(x0 + bl, y1), (x0, y1 - bl)] if bl else [(x0, y1)]
    return Polygon(p)


def poly(*pts):
    return Polygon(pts)


def cut(pts, w=GAP):
    """A stencil gap: a polyline swept to width w with mitred joins."""
    return LineString(pts).buffer(w / 2, **MIT)


def grow(g, d):
    return g.buffer(d, **MIT)


def rot(g, deg, c=(12, 12)):
    return affinity.rotate(g, deg, origin=c)


def flip(g):
    """Point reflection through the grid centre (180-degree rotation)."""
    return affinity.rotate(g, 180, origin=(12, 12))


class Glyph:
    def __init__(self, solids, cuts=(), holes=(), w=GAP):
        g = unary_union(list(solids))
        cs = [c if hasattr(c, "geom_type") else cut(c, w) for c in cuts]
        if cs:
            g = g.difference(unary_union(cs))
        self.solid = g.buffer(0)
        self.holes = list(holes)  # (cx, cy, r)

    @property
    def geom(self):
        g = self.solid
        for cx, cy, r in self.holes:
            g = g.difference(Point(cx, cy).buffer(r, 64))
        return g

    def pieces(self):
        g = self.solid
        return list(g.geoms) if isinstance(g, MultiPolygon) else [g]

    def path(self, holes=True):
        def ring(coords):
            pts = list(coords)[:-1]
            s = "M" + " ".join(f"{fmt(x)} {fmt(y)}" for x, y in pts[:1])
            s += "".join(f"L{fmt(x)} {fmt(y)}" for x, y in pts[1:])
            return s + "Z"
        out = []
        for p in self.pieces():
            p = p.simplify(0.001)
            out.append(ring(p.exterior.coords))
            out += [ring(i.coords) for i in p.interiors]
        if holes:
            for cx, cy, r in self.holes:
                out.append(f"M{fmt(cx - r)} {fmt(cy)}a{fmt(r)} {fmt(r)} 0 1 0 {fmt(2*r)} 0a{fmt(r)} {fmt(r)} 0 1 0 {fmt(-2*r)} 0Z")
        return "".join(out)


def fmt(v):
    v = round(v, 2)
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pixels(rows, x0=2, y0=2, size=20):
    """Pixel glyph: rows of '#'/'.' mapped into the live area."""
    n = len(rows)
    m = size / n
    cells = [box(x0 + c * m, y0 + r * m, x0 + (c + 1) * m, y0 + (r + 1) * m)
             for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"]
    return unary_union(cells)


# ---------------------------------------------------------------- metrics
def metrics(gl, holes=True):
    g = gl.geom if holes else gl.solid
    ps = list(g.geoms) if isinstance(g, MultiPolygon) else [g]
    gaps = [a.distance(b) for i, a in enumerate(ps) for b in ps[i + 1:]]
    # internal counters / holes count as gaps too
    for p in ps:
        for r in p.interiors:
            pr = Polygon(r)
            lo, hi = 0.0, 12.0
            for _ in range(30):
                mid = (lo + hi) / 2
                if pr.buffer(-mid).is_empty:
                    hi = mid
                else:
                    lo = mid
            gaps.append(2 * lo)
    min_gap = min(gaps) if gaps else None
    # min solid feature: smallest t where morphological opening loses >1.5% area
    a0 = g.area
    t = 0.25
    while t < 12:
        o = g.buffer(-t / 2, **MIT).buffer(t / 2, **MIT)
        if a0 - o.area > 0.015 * a0:
            break
        t += 0.25
    minx, miny, maxx, maxy = g.bounds
    return dict(pieces=len(ps), min_gap=round(min_gap, 2) if min_gap else None,
                min_feature=round(t - 0.25, 2), ink=round(a0 / (20 * 20), 3),
                bounds=[round(v, 2) for v in (minx, miny, maxx, maxy)])
