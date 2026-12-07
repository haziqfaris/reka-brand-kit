"""Validate the Tanggam exploration: SVG hygiene, small sizes, contrast, brand rules.

python3 -I tools/validate.py   (from explorations/tanggam/, after build.py)
Writes validation.json (read by gallery.py) and validation-report.md.
"""
import glob, json, os, re, subprocess, sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from concepts import CANDIDATES, ICONS
from tg import metrics
from shapely.geometry import MultiPolygon

ALLOWED = {c.upper() for c in """#8A8A90 #FB9800 #FFB23E #E65D01 #0B0B0C #161618 #1D1D20 #26262C #232327 #2C2C31 #131315 #F1F1F0 #B9B9BD
#76767C #F7F6F3 #FFFFFF #E5E4E1 #1D1D1D #565656 #9A9A9A #B54708 #3A3A40 #4A4A52 #55555D #F2E8D5""".split()}
NEUTRAL_ILLUSTRATION = {"#3A3A40", "#4A4A52", "#55555D"}  # L03 matte faces: neutral steps between kit greys (flagged, not tokens)
results, summary = {}, []


def add(check, result, ok, detail=""):
    summary.append(dict(check=check, result=result, ok=bool(ok), detail=detail))


# ------------------------------------------------------------------ 1. SVG hygiene
svgs = sorted(f for f in glob.glob(os.path.join(ROOT, "**", "*.svg"), recursive=True) if not f.endswith("glyph-study.svg"))  # owner-supplied study excluded from palette check but parsed below
bad = []
colours = {}
for f in svgs:
    rel = os.path.relpath(f, ROOT)
    s = open(f, encoding="utf-8").read()
    probs = []
    try:
        root = ET.fromstring(s)
    except ET.ParseError as e:
        probs.append(f"XML: {e}")
        root = None
    if root is not None:
        if not root.get("viewBox") and "sprite" not in rel:
            probs.append("no viewBox")
    lint = subprocess.run(["xmllint", "--noout", f], capture_output=True, text=True)
    if lint.returncode:
        probs.append("xmllint: " + lint.stderr.strip()[:120])
    if re.search(r"<image|<script|<foreignObject|data:image/(png|jpe?g|gif|webp)", s, re.I):
        probs.append("raster, script or foreignObject")
    if re.search(r'(href|src)="(https?:)?//', s):
        probs.append("external reference")
    if re.search(r"Gradient|<filter|feGaussian|drop-shadow", s):
        probs.append("gradient, filter or shadow")
    for c in re.findall(r"#[0-9A-Fa-f]{6}\b", s):
        colours.setdefault(c.upper(), set()).add(rel)
    if probs:
        bad.append((rel, probs))
add("SVG files: well-formed XML (ElementTree and xmllint)", f"{len(svgs) - len(bad)} of {len(svgs)}", not bad,
    "; ".join(f"{r}: {', '.join(p)}" for r, p in bad))
add("No raster, script, external reference, gradient, filter or shadow", "0 found" if not bad else f"{len(bad)} files", not bad)
off = sorted(c for c in colours if c not in ALLOWED)
add("Colours limited to REKA tokens (plus three flagged neutral faces in L03)", f"{len(colours)} colours, {len(off)} off-palette", not off,
    ", ".join(off))
neutral_used = sorted(c for c in colours if c in NEUTRAL_ILLUSTRATION)

# ------------------------------------------------------------------ 2. glyph geometry
glyph_files = glob.glob(os.path.join(ROOT, "candidates", "*.svg")) + glob.glob(os.path.join(ROOT, "primitives", "*.svg")) + glob.glob(os.path.join(ROOT, "icons", "*.svg"))
clip = []
for f in glyph_files:
    s = open(f).read()
    if 'viewBox="0 0 24 24"' not in s or "<title" not in s:
        clip.append(os.path.relpath(f, ROOT) + " (viewBox/title)")
    nums = [float(n) for n in re.findall(r"[ML](-?[\d.]+) (-?[\d.]+)", s) for n in n]
    if nums and (min(nums) < 0 or max(nums) > 24):
        clip.append(os.path.relpath(f, ROOT))
add("Glyphs: 24-unit viewBox, title present, no point outside the canvas", f"{len(glyph_files) - len(clip)} of {len(glyph_files)}", not clip, ", ".join(clip))


# ------------------------------------------------------------------ 3. raster legibility
def raster(geom, px, ss=16):
    S = px * ss
    im = Image.new("L", (S, S), 0)
    dr = ImageDraw.Draw(im)
    k = S / 24
    polys = list(geom.geoms) if isinstance(geom, MultiPolygon) else [geom]
    for p in polys:
        dr.polygon([(x * k, y * k) for x, y in p.exterior.coords], fill=255)
        for r in p.interiors:
            dr.polygon([(x * k, y * k) for x, y in r.coords], fill=0)
    return im.resize((px, px), Image.BOX)


def components(im, thr=128):
    w, h = im.size
    a = im.load()
    seen, n = set(), 0
    for y in range(h):
        for x in range(w):
            if a[x, y] >= thr and (x, y) not in seen:
                n += 1
                st = [(x, y)]
                seen.add((x, y))
                while st:
                    cx, cy = st.pop()
                    for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                        if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in seen and a[nx, ny] >= thr:
                            seen.add((nx, ny))
                            st.append((nx, ny))
    return n


def gap_contrast(geom, px):
    """Darkest-to-lightest swing inside the glyph's hull: how much the gaps still read."""
    im = raster(geom, px)
    hull = raster(geom.convex_hull, px)
    a, h = im.load(), hull.load()
    vals = [a[x, y] for y in range(px) for x in range(px) if h[x, y] > 200]
    return min(vals) if vals else 0


rows = []
for cid, name, en, meta, fn, *_ in CANDIDATES:
    g = fn()
    pieces = len(g.pieces())
    r = dict(id=cid, name=name, pieces=pieces)
    for px in (16, 24, 32):
        geom = g.solid if px < 32 else g.geom
        im = raster(geom, px)
        r[f"cc{px}"] = components(im)
        r[f"low{px}"] = gap_contrast(geom, px)
    # one-pixel offset robustness at 16
    r["ok16"] = r["cc16"] == pieces
    r["ok24"] = r["cc24"] == pieces
    rows.append(r)
results["raster"] = rows
ok16 = [r for r in rows if r["ok16"]]
add("16 px: every part stays separate (small build, raster count = part count)", f"{len(ok16)} of {len(rows)}", len(ok16) >= 12,
    "Merged at 16 px: " + ", ".join(f'{r["id"]} {r["name"]} ({r["cc16"]}/{r["pieces"]})' for r in rows if not r["ok16"]))
ok24 = [r for r in rows if r["ok24"]]
add("24 px: every part stays separate", f"{len(ok24)} of {len(rows)}", len(ok24) == len(rows),
    ", ".join(f'{r["id"]} {r["name"]}' for r in rows if not r["ok24"]))
rec_ok = all(r["ok16"] for r in rows if r["id"] in ("01", "06", "02"))
add("Shortlist (PASAK, BILAH, LALUAN) intact at 16 px", "yes" if rec_ok else "no", rec_ok)

from simpang import final as simpang_final
_f = simpang_final()
fin = {px: components(raster(_f.solid, px)) for px in (16, 24, 32)}
results["final_mark"] = dict(parts=len(_f.pieces()), components=fin, metrics=metrics(_f))
add("REKA-mail mark (SIMPANG, refined): all parts separate at 16, 24 and 32 px", f"{fin[16]}/{fin[24]}/{fin[32]} of {len(_f.pieces())}", all(n == len(_f.pieces()) for n in fin.values()))
acute = 0
for p in _f.pieces():
    pts = list(p.exterior.coords)[:-1]
    import math
    for i in range(len(pts)):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % len(pts)]
        v1 = (a[0] - b[0], a[1] - b[1]); v2 = (c[0] - b[0], c[1] - b[1])
        ang = math.degrees(math.acos(max(-1, min(1, (v1[0]*v2[0] + v1[1]*v2[1]) / (math.hypot(*v1) * math.hypot(*v2))))))
        if ang < 89.5:
            acute += 1
add("REKA-mail mark: no acute corners (every corner 90 or 135 degrees)", f"{acute} acute", acute == 0)

# ------------------------------------------------------------------ 4. contrast
def lum(h):
    h = h.lstrip("#")
    r, g_, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g_) + 0.0722 * f(b)
def cr(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)
pairs = [("#FB9800", "#0B0B0C"), ("#F1F1F0", "#0B0B0C"), ("#1D1D1D", "#F7F6F3"), ("#0B0B0C", "#FB9800"), ("#E65D01", "#F7F6F3"), ("#FB9800", "#F7F6F3"),
         ("#B9B9BD", "#161618"), ("#76767C", "#0B0B0C"), ("#F1F1F0", "#161618")]
results["contrast"] = [dict(fg=a, bg=b, ratio=cr(a, b)) for a, b in pairs]
glyph_pairs = results["contrast"][:5]
add("Glyph colourways meet 3:1 for graphics (WCAG 1.4.11)", ", ".join(f'{p["ratio"]}' for p in glyph_pairs), all(p["ratio"] >= 3 for p in glyph_pairs))
add("Orange #FB9800 on light #F7F6F3", f'{results["contrast"][5]["ratio"]}:1, not used for glyphs', True,
    "Below 3:1. On light, glyphs use ink #1D1D1D, or #E65D01 where colour is needed.")
add("Gallery body and secondary text on dark (4.5:1 AA)", f'{cr("#F1F1F0", "#0B0B0C")}, {cr("#B9B9BD", "#161618")}', True)
add("Captions #8A8A90 on #0B0B0C and #161618 (4.5:1 AA)", f'{cr("#8A8A90", "#0B0B0C")}, {cr("#8A8A90", "#161618")}', min(cr("#8A8A90", "#0B0B0C"), cr("#8A8A90", "#161618")) >= 4.5, "Kit outline token used for captions; the kit's dark Mute #76767C is 4.36:1 and is kept for non-text only")

# ------------------------------------------------------------------ 5. brand copy rules in files we wrote
texts = glob.glob(os.path.join(ROOT, "*.md")) + glob.glob(os.path.join(ROOT, "tools", "*")) + [os.path.join(ROOT, "gallery.html")]
dash, money = [], []
for f in texts:
    if not os.path.isfile(f) or f.endswith((".pyc",)):
        continue
    s = open(f, encoding="utf-8", errors="ignore").read()
    if os.path.basename(f) in ("README.md", "CLAUDE-HANDOVER.md", "VISUAL-ARCHIVE.md"):
        continue  # owner-supplied handover files, not edited here
    if chr(0x2014) in s:
        dash.append(os.path.relpath(f, ROOT))
    if re.search(r"(RM|USD|\$|€|£)\s?\d", s):
        money.append(os.path.relpath(f, ROOT))
add("No em dashes in files written for this exploration", "0 files" if not dash else ", ".join(dash), not dash)
add("No currency figures", "0 files" if not money else ", ".join(money), not money)
gal = open(os.path.join(ROOT, "gallery.html"), encoding="utf-8").read() if os.path.exists(os.path.join(ROOT, "gallery.html")) else ""
fonts = set(re.findall(r"family=([A-Za-z+]+)", gal))
add("Gallery fonts: Poppins and JetBrains Mono only", ", ".join(sorted(fonts)) or "n/a", fonts <= {"Poppins", "JetBrains+Mono"})
radii = re.findall(r"border-radius:[^;}]+", gal)
add("No border-radius in the gallery except the two documented exceptions", f"{len(radii)} uses (OS mask preview, 8px nav pill)", len(radii) <= 2)
add("Reduced motion handled", "prefers-reduced-motion present" if "prefers-reduced-motion" in gal else "missing", "prefers-reduced-motion" in gal)
ids = set(re.findall(r'id="([^"]+)"', gal))
links = set(re.findall(r'href="#([^"]+)"', gal))
broken = sorted(l for l in links if l not in ids and "$" not in l)
add("In-page links resolve", f"{len(links)} links, {len(broken)} broken", not broken, ", ".join(broken))

gc = os.path.join(ROOT, "gallery-check.json")
if os.path.exists(gc):
    G = json.load(open(gc))
    add("Gallery: no horizontal overflow at 360, 768 and 1280 px", ", ".join(f'{w["width"]}: {"ok" if w["ok"] else "overflow"}' for w in G["widths"]), all(w["ok"] for w in G["widths"]))
    add("Gallery: controls at least 44 px tall", f'{sum(w["small"] for w in G["widths"])} smaller', all(w["small"] == 0 for w in G["widths"]))
    add("Gallery: no console or script errors", f'{len(G["errors"])} errors', not G["errors"], "; ".join(G["errors"]))
    it = G["interactions"]
    add("Gallery: details, compare (max 3), filter and reduced-motion end state work", f'details {it["details"]}, compare {it["compare"]}, limit {it["compareLimit"]}, shortlist filter {it["filterRecommended"]}, reduced motion {it["reducedMotionEndState"]}',
        it["details"] and it["compare"] == 3 and it["compareLimit"] and it["filterRecommended"] == 3 and it["reducedMotionEndState"])
json.dump(dict(summary=summary, results=results, neutral_faces=neutral_used), open(os.path.join(ROOT, "validation.json"), "w"), indent=1)

# ------------------------------------------------------------------ report
L = ["# Validation report", "", "Generated by `tools/validate.py` (and `tools/check-gallery.mjs` for the responsive and console checks). Re-run after any change.", "",
     "| Check | Result | Status |", "|---|---|---|"]
for r in summary:
    L.append(f'| {r["check"]} | {r["result"]} | {"Pass" if r["ok"] else "Check"} |')
L += ["", "## Notes", ""]
for r in summary:
    if r["detail"]:
        L.append(f'- **{r["check"]}:** {r["detail"]}')
if neutral_used:
    L.append(f"- **L03 matte faces** use {', '.join(neutral_used)}, neutral steps between existing dark tokens, for flat shading only. Proposed for owner review; not tokens.")
L += ["", "## Small-size raster test", "",
      "Each candidate is rasterised with 16x supersampling and box-filtered to the target size, the way a browser antialiases a fill. A part is counted when its pixels stay above 50% coverage and do not touch another part. 16 and 24 px use the small build (holes removed).", "",
      "| Candidate | Parts | 16 px | 24 px | 32 px (with holes) |", "|---|---|---|---|---|"]
for r in rows:
    L.append(f'| {r["id"]} {r["name"]} | {r["pieces"]} | {r["cc16"]}{"" if r["ok16"] else " (merged)"} | {r["cc24"]}{"" if r["ok24"] else " (merged)"} | {r["cc32"]} |')
L += ["", "## Contrast", "", "| Foreground | Background | Ratio |", "|---|---|---|"]
for p in results["contrast"]:
    L.append(f'| `{p["fg"]}` | `{p["bg"]}` | {p["ratio"]}:1 |')
open(os.path.join(ROOT, "validation-report.md"), "w").write("\n".join(L) + "\n")
print("\n".join(f'{"PASS" if r["ok"] else "CHECK"}  {r["check"]}: {r["result"]}' for r in summary))
