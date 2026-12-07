"""SIMPANG refinement studies for the REKA-mail mark (owner choice, 7 Dec 2026)."""
from tg import *

def v1():  # round-2 candidate as reviewed
    return Glyph([plate(2, 2, 22, 22, tl=3, bl=3)],
                 cuts=[[(-2, 12), (10, 12), (22, 0)], [(10, 12), (22, 24)]], holes=[(18.6, 12, 1.15)])

def v2():  # major chamfers, junction at 9, wedge tip cut flat
    return Glyph([plate(2, 2, 22, 22, tl=4, bl=4)],
                 cuts=[[(-2, 12), (9, 12), (21, 0)], [(9, 12), (21, 24)],
                       poly((9, 10), (12.5, 10), (12.5, 14), (9, 14))],
                 holes=[(18, 12, 1.3)])

def v3():  # inbound channel 2.5u, branches seam 2u, wedge right edge with tr/br minor chamfers
    base = plate(2, 2, 22, 22, tl=4, bl=4, tr=2, br=2)
    return Glyph([base], cuts=[cut([(-2, 12), (10, 12)], 2.5), cut([(10, 12), (22, 0)], 2), cut([(10, 12), (22, 24)], 2)],
                 holes=[(18.4, 12, 1.3)])

def v4():  # wedge becomes the key: clearance around it, signature hole
    base = plate(2, 2, 22, 22, tl=4, bl=4)
    wedge = poly((12.5, 12), (22, 2.5), (22, 21.5))
    rest = base.difference(grow(wedge, 2)).difference(cut([(-2, 12), (12, 12)], 2.5))
    return Glyph([rest, wedge], holes=[(18.6, 12, 1.5)])

def v5():  # rising-diagonal lead: junction low-left, branches on 45 and 90 (asymmetric)
    return Glyph([plate(2, 2, 22, 22, tl=4, br=4)],
                 cuts=[[(-2, 14), (8, 14), (20, 2)], [(8, 14), (25, 14)]], holes=[(18.2, 18.2, 1.3), (5.8, 5.8, 1.3)])

def v6():  # final candidate: v3 junction, wedge tip flattened 1u, hole on the inbound axis
    base = plate(2, 2, 22, 22, tl=4, bl=4)
    return Glyph([base], cuts=[cut([(-2, 12), (9.5, 12)], 2.5), cut([(9.5, 12), (21.5, 0)], 2), cut([(9.5, 12), (21.5, 24)], 2),
                               poly((9.5, 10.75), (11.5, 10.75), (11.5, 13.25), (9.5, 13.25))],
                 holes=[(17.8, 12, 1.35)])

def oct_(holes=(), ch=(4, 4, 4, 4), j=12, cin=2.5, cout=2.0, tip=0):
    tl, tr, br, bl = ch
    base = plate(2, 2, 22, 22, tl=tl, tr=tr, br=br, bl=bl)
    cuts = [cut([(-2, 12), (j, 12)], cin), cut([(j, 12), (j + 14, -2)], cout), cut([(j, 12), (j + 14, 26)], cout)]
    if tip:
        cuts.append(box(j, 12 - cin / 2, j + tip, 12 + cin / 2))
    return Glyph([base], cuts=cuts, holes=list(holes))

def g1(): return oct_()
def g2(): return oct_(holes=[(6.2, 6.8, 1.3), (6.2, 17.2, 1.3)])
def g3(): return oct_(holes=[(18.6, 12, 1.3)], tip=1.5)
def g4(): return oct_(ch=(4, 4, 4, 4), cin=2.5, cout=2.5)
def g5(): return oct_(holes=[(6.2, 6.8, 1.3)], ch=(6, 4, 4, 2))

def final():  # owner: bring the circle back in the wedge (7 Dec 2026)
    return oct_(holes=[(18.6, 12, 1.3)])

def pix():  # 8x8 pixel build for LED/loader use
    return Glyph([pixels([
        "####..##",
        "###..###",
        "##..##.#",
        "...####.",
        "...####.",
        "##..##.#",
        "###..###",
        "####..##",
    ])])

VARIANTS = [("A", "Round 2 as reviewed", v1), ("B", "Major chamfers, flat wedge tip", v2), ("C", "Channel in, seams out", v3),
            ("D", "Wedge as a separate key", v4), ("E", "Asymmetric, rising diagonal", v5), ("F", "Refined", v6), ("G", "Octagon, perpendicular exits", g1), ("H", "G with two holes", g2), ("I", "G, tip flat, wedge hole", g3), ("J", "G, all channels 2.5u", g4), ("K", "G, signature cut tl, one hole", g5), ("L", "Final: G with the wedge circle", final), ("P", "Pixel 8x8", pix)]
