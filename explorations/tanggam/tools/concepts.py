"""REKA-mail candidate glyphs, primitives and icon family (draft)."""
from tg import *

# ---------------------------------------------------------------- REKA-mail
def tukar():
    a = poly((2, 5), (5, 2), (22, 2), (22, 8), (10, 8), (10, 13), (2, 13))
    return Glyph([a, flip(a)], holes=[(5.5, 5.5, 1.1), (18.5, 18.5, 1.1)])

def laluan():
    return Glyph([plate(2, 2, 22, 22, tl=4, br=4)],
                 cuts=[[(-1, 8), (9, 8), (16, 15), (25, 15)]], w=2.5,
                 holes=[(18.5, 5.5, 1.15), (5.5, 18.5, 1.15)])

def simpul():
    tl = poly((2, 5), (5, 2), (10, 2), (10, 6), (6, 10), (2, 10))
    ds = poly((12, 8.5), (15.5, 12), (12, 15.5), (8.5, 12))
    return Glyph([tl, rot(tl, 90), rot(tl, 180), rot(tl, 270), ds])

def alir():
    rows, h = [], 16 / 3
    for i, x1 in enumerate((10, 13.5, 16.67)):
        y0 = 2 + i * (h + 2)
        y1 = y0 + h
        rows.append(poly((2 + h, y0), (x1 + h, y0), (x1, y1), (2, y1)))
    return Glyph(rows)

def lapis():
    back = plate(2, 2, 16, 16, tl=3).difference(box(6, 6, 30, 30))
    front = plate(8, 8, 22, 22, br=4)
    return Glyph([back, front], holes=[(12, 12, 1.4)])

def pasak():
    sq = plate(2, 2, 22, 22, tl=3, br=3)
    key = poly((12, 7.6), (16.4, 12), (12, 16.4), (7.6, 12))
    return Glyph([sq.difference(grow(key, 2)), key],
                 cuts=[cut([(0, 24), (9, 15)], 2), cut([(15, 9), (24, 0)], 2)],
                 holes=[(12, 12, 1.5)])

def ekor():
    tail = poly((9, 12), (9, 16.5), (15, 18.5), (15, 10))
    left = plate(2, 2, 9, 22, tl=4, bl=2).union(tail)
    right = plate(2, 2, 22, 22, tr=2, br=4).difference(grow(left, 1.75)).intersection(box(10, 0, 24, 24))
    return Glyph([left, right], holes=[(5.5, 7, 1.15), (18.5, 5.5, 1.15)])

def kancing():
    return Glyph([plate(2, 2, 22, 22, tl=4, br=4)],
                 cuts=[[(-1, 15), (4, 15), (9, 10), (14, 15), (19, 10), (25, 10)]], w=2.2,
                 holes=[(18.5, 18.2, 1.15), (5.5, 5.8, 1.15)])

def bilah():
    return Glyph([plate(2, 2, 22, 22, tr=6, bl=6)],
                 cuts=[cut([(7, 17), (17, 7)], 2.5)],
                 holes=[(7.5, 7.5, 2.1)])

def terima():
    left = plate(2, 2, 15, 15, tl=4).difference(box(8.5, 5.5, 30, 12))
    right = unary_union([plate(17, 2, 22, 22, tr=2, br=4), plate(2, 17, 22, 22, bl=2, br=4), box(10, 7, 18, 10.5)])
    return Glyph([rot(left, 90), rot(right, 90)])

def simpang():
    return Glyph([plate(2, 2, 22, 22, tl=3, bl=3)],
                 cuts=[[(-2, 12), (10, 12), (22, 0)], [(10, 12), (22, 24)]],
                 holes=[(18.6, 12, 1.15)])

def piksel():
    return Glyph([pixels([
        "######..",
        "######..",
        "##......",
        "##.##.##",
        "##.##.##",
        "......##",
        "..######",
        "..######",
    ])])

def jari():
    return Glyph([plate(2, 4, 22, 20, tl=4, br=4)],
                 cuts=[[(11, -1), (11, 8), (14, 8), (14, 12), (10, 12), (10, 16), (13, 16), (13, 25)]],
                 w=1.75, holes=[(5.6, 15.8, 1.1), (18.4, 8.2, 1.1)])

def susun():
    return Glyph([plate(2, 2, 22, 22, tl=5, br=5)],
                 cuts=[cut([(4.5, 12.5), (12.5, 4.5)], 2.2),
                       cut([(7.5, 16.5), (16.5, 7.5)], 2.2),
                       cut([(11.5, 19.5), (19.5, 11.5)], 2.2)])

def keping():
    big = plate(2, 2, 22, 22, tl=4).difference(poly((11, 24), (24, 24), (24, 11)).buffer(0))
    big = big.difference(grow(poly((13, 22), (22, 22), (22, 13)), 2))
    small = poly((13.5, 22), (22, 22), (22, 13.5))
    return Glyph([big, small], holes=[(5.8, 5.8, 1.15), (18.2, 5.8, 1.15), (5.8, 18.2, 1.15)])

CANDIDATES = [
    # id, name, english, metaphor, function fn, rationale, provenance
    ("01", "PASAK", "Key / peg", "Link", pasak,
     "Two plates locked by one keyed piece on the diagonal. The pasak is the peg that holds a joint without glue: one message holding two parties together.",
     "Plate 20u, chamfer 3 (tl, br). Diagonal gap 2u on the 45-degree axis shared with the official Scalpel. Key: diamond 9u, 1.5u clearance, 1.5r registration hole."),
    ("02", "LALUAN", "Route", "Route", laluan,
     "A routed channel milled through a single plate: the path a message takes, shown as negative space.",
     "Plate 20u, chamfer 4 (tl, br). Channel 2.5u, 90/45/90 route. Two 1.15r holes on the opposite diagonal."),
    ("03", "EKOR", "Dovetail", "Exchange", ekor,
     "A dovetail tenon seated in its socket: a fit that only works one way, like a reply to the right sender.",
     "Left plate 7u with a dovetail of 5u neck widening to 10u, set below centre; 1.75u clearance; chamfers 4 and 2; two 1.15r holes."),
    ("04", "TERIMA", "Receive", "Exchange", terima,
     "Mortise and tenon. One part opens, the other enters: send and receive as one assembly.",
     "13u plate with a 6.5u mortise; L-frame 5u with a 3.5u tenon; 2u gaps, 1.5u clearance at the tenon end."),
    ("05", "SIMPUL", "Node", "Hub", simpul,
     "Four plates converge on one keyed node: many inboxes, one exchange point.",
     "Four identical 8u corner plates (rotated 90 degrees), 45-degree inner cuts, 7u diamond key, 3.2u clearance."),
    ("06", "BILAH", "Blade", "Route", bilah,
     "A single plate pierced by a 45-degree slot and one registration hole. The slot runs on the Scalpel axis: discovery, delivered.",
     "Plate 20u, chamfer 6 (tr, bl), slot 2.5u x 14u with bridges, 2.1r hole. Fewest parts of the set."),
    ("07", "TUKAR", "Exchange", "Exchange", tukar,
     "Two identical L-plates turned 180 degrees: equal parties, an S-shaped channel of exchange between them.",
     "Revision of glyph-study 01: L-plate 20x11u, legs 6u and 8u, 180-degree symmetry, 1.1r holes."),
    ("08", "KANCING", "Clasp", "Link", kancing,
     "Two halves of one plate whose teeth only close one way: a clasp that holds a conversation shut until it is opened.",
     "Plate 20u chamfer 4 (tl, br); 2.2u seam of 45-degree teeth, 5u pitch; two 1.15r holes."),
    ("09", "LAPIS", "Layer", "Layer", lapis,
     "A plate in front of a plate: context stacked behind the current message.",
     "Back L 14u with 4u leg, front plate 14u chamfer 4 br, 2u gap, 1.4r hole at the shared centre."),
    ("10", "ALIR", "Flow", "Flow", alir,
     "Three plates leaning on the 45-degree axis, each longer than the last: directed progression.",
     "Rows 5.33u with 2u gaps; parallelogram lean 45 degrees; lengths 8, 11.5, 14.7u. Echoes the public-stripe hatch."),
    ("11", "SIMPANG", "Junction", "Hub", simpang,
     "A plate split at a Y junction: one inbound path, two outbound, a wedge in the middle.",
     "Plate 20u, chamfer 3 (tl, bl), Y gap 2u from mid-left to both right corners, 1.15r hole in the wedge."),
    ("12", "JARI", "Finger joint", "Link", jari,
     "A finger joint: two plates meshed along a stepped seam, the strongest ordinary join in the workshop.",
     "Plate 20x16u, chamfer 4 (tl, br), stepped seam 1.75u, two 1.1r holes."),
    ("13", "SUSUN", "Arrange", "Layer", susun,
     "Three slots on the 45-degree axis inside one plate: messages put in order. A cousin of the Meniscus hatch.",
     "Plate 20u, chamfer 5 (tl, br), three 2.2u slots of 11.3u, 12.7u and 11.3u."),
    ("14", "KEPING", "Piece", "Exchange", keping,
     "A big plate and a small wedge that completes it: the part that was missing arrives.",
     "Plate 20u chamfer 4 tl; 8.5u wedge removed with 2u clearance; three 1.15r holes."),
    ("15", "PIKSEL", "Pixel", "Exchange", piksel,
     "Two pixel brackets pass a 2x2 packet between them. Built for LED, loader and 16px use.",
     "8x8 pixel matrix in the 20u live area (2.5u modules), 1-module gaps."),
]

# ---------------------------------------------------------------- primitives
def _p(*solids, cuts=(), holes=(), w=2):
    return Glyph(list(solids), cuts=cuts, holes=holes, w=w)

PRIMITIVES = [
    ("BLOK", "Block", "The base plate. Rectangle, optionally chamfered.", lambda: _p(plate(4, 6, 20, 18))),
    ("SERONG", "Chamfer", "45-degree corner cut: 2u minor, 4u major, 6u signature.", lambda: _p(plate(4, 4, 20, 20, tl=2, tr=4, br=6))),
    ("BAJI", "Wedge", "Right-angle triangle on the 45-degree axis.", lambda: _p(poly((4, 20), (20, 20), (20, 4)))),
    ("PUTING", "Tenon", "A tongue that enters a socket.", lambda: _p(plate(3, 7, 14, 17, tl=2, bl=2).union(box(13, 9.5, 21, 14.5)))),
    ("LUBANG", "Socket", "The opening a tenon enters.", lambda: _p(plate(4, 4, 20, 20, tr=3, br=3).difference(box(-1, 9, 12, 15)))),
    ("KAIT", "Hook", "A bar that turns back on itself.", lambda: _p(poly((4, 6), (20, 6), (20, 18), (14, 18), (14, 11), (4, 11)))),
    ("PASAK", "Key", "A small piece that locks two others.", lambda: _p(poly((12, 5), (19, 12), (12, 19), (5, 12)), holes=[(12, 12, 1.6)])),
    ("EKOR", "Dovetail", "A tenon that widens: locks in one direction.", lambda: _p(plate(4, 4, 20, 9).union(poly((9, 9), (15, 9), (18, 20), (6, 20))))),
    ("CELAH", "Gap", "The stencil gap: 2u standard, 1.5u clearance, 2.5u channel.", lambda: _p(plate(4, 4, 20, 20), cuts=[[(12, 0), (12, 24)]])),
    ("JAMBATAN", "Bridge", "Material left in a slot so the plate stays one piece.", lambda: _p(plate(4, 6, 20, 18), cuts=[cut([(6, 12), (10.5, 12)]), cut([(13.5, 12), (18, 12)])])),
    ("ALUR", "Rail", "A long, notched bar for edges and dividers.", lambda: _p(poly((2, 10), (8, 10), (10, 8), (16, 8), (18, 10), (22, 10), (22, 14), (2, 14)))),
    ("TAKUK", "Notch", "A 45-degree bite that marks alignment.", lambda: _p(plate(4, 6, 20, 18).difference(poly((9, 5), (15, 5), (12, 9))))),
    ("RUJUK", "Registration hole", "The only curve: a hole that says where parts align.", lambda: _p(plate(4, 4, 20, 20, tl=3, br=3), holes=[(8, 8, 1.6), (16, 16, 1.6)])),
    ("CELAH SERONG", "Slot", "A 45-degree slot with bridges, on the Scalpel axis.", lambda: _p(plate(4, 4, 20, 20), cuts=[cut([(7.5, 16.5), (16.5, 7.5)], 2.5)])),
    ("GARIS", "Hatch", "Parallel 45-degree bars, from the public stripe.", lambda: _p(*[poly((4 + i * 5, 18), (8 + i * 5, 6), (11 + i * 5, 6), (7 + i * 5, 18)) for i in range(3)])),
    ("PIKSEL", "Pixel module", "2.5u module for pixel glyphs (8x8 in the live area).", lambda: _p(pixels(["........", ".##..##.", ".##..##.", "........", "...##...", "...##...", ".##..##.", ".##..##."]))),
]

# ---------------------------------------------------------------- app family (illustrative)
def ic_drive():   # store: three trays, one keyed
    t = [plate(3, 3 + i * 6.67, 21, 3 + i * 6.67 + 4.67, tl=2 if i == 0 else 0, br=2 if i == 2 else 0) for i in range(3)]
    return Glyph(t, holes=[(17.5, 12.33, 1.0)])

def ic_docs():    # page plate with rails, folded corner as chamfer
    return Glyph([plate(4, 2, 20, 22, tr=6)], cuts=[cut([(7, 11), (17, 11)], 2), cut([(7, 15.5), (17, 15.5)], 2), cut([(7, 6.5), (11.5, 6.5)], 2)])

def ic_calendar():  # 3x3 modules, one keyed
    cells = []
    for r in range(3):
        for c in range(3):
            x, y = 3 + c * 6.5, 3 + r * 6.5
            cells.append(plate(x, y, x + 5, y + 5, tl=1.5 if (r, c) == (0, 0) else 0, br=1.5 if (r, c) == (2, 2) else 0))
    g = Glyph(cells[:4] + cells[5:], holes=[])
    key = poly((12, 9.5), (14.5, 12), (12, 14.5), (9.5, 12))
    return Glyph(cells[:4] + cells[5:] + [key])

def ic_chat():    # two offset plates with 45-degree tails
    a = poly((2, 4), (16, 4), (16, 13), (8, 13), (5, 16), (5, 13), (2, 13))
    b = poly((10, 15), (22, 15), (22, 22) , (19, 22), (19, 22), (10, 22))
    b = poly((18, 8), (22, 8), (22, 17), (19, 17), (19, 20), (16, 17), (8, 17), (8, 15), (18, 15))
    return Glyph([a, b])

def ic_tasks():   # rails with one completed key
    rows = [plate(9, 3 + i * 7, 21, 7 + i * 7) for i in range(3)]
    marks = [plate(3, 3, 7, 7, tl=1.5), poly((3, 12), (5, 10), (7, 12), (5, 14)), plate(3, 17, 7, 21)]
    return Glyph(rows + marks)

def ic_meet():    # two plates facing, aperture between
    a = plate(2, 5, 14, 19, tl=3, bl=3)
    b = poly((16, 12), (22, 6), (22, 18))
    return Glyph([a, b], holes=[(8, 12, 2.2)])

def ic_hub():     # four plates around a hole
    q = plate(3, 3, 10.5, 10.5, tl=3)
    return Glyph([q, rot(q, 90), rot(q, 180), rot(q, 270)])

def ic_notes():   # plate with diagonal slot (pencil-free)
    return Glyph([plate(3, 3, 21, 21, br=6)], cuts=[cut([(6, 10), (13, 10)], 2), cut([(6, 14.5), (11, 14.5)], 2)], holes=[(16.5, 7.5, 1.5)])

ICONS = [
    ("mail", "Mail", None),  # SIMPANG final (owner choice), filled at build time
    ("drive", "Drive", ic_drive),
    ("docs", "Docs", ic_docs),
    ("calendar", "Calendar", ic_calendar),
    ("chat", "Chat", ic_chat),
    ("tasks", "Tasks", ic_tasks),
    ("meet", "Meet", ic_meet),
    ("hub", "Hub", ic_hub),
]
