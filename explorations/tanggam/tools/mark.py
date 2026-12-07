"""Build the REKA-mail mark set from the refined SIMPANG (owner choice, 7 December 2026).

python3 -I tools/mark.py   (from explorations/tanggam/)
Writes reka-mail/*.svg and reka-mail/spec.json. Exploration status until the
owner approves integration; nothing is written to assets/.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from tg import fmt, metrics, Glyph, pixels
from simpang import final, VARIANTS
from shapely.geometry import box

OUT = os.path.join(ROOT, "reka-mail")
os.makedirs(OUT, exist_ok=True)
G = final()
D = G.path(True)
DS = G.path(False)
NOTE = "REKA-mail mark (SIMPANG), selected by the owner on 7 December 2026. Exploration file until integration into the brand kit is approved."


def w(name, s):
    open(os.path.join(OUT, name), "w").write(s)


def svg(body, title, vb="0 0 24 24", size=None):
    sz = f' width="{size}" height="{size}"' if size else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{sz} role="img" aria-labelledby="t d">'
            f'<title id="t">{title}</title><desc id="d">{NOTE}</desc>{body}</svg>\n')


# mono and colour builds
w("reka-mail-mark.svg", svg(f'<path fill="currentColor" fill-rule="evenodd" d="{D}"/>', "REKA-mail mark", size=24))
w("reka-mail-mark-small.svg", svg(f'<path fill="currentColor" d="{DS}"/>', "REKA-mail mark, 16 to 24 px build (circle removed)", size=16))
for k, col, lab in [("orange", "#FB9800", "orange"), ("ink", "#1D1D1D", "ink"), ("black", "#0B0B0C", "near-black"), ("white", "#FFFFFF", "white"), ("secondary", "#E65D01", "secondary orange")]:
    w(f"reka-mail-mark-{k}.svg", svg(f'<path fill="{col}" fill-rule="evenodd" d="{D}"/>', f"REKA-mail mark, {lab}", size=24))

# tiles (authored: product-header cut 28% top-right; glyph at 60%)
TILE = "M0 0H17.28L24 6.72V24H0Z"
for k, bg, fg in [("dark", "#0B0B0C", "#FB9800"), ("light", "#F7F6F3", "#1D1D1D"), ("orange", "#FB9800", "#0B0B0C")]:
    w(f"reka-mail-tile-{k}.svg", svg(f'<path fill="{bg}" d="{TILE}"/><g transform="translate(4.8 4.8) scale(.6)"><path fill="{fg}" fill-rule="evenodd" d="{D}"/></g>', f"REKA-mail app tile, {k}", size=96))
# OS-ready full-bleed square for platforms that apply their own mask (no authored cut)
w("reka-mail-tile-os.svg", svg(f'<rect width="24" height="24" fill="#0B0B0C"/><g transform="translate(4.8 4.8) scale(.6)"><path fill="#FB9800" fill-rule="evenodd" d="{D}"/></g>', "REKA-mail app icon source for OS masks", size=1024))
# favicon: glyph fills 20u of 24u, on a near-black square so it reads on any browser tab
w("reka-mail-favicon.svg", svg(f'<rect width="24" height="24" fill="#0B0B0C"/><path fill="#FB9800" d="{DS}"/>', "REKA-mail favicon", size=32))

# pixel build (8 x 8), sampled from the mark at 50% cover
n, m = 8, 20 / 8
rows = ["".join("#" if G.solid.intersection(box(2 + c * m, 2 + r * m, 2 + (c + 1) * m, 2 + (r + 1) * m)).area / (m * m) > 0.5 else "." for c in range(n)) for r in range(n)]
PX = Glyph([pixels(rows)]).path()
w("reka-mail-pixel.svg", svg(f'<path fill="currentColor" d="{PX}"/>', "REKA-mail pixel build, 8 x 8", size=24))

# construction sheet
mono = "font-family=\"JetBrains Mono, ui-monospace, monospace\""
grid = "".join(f'<path d="M{i} 0V24M0 {i}H24"/>' for i in range(25))
ann = f'''<rect width="24" height="24" fill="#0B0B0C"/>
<g stroke="#F1F1F0" stroke-width=".03" opacity=".25">{grid}</g>
<rect x="2" y="2" width="20" height="20" fill="none" stroke="#FB9800" stroke-width=".06" stroke-dasharray=".35 .25"/>
<path fill="#26262C" fill-rule="evenodd" stroke="#F1F1F0" stroke-width=".05" d="{D}"/>
<g stroke="#FB9800" stroke-width=".07" fill="none">
 <path d="M12 12L22 2M12 12L22 22" stroke-dasharray=".3 .2"/>
 <circle cx="12" cy="12" r=".35" fill="#FB9800"/>
 <path d="M2 10.75V13.25M1.4 10.75H2.6M1.4 13.25H2.6"/>
 <path d="M18 2L22 6" stroke-width=".12"/><path d="M2 6L6 2" stroke-width=".12"/><path d="M2 18L6 22" stroke-width=".12"/><path d="M18 22L22 18" stroke-width=".12"/>
</g>
<g {mono} font-size=".62" fill="#F1F1F0">
 <text x="2" y="1.35">LIVE AREA 20U · INSET 2U</text>
 <text x="12.6" y="11.75" fill="#FB9800">JUNCTION 12,12</text>
 <text x="2.3" y="15.2" opacity=".85">CHANNEL 2.5U</text>
 <text x="15.2" y="1.35" fill="#FB9800">CHAMFER 4U ×4</text>
 <text x="14.6" y="23.4" opacity=".85">SEAMS 2U AT 45°</text>
 <text x="15.9" y="15.6" fill="#FB9800">R1.3 CIRCLE</text>
</g>'''
w("reka-mail-construction.svg", svg(ann, "REKA-mail construction sheet", vb="0 0 24 24", size=480))

# clear space and minimum size
cs = f'''<rect width="36" height="36" fill="#0B0B0C"/>
<rect x="3" y="3" width="30" height="30" fill="none" stroke="#FB9800" stroke-width=".1" stroke-dasharray=".4 .3"/>
<rect x="8" y="8" width="20" height="20" fill="none" stroke="#F1F1F0" stroke-width=".05" opacity=".5"/>
<g transform="translate(6 6)"><path fill="#FB9800" fill-rule="evenodd" d="{D}"/></g>
<g stroke="#FB9800" stroke-width=".08"><path d="M3 18H8M28 18H33M18 3V8M18 28V33"/></g>
<g {mono} font-size=".9" fill="#F1F1F0" opacity=".85"><text x="3" y="2.2">CLEAR SPACE X = 1/4 MARK WIDTH</text><text x="3" y="35.2">MIN 16 PX · TILE MIN 24 PX</text><text x="4" y="17.4" fill="#FB9800">X</text></g>'''
w("reka-mail-clearspace.svg", svg(cs, "REKA-mail clear space and minimum size", vb="0 0 36 36", size=360))

ps = G.pieces()
spec = dict(
    name="SIMPANG", meaning="Junction: one inbound channel, two outbound routes, three fitted parts",
    grid=24, live_inset=2, chamfer="4u major on all four corners", inbound_channel=2.5, outbound_seams=2.0,
    junction=[12, 12], exits="Seams leave at 45 degrees and cross the top-right and bottom-right chamfers at right angles: no acute corners",
    holes="One r1.3u registration circle in the wedge at 18.6,12 (owner's choice); removed in the 16 to 24 px build and the favicon",
    parts=len(ps), metrics=metrics(G), pixel=rows,
    clear_space="X = 1/4 of the mark width on every side", min_size="16 px glyph; 24 px tile",
    colourways=["#FB9800 on #0B0B0C (default)", "#F1F1F0 or #FFFFFF on #0B0B0C", "#1D1D1D on #F7F6F3", "#0B0B0C on #FB9800 (tile)", "#E65D01 on #F7F6F3 (24 px and up)"],
    variants=[dict(k=k, name=n, d=f().path(), m=metrics(f())) for k, n, f in VARIANTS],
    d=D, ds=DS, pixel_d=PX,
)
json.dump(spec, open(os.path.join(OUT, "spec.json"), "w"), indent=1)
print("reka-mail:", sorted(os.listdir(OUT)))
