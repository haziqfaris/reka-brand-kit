"""Build explorations/tanggam/gallery.html (self-contained review gallery).

python3 -I tools/gallery.py   (after build.py and validate.py)
Uses only official REKA assets (unaltered, embedded as data URIs), the
exploration's own generated geometry, Poppins and JetBrains Mono.
"""
import base64, json, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(ROOT))
D = json.load(open(os.path.join(ROOT, "data.json")))
V = json.load(open(os.path.join(ROOT, "validation.json"))) if os.path.exists(os.path.join(ROOT, "validation.json")) else None


def b64(path):
    return "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(REPO, path), "rb").read()).decode()


MARK = b64("assets/reka-mark.svg")
LOCKUP = b64("assets/reka-lockup.svg")
STRIPE = b64("assets/reka-pubstripe-tile.svg")
SCALPEL = b64("assets/reka-scalpel.svg")
esc = html.escape
MK = json.load(open(os.path.join(ROOT, "reka-mail", "spec.json")))
def inline(path):
    s = open(os.path.join(ROOT, path)).read()
    return s.replace("<svg ", '<svg class="inl" ', 1)

# ------------------------------------------------------------------ symbols
syms = []
for c in D["candidates"]:
    syms.append(f'<symbol id="c{c["id"]}" viewBox="0 0 24 24"><path fill-rule="evenodd" d="{c["d"]}"/></symbol>')
    syms.append(f'<symbol id="s{c["id"]}" viewBox="0 0 24 24"><path fill-rule="evenodd" d="{c["ds"]}"/></symbol>')
for p in D["primitives"]:
    syms.append(f'<symbol id="p-{p["file"].split("/")[-1][:-4]}" viewBox="0 0 24 24"><path fill-rule="evenodd" d="{p["d"]}"/></symbol>')
for i in D["icons"]:
    syms.append(f'<symbol id="i-{i["key"]}" viewBox="0 0 24 24"><path fill-rule="evenodd" d="{i["d"]}"/></symbol>')
    syms.append(f'<symbol id="is-{i["key"]}" viewBox="0 0 24 24"><path fill-rule="evenodd" d="{i["ds"]}"/></symbol>')
syms.append(f'<symbol id="mk" viewBox="0 0 24 24"><path fill-rule="evenodd" d="{MK["d"]}"/></symbol>')
syms.append(f'<symbol id="mks" viewBox="0 0 24 24"><path d="{MK["ds"]}"/></symbol>')
syms.append(f'<symbol id="mkp" viewBox="0 0 24 24"><path d="{MK["pixel_d"]}"/></symbol>')
for v in MK["variants"]:
    syms.append(f'<symbol id="v-{v["k"]}" viewBox="0 0 24 24"><path fill-rule="evenodd" d="{v["d"]}"/></symbol>')
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(syms) + "</svg>"

# pasak parts for the motion demo
import sys
sys.path.insert(0, HERE)
from simpang import final as simpang_final
from tg import fmt
from shapely.geometry.polygon import orient
_ps = simpang_final().pieces()
key = max(_ps, key=lambda p: p.centroid.x)
plate_a = min(_ps, key=lambda p: p.centroid.y)
plate_b = max(_ps, key=lambda p: p.centroid.y)
def pd(p):
    return "M" + "L".join(f"{fmt(x)} {fmt(y)}" for x, y in list(orient(p, 1).exterior.coords)[:-1]) + "Z"
KEYD = pd(key) + "M17.3 12a1.3 1.3 0 1 0 2.6 0a1.3 1.3 0 1 0 -2.6 0Z"
MOTION_SVG = f'''<svg class="asm" viewBox="-2 -2 28 28" role="img" aria-label="SIMPANG assembly: three plates join around a junction">
<g class="pa"><path d="{pd(plate_a)}"/></g><g class="pb"><path d="{pd(plate_b)}"/></g>
<g class="pk"><path fill-rule="evenodd" d="{KEYD}"/></g></svg>'''

# ------------------------------------------------------------------ contrast
def lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)
def cr(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

WAYS = [
    ("od", "Orange on near-black", "#FB9800", "#0B0B0C", "Default for internal, brand, splash and app tiles"),
    ("wd", "Ink on near-black", "#F1F1F0", "#0B0B0C", "Mono on dark; system tray and single-colour UI"),
    ("il", "Ink on light", "#1D1D1D", "#F7F6F3", "Public, light-first surfaces"),
    ("do", "Near-black on orange", "#0B0B0C", "#FB9800", "Small accent tiles only (10% rule)"),
    ("sl", "Secondary orange on light", "#E65D01", "#F7F6F3", "Orange on light, where a coloured glyph is needed"),
    ("ol", "Orange on light (not advised)", "#FB9800", "#F7F6F3", "Fails 3:1 for graphics: do not use for the glyph"),
]
way_rows = "".join(
    f'<tr><td><span class="sw" style="background:{bg}"><svg viewBox="0 0 24 24" style="fill:{fg}"><use href="#c01"/></svg></span></td>'
    f'<td>{n}</td><td class="num">{cr(fg, bg):.1f}:1</td><td>{"Pass" if cr(fg, bg) >= 3 else "Fail"}</td><td>{u}</td></tr>'
    for k, n, fg, bg, u in WAYS)
WAYJS = json.dumps([dict(k=k, n=n, fg=fg, bg=bg) for k, n, fg, bg, u in WAYS[:5]])

# ------------------------------------------------------------------ static tables
RECON = [
    ("Canon", "Master mark, Meniscus, Scalpel, Lightning, lambda wordmark", "assets/*.svg, brand-guidelines.html #logo-*", "Untouched. Never redrawn, recoloured or used as a glyph part."),
    ("Canon", "Orange #FB9800 at about 10%, near-black #0B0B0C, light #F7F6F3, state tokens 1.1.0", "ai-docs/reka-colors.md, tokens/", "Every glyph and tile uses these values only."),
    ("Canon", "Poppins and JetBrains Mono only", "ai-docs/reka-typography.md", "No new typeface. Stencil lettering stays a reference, not a font."),
    ("Canon", "Chamfer 7/9/12 px, 24 px top-right frame, no border-radius", "ai-docs/reka-design-language.md", "Glyph chamfers are symbol geometry, not UI corners. The gallery uses the UI tiers."),
    ("Canon", "Explode and assemble to reveal structure; boot, don't bounce", "brand-guidelines.html #motion", "Tanggam assembly motion is this existing principle, made specific."),
    ("Canon", "Product marks: reserved slots, division colour, sit beside the master", "brand-guidelines.html #product-marks", "REKA-mail would be the first entry in this slot system."),
    ("Canon", "Product tile: square with a 28% top-right cut", "ai-docs/reka-ui-components.md (sidebar brand header)", "Reused as the authored REKA app tile."),
    ("Conflict", "“Reuse these [HUD primitives], don't invent new ones”", "brand-guidelines.html #motifs", "Tanggam adds primitives. Needs your decision before it enters the kit."),
    ("Conflict", "Light background #EDEFF2 (page) vs #F7F6F3 (docs)", "guide/01-reconciliation.md V2", "#F7F6F3 used, as reconciliation says."),
    ("Conflict", "HUD spin 46s (page) vs 12s (docs)", "guide/01-reconciliation.md V3", "No new perpetual motion proposed; assembly plays once."),
    ("Open", "Is REKA-mail a product, and which colour family?", "guide/07-open-questions.md (new)", "Shown in REKA orange as a placeholder."),
    ("Draft", "Tanggam grammar v0.2, primitives, candidates, icons, patterns", "explorations/tanggam/", "Exploration only, outside assets/."),
    ("Rejected", "Envelopes, paper planes, R/M monograms, gradient SaaS marks, literal skulls", "README.md decision record", "Not used anywhere."),
]
recon_rows = "".join(f'<tr><td><span class="st st-{s.lower()}">{s}</span></td><td>{esc(a)}</td><td><code>{esc(b)}</code></td><td>{esc(c)}</td></tr>' for s, a, b, c in RECON)

RULES = [
    ("Grid", "24 x 24 units", "24 x 24 units, kept", "Scales cleanly to 24, 48 and 72 px; 16 px is checked separately."),
    ("Live area", "3-unit inset (18u)", "2-unit inset (20u) for product glyphs; 3u stays for UI icons", "At 16 px an 18u glyph is 12 px wide. 20u keeps every gap at 1 px or more in the size test."),
    ("Angles", "45 and 90 degrees", "45 and 90 only; the rising diagonal (lower-left to upper-right) leads", "Measured on the official Scalpel: 44.7 degrees. Meniscus hatch and Lightning edges cluster at 45 and 135."),
    ("Chamfer", "2 units", "Three tiers: 2u minor, 4u major, 6u signature; at most two tiers per glyph", "A 2u chamfer is 1.3 px at 16 px and reads as rounding. 4u reads as a cut."),
    ("Gap", "Consistent", "Clearance 1.5 to 2u, seam 2u, channel 2.5u; never under 1.5u", "1.5u is exactly 1 px at 16 px, the lowest that survived the raster test."),
    ("Parts", "2 to 3 major components", "1 to 3 plates plus at most one key", "BILAH (one part) is the most legible at 16 px; SIMPUL (five parts) blurs."),
    ("Holes", "Optional, coherent", "r 1.1 to 1.5u detail, one r 2.1u signature hole at most; 1.5u from any edge; removed in the 16 to 24 px build", "Detail holes are 1.5 px at 16 px and turn to noise."),
    ("Weight", "Not specified", "Ink cover 55 to 85% of the live area", "Keeps a family even: ALIR at 46% looks light beside BILAH at 79%."),
    ("Curves", "Purposeful only", "Only registration holes; the master mark is exempt and never quoted", "Keeps the disc unique to the master."),
]
rule_rows = "".join(f'<tr><td>{a}</td><td>{b}</td><td><strong>{c}</strong></td><td>{d}</td></tr>' for a, b, c, d in RULES)

DECISIONS = [
    ("Approve grammar v0.2", "Accept the revised rules below (20u live area, three chamfer tiers, named gaps, small build).", "Approve"),
    ("Let Tanggam primitives into Motifs", "The guidelines say not to invent new motif primitives. Tanggam adds sixteen. Allow them as a named second kit?", "Allow, as a separate Tanggam kit"),
]
dec_html = "".join(f'<li><h3>{a}</h3><p>{b}</p><p class="rec">Recommended: <strong>{c}</strong></p></li>' for a, b, c in DECISIONS)

def val_html():
    if not V:
        return "<p>Validation has not run.</p>"
    rows = "".join(f'<tr><td>{esc(r["check"])}</td><td class="num">{esc(str(r["result"]))}</td><td><span class="st st-{"canon" if r["ok"] else "conflict"}">{"Pass" if r["ok"] else "Check"}</span></td></tr>' for r in V["summary"])
    return f'<div class="scroll"><table class="t stack"><thead><tr><th>Check</th><th>Result</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table></div>'

PAT = {k: "data:image/svg+xml;base64," + base64.b64encode(v.replace("currentColor", "#F1F1F0").encode()).decode() for k, v in D["patterns"].items()}
PATNAMES = [("plat", "Plat", "Plate tessellation", "Sparse panels behind hero sections. One accent plate at most."),
            ("alur", "Alur", "Seam rail", "Dividers, footers, card edges. A rail, not a stripe."),
            ("garis", "Garis", "Stencil hatch module", "Secondary only. Never replaces the official or public stripes."),
            ("rujuk", "Rujuk", "Registration grid", "The 20 px dot grid with one registration mark."),
            ("piksel", "Piksel", "Pixel field", "Loaders, LED panels, empty states."),
            ("stensil", "Stensil", "Stencil sheet", "The primitive library cut from one plate, for covers and merch.")]
pat_html = "".join(
    f'<figure class="pat cut9"><div class="pw" style="background-image:url({PAT[k]});{"background-size:auto 24px;background-repeat:repeat-x;background-position:center" if k in ("alur","garis") else ("background-size:contain;background-repeat:no-repeat;background-position:center" if k=="stensil" else "")}"></div>'
    f'<figcaption><b>{n}</b> <span>{e}</span><small>{u}</small></figcaption></figure>' for k, n, e, u in PATNAMES)

ILLS = [("l01", "L01 Flat", "Default. Diagrams, product glyph stories, decks."), ("l02", "L02 Wireframe", "Documentation and explainers. Labels in JetBrains Mono."),
        ("l03", "L03 Matte spatial", "Explanatory illustration. Flat neutral faces, no gradients."), ("l04", "L04 Machined", "Flagship moments only. Orange on the key part alone.")]
ill_html = "".join(f'<figure class="ill cut9"><div class="iw">{D["illustrations"][k]}</div><figcaption><b>{n}</b><small>{u}</small></figcaption></figure>' for k, n, u in ILLS)

prim_html = "".join(
    f'<li class="prim cut7"><svg viewBox="0 0 24 24"><use href="#p-{p["file"].split("/")[-1][:-4]}"/></svg><b>{esc(p["name"])}</b><span>{esc(p["en"])}</span><small>{esc(p["rule"])}</small></li>'
    for p in D["primitives"])

def tile(ref, bg, fg, cls=""):
    return (f'<svg class="tile {cls}" viewBox="0 0 24 24"><path fill="{bg}" d="M0 0H17.28L24 6.72V24H0Z"/>'
            f'<g transform="translate(4.8 4.8) scale(.6)" fill="{fg}"><use href="#{ref}"/></g></svg>')

icon_html = "".join(f'<li><div class="ir">{tile("i-"+i["key"], "#0B0B0C", "#FB9800")}{tile("i-"+i["key"], "#F7F6F3", "#1D1D1D")}<span class="osm"><svg viewBox="0 0 24 24"><rect width="24" height="24" fill="#161618"/><g transform="translate(4.8 4.8) scale(.6)" fill="#FB9800"><use href="#i-{i["key"]}"/></g></svg></span></div>'
                    f'<div class="iu"><svg viewBox="0 0 24 24"><use href="#is-{i["key"]}"/></svg><svg viewBox="0 0 24 24"><use href="#i-{i["key"]}"/></svg></div><b>{i["label"]}</b></li>' for i in D["icons"])

rec = [c for c in D["candidates"] if c["rec"]]
rec.sort(key=lambda c: D["recommended"].index(c["id"]))
REC_WHY = {
    "01": "The most Tanggam of the set: a real joinery idea (the peg) told in two plates and a key. The 45-degree gap runs on the Scalpel axis, so it belongs to REKA without quoting the disc. Distinct silhouette, survives 16 px.",
    "06": "The simplest and most legible: one plate, one slot, one hole. The slot is the Scalpel axis; the hole is the registration mark. Easiest to own at favicon size, but the least joinery story.",
    "02": "The clearest function metaphor: a routed channel. Strong at every size and on both surfaces. Less unusual as a silhouette; works best if REKA-mail needs to read as “mail” without any mail picture.",
}
rec_html = "".join(f'''<article class="rcard cut12"><div class="rbig"><svg viewBox="0 0 24 24"><use href="#c{c["id"]}"/></svg></div>
<div><p class="kick">Recommendation {n}</p><h3>{c["id"]} {c["name"]} <span>{c["en"]}</span></h3><p>{REC_WHY[c["id"]]}</p>
<div class="ladder">{"".join(f'<svg style="width:{s}px;height:{s}px" viewBox="0 0 24 24"><use href="#{"s" if s<32 else "c"}{c["id"]}"/></svg>' for s in (64,48,32,24,16))}</div></div></article>''' for n, c in enumerate(rec, 1))

matrix_rows = "".join(
    f'<tr><th scope="row">{c["id"]} {c["name"]}</th>' + "".join(
        f'<td class="mx {sf}">' + f'<svg style="width:{s}px;height:{s}px" viewBox="0 0 24 24"><use href="#{"s" if s < 32 else "c"}{c["id"]}"/></svg></td>'
        for sf in ("dk", "lt") for s in (16, 24, 32, 48, 64)) + "</tr>" for c in D["candidates"])

COUNTER = [
    ("Gap under 1.5u", '<path d="M3 3H21V11.5H3Z M3 12.5H21V21H3Z"/>', "Disappears at 16 px"),
    ("Arbitrary angle", '<path d="M3 3H21V9L3 16Z M3 19.5L21 12.5V21H3Z"/>', "30 degrees is not in the grammar"),
    ("Hole confetti", '<path fill-rule="evenodd" d="M3 3H21V21H3Z M6 6.8a.8.8 0 1 0 1.6 0a.8.8 0 1 0-1.6 0Z M10 6.8a.8.8 0 1 0 1.6 0a.8.8 0 1 0-1.6 0Z M14 6.8a.8.8 0 1 0 1.6 0a.8.8 0 1 0-1.6 0Z M6 11a.8.8 0 1 0 1.6 0a.8.8 0 1 0-1.6 0Z M14 15a.8.8 0 1 0 1.6 0a.8.8 0 1 0-1.6 0Z M10 18a.8.8 0 1 0 1.6 0a.8.8 0 1 0-1.6 0Z"/>', "Detail is not meaning"),
    ("Letterform", '<path d="M4 3H17L20 6V11L17 13L20 16V21H4Z M8 7V10.5H15V7Z M8 15V18H15V15Z" fill-rule="evenodd"/>', "Reads as B; avoid letters"),
    ("Envelope", '<path d="M3 6H21V18H3Z M4.5 7.5L12 13L19.5 7.5" fill-rule="evenodd"/>', "Rejected direction"),
    ("Quoting the disc", '<path fill-rule="evenodd" d="M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20Z M12 5a7 7 0 1 1 0 14a7 7 0 1 1 0-14Z M5 19L19 5"/>', "The circle belongs to the master"),
]
counter_html = "".join(f'<li class="cx cut7"><svg viewBox="0 0 24 24">{d}</svg><b>{a}</b><small>{b}</small></li>' for a, d, b in COUNTER)

GRID_SVG = '''<svg class="gridsvg" viewBox="-1 -1 26 26" role="img" aria-label="24-unit construction grid with PASAK">
<g stroke="currentColor" stroke-width=".04" opacity=".35">''' + "".join(f'<path d="M{i} 0V24M0 {i}H24"/>' for i in range(25)) + '''</g>
<rect x="2" y="2" width="20" height="20" fill="none" stroke="#FB9800" stroke-width=".08" stroke-dasharray=".4 .3"/>
<rect x="3" y="3" width="18" height="18" fill="none" stroke="currentColor" stroke-width=".06" stroke-dasharray=".2 .3" opacity=".6"/>
<use href="#c01" fill="currentColor" opacity=".85"/>
<path d="M0 24L24 0" stroke="#FB9800" stroke-width=".07" opacity=".8"/>
<g font-family="JetBrains Mono, monospace" font-size=".7" fill="currentColor" opacity=".8"><text x="2" y="1.4">LIVE 20U</text><text x="15.2" y="23.9">UI ICON 18U</text><text x="16.6" y="5.6" fill="#FB9800">45°</text></g></svg>'''

VNOTE = {
    "A": ("As reviewed", "Knife-point corners at top and bottom right; the wedge hole reads as an eye (a fish head)."),
    "B": ("Flat tip", "Major chamfers help, but the notch at the junction is fussy at 16 px."),
    "C": ("Channel in, seams out", "Right corners still meet the seams at an acute angle."),
    "D": ("Wedge as key", "Clean, but the hole still reads as an eye."),
    "E": ("Asymmetric", "Loses the junction: reads as two plates, not a route."),
    "F": ("Minimal fix", "Fewer points, same eye problem."),
    "G": ("Octagon", "Seams leave at 45 degrees and cross the chamfers at right angles, so no acute corners. Briefly the final without the circle."),
    "H": ("Two holes", "Reads as a face."),
    "I": ("Wedge hole", "Eye again."),
    "J": ("All 2.5u", "Heavier and less crisp at 16 px."),
    "K": ("Signature corner", "The hole becomes a bird's eye."),
    "L": ("Final", "G with the registration circle back in the wedge, as you asked. The circle drops out at 16 to 24 px and in the favicon."),
    "P": ("Pixel sampling", "Superseded by the sampled 8x8 build below."),
}
var_html = "".join(f'<li class="var cut7{" fin" if v["k"] == "L" else ""}"><svg viewBox="0 0 24 24"><use href="#v-{v["k"]}"/></svg><b>{v["k"]} {VNOTE[v["k"]][0]}</b><small>{VNOTE[v["k"]][1]}</small></li>' for v in MK["variants"])
mk_ladder = "".join(f'<svg style="width:{s}px;height:{s}px" viewBox="0 0 24 24"><use href="#{"mks" if s < 32 else "mk"}"/></svg>' for s in (128, 64, 48, 32, 24, 16))
mk_tiles = (tile("mk", "#0B0B0C", "#FB9800") + tile("mk", "#F7F6F3", "#1D1D1D") + tile("mk", "#FB9800", "#0B0B0C")
            + '<span class="osm"><svg viewBox="0 0 24 24"><rect width="24" height="24" fill="#0B0B0C"/><g transform="translate(4.8 4.8) scale(.6)" fill="#FB9800"><use href="#mk"/></g></svg></span>')
mm = MK["metrics"]
mk_spec = (f'<dl class="mkdl"><dt>Name</dt><dd>SIMPANG (junction)</dd><dt>Idea</dt><dd>{MK["meaning"]}</dd><dt>Grid</dt><dd>24u, 20u live area</dd>'
           f'<dt>Corners</dt><dd>{MK["chamfer"]}</dd><dt>Gaps</dt><dd>Inbound channel 2.5u; outbound seams 2u at 45°</dd><dt>Junction</dt><dd>Centre, 12,12</dd>'
           f'<dt>Exits</dt><dd>{MK["exits"]}</dd><dt>Holes</dt><dd>{MK["holes"]}</dd><dt>Parts</dt><dd>{MK["parts"]}; min gap {mm["min_gap"]}u ({mm["min_gap"]*16/24:.2f} px at 16 px); ink {round(mm["ink"]*100)}%</dd>'
           f'<dt>Clear space</dt><dd>{MK["clear_space"]}</dd><dt>Minimum</dt><dd>{MK["min_size"]}</dd><dt>Files</dt><dd><code>reka-mail/</code>: mono, five colours, three tiles, OS source, favicon, pixel, construction, clear space</dd></dl>')
CARDS = json.dumps([dict(id=c["id"], name=c["name"], en=c["en"], meta=c["metaphor"], why=c["why"], prov=c["prov"], rec=c["rec"], sel=c.get("sel", False),
                         m=c["m"], ms=c["ms"], file=c["file"], d=c["d"]) for c in D["candidates"]])

css = open(os.path.join(HERE, "gallery.css")).read()
js = open(os.path.join(HERE, "gallery.js")).read()
page = open(os.path.join(HERE, "gallery.tpl.html")).read()
for k, v in {
    "CSS": css, "JS": js.replace("__CARDS__", CARDS).replace("__WAYS__", WAYJS), "SPRITE": SPRITE, "MARK": MARK, "LOCKUP": LOCKUP,
    "STRIPE": STRIPE, "SCALPEL": SCALPEL, "MOTION": MOTION_SVG, "RECON": recon_rows, "RULES": rule_rows, "DECISIONS": dec_html,
    "VALID": val_html(), "PATTERNS": pat_html, "ILLS": ill_html, "PRIMS": prim_html, "ICONS": icon_html, "REC": rec_html,
    "MATRIX": matrix_rows, "WAYROWS": way_rows, "COUNTER": counter_html, "GRID": GRID_SVG,
    "VARIANTS": var_html, "MKLADDER": mk_ladder, "MKTILES": mk_tiles, "MKSPEC": mk_spec,
    "CONSTR": inline("reka-mail/reka-mail-construction.svg"), "CLEAR": inline("reka-mail/reka-mail-clearspace.svg"),
    "SHEET": PAT["stensil"], "DOCK": "".join(tile("i-" + i["key"], "#0B0B0C", "#FB9800", "dk48") for i in D["icons"]),
    "NCAND": str(len(D["candidates"])), "NPRIM": str(len(D["primitives"])),
}.items():
    page = page.replace("{{" + k + "}}", v)
open(os.path.join(ROOT, "gallery.html"), "w").write(page)
print("gallery.html", len(page) // 1024, "KB")

# ------------------------------------------------------------------ standalone motion demo
mcss = css.split("/* chamfers")[0] + "\n".join(l for l in css.splitlines() if l.startswith((".asm", "@keyframes", ".btn", ".rm ", ".cut12", ".tog", "input[type")))
mpage = f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>TANGGAM assembly motion</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>{mcss}
main{{max-width:720px;margin:0 auto;padding:40px 16px}}.stage{{background:var(--n1);padding:32px}}.asm-wrap{{max-width:420px;margin:0 auto}}
.row{{display:flex;gap:8px;flex-wrap:wrap;margin-top:20px;align-items:center}}p{{color:var(--ink2)}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}}}</style></head>
<body><main><h1 style="font-size:2rem">Assembly motion (draft)</h1>
<p>Separate, align, join, create. Plays once on a trigger; transform and opacity only; reduced motion shows the end state.</p>
<div class="stage cut12"><div class="asm-wrap" id="m">{MOTION_SVG}</div>
<div class="row"><button class="btn" type="button" id="play">Play</button><label class="tog"><input type="checkbox" id="rm"> Preview reduced motion</label></div></div></main>
<script>{{
const s=document.querySelector('#m .asm');
function play(){{s.classList.remove('go','done');void s.getBoundingClientRect();
 if(document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches){{s.classList.add('done');return}}
 s.classList.add('go');setTimeout(()=>{{s.classList.remove('go');s.classList.add('done')}},620)}}
document.getElementById('play').onclick=play;document.getElementById('rm').onchange=e=>document.body.classList.toggle('rm',e.target.checked);play();
}}</script></body></html>
'''
open(os.path.join(ROOT, "motion-demo.html"), "w").write(mpage)
print("motion-demo.html")
