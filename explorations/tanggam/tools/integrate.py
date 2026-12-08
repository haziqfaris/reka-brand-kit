"""Write Tanggam into the brand kit: brand-guidelines.html, assets/tanggam/, ai-docs, tokens.

Re-runnable: it always starts from the guidelines and docs as they were at BASE
(the last commit before integration), so running it twice gives the same result.
Run from the repo root:  python3 -I explorations/tanggam/tools/integrate.py
"""
import base64, json, os, re, shutil, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
TG = os.path.join(ROOT, 'explorations', 'tanggam')
BASE = 'c7ffc51'
STATUS = os.environ.get("TG_STATUS", "Grammar v0.2 · approved 8 December 2026")  # tag shown on the section

ORANGE, INK_D, BG_D, INK_L, BG_L, SEC = '#FB9800', '#F1F1F0', '#0B0B0C', '#1D1D1D', '#F7F6F3', '#E65D01'


def base(path):
    return subprocess.run(['git', '-C', ROOT, 'show', f'{BASE}:{path}'], check=True,
                          capture_output=True).stdout.decode('utf-8')


def read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def write(p, s):
    full = os.path.join(ROOT, p)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(s)


def once(h, old, new):
    n = h.count(old)
    if n != 1:
        sys.exit(f'expected one match, found {n}: {old[:80]!r}')
    return h.replace(old, new)


def inline(svg, label, fill=None, style=''):
    """Strip ids/title/desc from an SVG file so it can sit inline many times."""
    s = re.sub(r'<title[^>]*>.*?</title>|<desc[^>]*>.*?</desc>', '', svg, flags=re.S)
    s = re.sub(r'\s(width|height|aria-labelledby)="[^"]*"', '', s, count=3)
    s = s.replace('role="img"', f'role="img" aria-label="{label}"' + (f' style="{style}"' if style else ''), 1)
    s = s.replace(' xmlns="http://www.w3.org/2000/svg"', '', 1)
    if fill:
        s = s.replace('currentColor', fill)
    return s.strip()


spec = json.load(open(os.path.join(TG, 'reka-mail', 'spec.json')))
data = json.load(open(os.path.join(TG, 'data.json')))
MARK_D = spec['d']
mark = lambda fill, size: (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" role="img" aria-label="REKA-mail mark">'
                           f'<path fill="{fill}" fill-rule="evenodd" d="{MARK_D}"/></svg>')

# ---------------------------------------------------------------- assets/tanggam
DESC_MARK = 'REKA-mail mark (SIMPANG), built with Tanggam. Owner selection 7 December 2026.'
out = os.path.join(ROOT, 'assets', 'tanggam')
shutil.rmtree(out, ignore_errors=True)
for sub, fix in (('primitives', lambda s: s.replace('. Draft.</desc>', '. Tanggam grammar v0.2.</desc>')),
                 ('reka-mail', lambda s: re.sub(r'<desc id="d">[^<]*</desc>', f'<desc id="d">{DESC_MARK}</desc>', s))):
    os.makedirs(os.path.join(out, sub))
    for f in sorted(os.listdir(os.path.join(TG, sub))):
        if f.endswith('.svg'):
            write(f'assets/tanggam/{sub}/{f}', fix(open(os.path.join(TG, sub, f), encoding='utf-8').read()))
shutil.copy(os.path.join(TG, 'reka-mail', 'spec.json'), os.path.join(out, 'reka-mail', 'spec.json'))
write('assets/tanggam/README.md', """# Tanggam assets

Built with Tanggam, REKA's construction language for new symbols (brand-guidelines.html, section Tanggam construction; ai-docs/reka-tanggam.md).

- `primitives/`: the 16 parts on the 24-unit grid, one SVG each, plus `sprite.svg` (symbol ids `tg-<name>`). `currentColor`.
- `reka-mail/`: the REKA-mail mark (SIMPANG). `reka-mail-mark.svg` is `currentColor`; `-orange`, `-ink`, `-black`, `-white`, `-secondary` are fixed colours; `-mark-small.svg` drops the registration circle for 16 to 24 px; tiles, favicon, 8x8 pixel build, construction and clear-space sheets; `spec.json` holds the geometry.

Source and tooling: `explorations/tanggam/` (rebuild with `tools/build.py` and `tools/mark.py`, then `tools/integrate.py`). Do not edit these files by hand.
""")

# ---------------------------------------------------------------- ai-docs
TG_MD = f"""# REKA Tanggam: how new symbols are built
> Export of brand-guidelines.html, section Tanggam construction (Graphic language). {STATUS}.
> Use this when you draw any new REKA symbol: a product mark, an app icon, a pictogram, a pattern or an explanatory illustration.

## What it is
Tanggam is Malay joinery: parts that hold by how they fit, without glue or nails. REKA uses it as the construction language for new symbols. Minimal Cyberpunk stays the identity; Tanggam is how its new pieces are made.

**Never** apply it to the master mark, the wordmark, the lockup, the Scalpel, Meniscus and Lightning, the HUD, the stripes or Seth Linton. It does not change the UI chamfers (7, 9 and 12 px) or the 24 px top-right frame. The Motifs (HUD primitives) stay the kit for interface instrumentation.

## Grammar
| Rule | Value |
|---|---|
| Grid | 24 units. Product marks and app glyphs use a 20u live area (2u inset); UI icons 18u (3u inset) |
| Angles | 45 and 90 degrees only. The rising diagonal (the Scalpel axis, about 45 degrees) leads |
| Parts | 1 to 3 plates, plus at most one key |
| Gaps | Clearance 1.5 to 2u, seam 2u, channel 2.5u. Never under 1.5u |
| Chamfers | 2u minor, 4u major, 6u signature. Two tiers per symbol at most |
| Holes | Radius 1.1 to 1.5u; one 2.1u signature hole at most; three at most; removed at 16 and 24 px |
| Weight | Ink covers 55 to 85% of the live area |
| Small sizes | Every part stays separate at 16 px; holes drop out at 16 to 24 px (a `-small` build) |
| Corners | No acute corners: a seam meets an edge at 90 or 135 degrees |

## Primitives
{chr(10).join(f"- **{p['name']}** ({p['en'].lower()}): {p['rule']}" for p in data['primitives'])}

Files: `assets/tanggam/primitives/` (one SVG each, `currentColor`) and `sprite.svg`.

## Colour
Mono first: one colour per symbol, no gradients, shadows, glows, bevels or textures.
- `#FB9800` on `#0B0B0C` (the default on dark)
- `#F1F1F0` on `#0B0B0C`
- `#1D1D1D` on `#F7F6F3` (the default on light)
- `#0B0B0C` on `#FB9800` (tiles and small solid backgrounds)
- `#E65D01` on `#F7F6F3`, at 24 px and up (3.3:1)
- Never `#FB9800` on `#F7F6F3` or white: 2.0:1 fails the 3:1 minimum for graphics.

## App icons
Square tile with the top-right corner cut at 28% of the side (the product tile from the UI components). The glyph sits at 60% of the tile, centred. Dark tile `#0B0B0C` with an orange glyph by default; orange tile with a `#0B0B0C` glyph; light tile `#F7F6F3` with an ink glyph.

## Levels
- **L01 flat:** the default for marks, icons and UI.
- **L02 wireframe:** construction lines and dimensions, for documentation.
- **L03 matte spatial:** isometric parts in flat tones of ink and surface, for explainers.
- **L04 machined:** flagship moments only; orange on the key part only.

## Motion
Assemble, then create: the parts separate, align (150 ms), join (280 ms), then the symbol takes its colour (120 ms). `cubic-bezier(.2,.85,.2,1)`, transform and opacity only, plays once, never loops. Under `prefers-reduced-motion` show the end state.

## Worked example: REKA-mail (SIMPANG)
Octagon plate (4u chamfers on all four corners) split into three parts that meet at a centre junction: one 2.5u inbound channel from the left and two 2u seams leaving at 45 degrees, crossing the right chamfers at right angles. A r1.3u registration circle sits in the wedge at (18.6, 12); the 16 to 24 px build and the favicon drop it. Three pieces, minimum gap 2u, ink 74%. Files: `assets/tanggam/reka-mail/`. Colour family: REKA orange, provisional (open question 24).

## Do not
Envelopes, paper planes, monogram letters, chat bubbles or clouds as marks, skulls, any part of the master mark, arbitrary angles, more than three holes, gaps under 1.5u, gradients, glows, bevels, third-party symbols or alphabets, tracing reference images.
"""
write('ai-docs/reka-tanggam.md', TG_MD)

DL = base('ai-docs/reka-design-language.md')
POINTER_DL = ("\n## Tanggam construction\nNew symbols (product marks, app icons, pictograms, patterns, explanatory illustration) "
              "are built with Tanggam: a 24-unit grid, 45 and 90 degree angles, 1 to 3 fitted plates with gaps of at least 1.5u. "
              "The motifs above stay the kit for interface instrumentation. Full rules: `reka-tanggam.md`.\n")
write('ai-docs/reka-design-language.md', DL.rstrip('\n') + '\n' + POINTER_DL)

UB = base('ai-docs/REKA_UNIVERSAL_BRIEF.md')
POINTER_UB = ("\n## New symbols\nDrawing a new REKA symbol (a product mark, an app icon, a pictogram)? Build it with Tanggam "
              "and read `reka-tanggam.md` first. Never use Tanggam on the master mark, the wordmark or the stripes.\n")
write('ai-docs/REKA_UNIVERSAL_BRIEF.md', UB.rstrip('\n') + '\n' + POINTER_UB)

# ---------------------------------------------------------------- brand-guidelines.html
h = base('brand-guidelines.html')

# nav
h = once(h, """data-grp="Graphic language">Motifs</a>""",
         """data-grp="Graphic language">Motifs</a><a href="javascript:void(0)" onclick="navTo('tanggam')" data-grp="Graphic language">Tanggam</a>""")

# motifs: scope the "don't invent" rule to instrumentation
h = once(h, "composed over a dot/grid texture. Reuse these, don't invent new ones.</p>",
         "composed over a dot/grid texture. Reuse these for interface instrumentation; don't invent new ones. "
         "New symbols are built with <a href=\"#tanggam\">Tanggam</a>.</p>")

# the section
prims = ''.join(
    f'<div class="card"><div class="stage sq tg-stage">'
    f'{inline(open(os.path.join(TG, p["file"]), encoding="utf-8").read(), p["name"] + ", " + p["en"], ORANGE)}'
    f'</div><div class="meta"><div class="ci"><b>{p["name"]}</b><span>{p["en"]}</span></div></div></div>'
    for p in data['primitives'])

pairs = [(ORANGE, BG_D, 'Orange on dark', 'Default on dark, 9.0:1'), (INK_D, BG_D, 'Ink on dark', '17.4:1'),
         (INK_L, BG_L, 'Ink on light', 'Default on light, 15.6:1'), (BG_D, ORANGE, 'Dark on orange', 'Tiles, 9.0:1'),
         (SEC, BG_L, 'Secondary on light', '24 px and up, 3.3:1')]
colour = ''.join(
    f'<div class="card"><div class="stage sq" style="background:{bg}">{mark(fg, 64)}</div>'
    f'<div class="meta"><div class="ci"><b>{name}</b><span>{fg} on {bg} · {use}</span></div></div></div>'
    for fg, bg, name, use in pairs)

tiles = ''.join(
    f'<div class="card"><div class="stage sq">{inline(read(f"assets/tanggam/reka-mail/reka-mail-tile-{t}.svg"), f"REKA-mail app tile, {t}", style="width:62%")}</div>'
    f'<div class="meta"><div class="ci"><b>Tile · {t}</b><span>28% top-right cut · glyph 60%</span></div>'
    f'<div class="dl"><button class="mini" onclick="dlRaw(\'reka-mail-tile-{t}.svg\')">SVG</button></div></div></div>'
    for t in ('dark', 'orange', 'light'))

construction = inline(read('assets/tanggam/reka-mail/reka-mail-construction.svg'), 'REKA-mail construction sheet', style='width:100%;max-width:340px')
sizes = ''.join(f'<span class="tg-size"><svg viewBox="0 0 24 24" width="{s}" height="{s}" role="img" aria-label="REKA-mail at {s} pixels">'
                f'<path fill="{ORANGE}" fill-rule="evenodd" d="{spec["ds"] if s <= 24 else MARK_D}"/></svg><i>{s}</i></span>'
                for s in (16, 24, 32, 48, 96))

rows = [('Grid', '24 units. Product marks and app glyphs: 20u live area (2u inset). UI icons: 18u (3u inset)'),
        ('Angles', '45 and 90 degrees only. The rising diagonal, the axis of the Scalpel, leads'),
        ('Parts', '1 to 3 plates, plus at most one key'),
        ('Gaps', 'Clearance 1.5 to 2u · seam 2u · channel 2.5u. Never under 1.5u'),
        ('Chamfers', '2u minor · 4u major · 6u signature. Two tiers per symbol at most'),
        ('Holes', 'Radius 1.1 to 1.5u; one 2.1u signature hole at most; three at most'),
        ('Weight', 'Ink covers 55 to 85% of the live area'),
        ('Small sizes', 'Every part stays separate at 16 px; holes drop out at 16 to 24 px (a small build)'),
        ('Corners', 'No acute corners: a seam meets an edge at 90 or 135 degrees')]
table = ''.join(f'<tr><td><b>{k}</b></td><td>{v}</td></tr>' for k, v in rows)
levels = ''.join(f'<tr><td><b>{k}</b></td><td>{v}</td></tr>' for k, v in [
    ('L01 · Flat', 'The default for marks, icons and UI'),
    ('L02 · Wireframe', 'Construction lines and dimensions, for documentation'),
    ('L03 · Matte spatial', 'Isometric parts in flat ink and surface tones, for explainers'),
    ('L04 · Machined', 'Flagship moments only; orange on the key part only')])

SECTION = f"""<section class="sec" id="tanggam"><div class="h"><h3>Tanggam construction</h3><span class="tag">{STATUS}</span><div class="sp"></div><span class="tag">New symbols</span></div>
  <p class="lead">Tanggam is Malay joinery: parts that hold by how they fit, without glue or nails. REKA uses it to build new symbols: product marks, app icons, pictograms, patterns and explanatory illustration. Minimal Cyberpunk stays the identity; Tanggam is how its new pieces are made.</p>
  <div class="cols">
    <div class="vcard"><h4>Build with Tanggam</h4><p>Product marks and app icons · pictograms and UI icons · patterns and textures · explanatory and isometric illustration · assembly motion.</p></div>
    <div class="vcard"><h4>Never with Tanggam</h4><p>The master mark, wordmark and lockup · the Scalpel, Meniscus and Lightning · the HUD and the Motifs · the stripes · Seth Linton. UI chamfers stay 7, 9 and 12 px.</p></div>
  </div>
  <div class="subt">Grammar</div>
  <table class="dtok tg-tok"><thead><tr><th>Rule</th><th>Value</th></tr></thead><tbody>{table}</tbody></table>
  <div class="subt">Primitives · 16 parts on the 24-unit grid</div>
  <div class="grid tg-grid">{prims}</div>
  <div class="tg-dl"><button class="mini" onclick="dlRaw('reka-tanggam-primitives.svg')">Primitives sprite · SVG</button><button class="mini" onclick="dlMd('reka-tanggam.md',event)">reka-tanggam.md</button></div>
  <div class="subt">Worked example · REKA-mail (SIMPANG)</div>
  <div class="grid w2 tg-ex">
    <div class="card"><div class="stage sq" style="padding:0">{construction}</div><div class="meta"><div class="ci"><b>Construction</b><span>Octagon plate · 4u chamfers · 2.5u channel · 2u seams</span></div></div></div>
    <div class="vcard"><h4>Three parts, one junction</h4><p>An octagon plate with 4u chamfers on all four corners, split into three fitted parts that meet at the centre: one 2.5u channel comes in from the left, two 2u seams leave at 45 degrees and cross the right chamfers at right angles. The r1.3u registration circle in the wedge drops out at 16 to 24 px.</p>
      <div class="tg-sizes">{sizes}</div>
      <div class="tg-dl"><button class="mini" onclick="dlRaw('reka-mail-mark-orange.svg')">Mark · SVG</button><button class="mini" onclick="dlRaw('reka-mail-mark-small.svg')">Small build · SVG</button></div></div>
  </div>
  <div class="subt">Colour · one colour per symbol</div>
  <div class="grid tg-grid">{colour}</div>
  <div class="note">Never <b>#FB9800</b> on <b>#F7F6F3</b> or white: 2.0:1 fails the 3:1 minimum for graphics. On light, use ink, or #E65D01 at 24 px and up. No gradients, shadows, glows or bevels.</div>
  <div class="subt">App icons · product tile</div>
  <div class="grid tg-grid">{tiles}</div>
  <div class="subt">Levels</div>
  <table class="dtok tg-tok"><thead><tr><th>Level</th><th>Use</th></tr></thead><tbody>{levels}</tbody></table>
  <div class="subt">Don't</div>
  <ul class="body" style="line-height:1.8"><li>Envelopes, paper planes, monogram letters, chat bubbles or clouds as marks.</li><li>Any part of the master mark inside a product symbol.</li><li>Angles other than 45 and 90 degrees, gaps under 1.5u, more than three holes or two chamfer tiers.</li><li>Third-party symbols, alphabets or traced reference images.</li></ul>
</section>
"""
h = once(h, '<section class="sec" id="stripes">', SECTION + '<section class="sec" id="stripes">')

CSS = (".tg-stage svg{width:46%;height:auto}.tg-grid{grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}"
       ".grid.w2{grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}"
       ".tg-dl{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0}"
       ".tg-sizes{display:flex;align-items:flex-end;gap:18px;flex-wrap:wrap;margin:16px 0 4px}"
       ".tg-size{display:flex;flex-direction:column;align-items:center;gap:6px}"
       ".tg-size i{font-style:normal;font-family:var(--mono);font-size:.6rem;color:var(--mut)}"
       ".tg-tok td:first-child{display:table-cell;white-space:nowrap}"
       ".stage[style*=\"background\"]::after{display:none}\n")
h = once(h, '.d-principles{margin-bottom:1.6rem}', '.d-principles{margin-bottom:1.6rem}\n' + CSS)

# motion: assembly
h = once(h, """<div class="vcard"><h4>Respect reduced-motion</h4><p>All animation disables under prefers-reduced-motion.</p></div>""",
         """<div class="vcard"><h4>Respect reduced-motion</h4><p>All animation disables under prefers-reduced-motion.</p></div>
    <div class="vcard" style="grid-column:1/-1"><h4>Assemble, then create</h4><p>Symbols built with <a href="#tanggam">Tanggam</a> enter as parts: they separate, align (150 ms), join (280 ms), then take their colour (120 ms). Same easing, transform and opacity only, plays once and never loops. Reduced motion shows the end state.</p></div>""")

# product marks: both copies of the section carry the slot
slot = (f'<div class="pm-slot" style="border-style:solid;border-color:{ORANGE}">{mark(ORANGE, 40)}'
        f'<b style="color:var(--ink)">REKA-mail</b><span style="font-family:var(--mono);font-size:.6rem;color:var(--mut)">REKA · Orange (provisional) · Tanggam</span></div>\n    ')
fut = '<div class="pm-slot" style="grid-column:1/-1;border-style:dashed">'
h = once(h, fut, slot + fut)
h = once(h, """<div class="pm-slot"><div class="pm-dot" style="color:#501643;border-color:#501643">TNR</div><b style="color:var(--ink-2)">Tinara</b><span style="font-family:var(--mono);font-size:.6rem">Esoterik · Maroon</span></div>""",
         """<div class="pm-slot"><div class="pm-dot" style="color:#501643;border-color:#501643">TNR</div><b style="color:var(--ink-2)">Tinara</b><span style="font-family:var(--mono);font-size:.6rem">Esoterik · Maroon</span></div>
    """ + slot.rstrip())
h = once(h, """<div class="note">When a product mark is finalized, it will appear here with its SVG/PNG downloads and co-lockup rules — how it sits alongside the REKA master mark.</div>""",
         """<div class="note">When a product mark is finalized, it will appear here with its SVG/PNG downloads and co-lockup rules — how it sits alongside the REKA master mark. REKA-mail is the first mark built with <a href="#tanggam">Tanggam</a>; its files and rules are in that section.</div>""")

# digital UI: app tile principle
line_start = h.index('<div class="d-principles">')
line_end = h.index('\n', line_start)
line = h[line_start:line_end]
assert line.endswith('</div>')
line = line[:-6] + ('<div class="dpr"><div class="dpr-k">Product app icons</div><div class="dpr-v">Square tile with a 28% top-right cut; '
                    'the glyph, built with Tanggam, sits at 60% of the tile.</div></div></div>')
h = h[:line_start] + line + h[line_end:]

# downloads: SRCDATA entries and MD exports
b64 = lambda s: base64.b64encode(s.encode('utf-8')).decode('ascii')
files = {'reka-tanggam-primitives.svg': 'assets/tanggam/primitives/sprite.svg',
         'reka-mail-mark-orange.svg': 'assets/tanggam/reka-mail/reka-mail-mark-orange.svg',
         'reka-mail-mark-small.svg': 'assets/tanggam/reka-mail/reka-mail-mark-small.svg',
         'reka-mail-tile-dark.svg': 'assets/tanggam/reka-mail/reka-mail-tile-dark.svg',
         'reka-mail-tile-orange.svg': 'assets/tanggam/reka-mail/reka-mail-tile-orange.svg',
         'reka-mail-tile-light.svg': 'assets/tanggam/reka-mail/reka-mail-tile-light.svg'}
add = ''.join(f'"{k}":"{b64(read(v))}",' for k, v in files.items())
h = once(h, 'const SRCDATA={', 'const SRCDATA={' + add)

def md_entry(name):
    return f'"{name}":atob("{b64(read("ai-docs/" + name))}")'
for name in ('reka-design-language.md', 'REKA_UNIVERSAL_BRIEF.md'):
    h, n = re.subn(rf'"{re.escape(name)}":atob\("[^"]+"\)', lambda _m: md_entry(name), h)
    assert n == 1, name
h = once(h, 'const MD={\n', 'const MD={\n  ' + md_entry('reka-tanggam.md') + ',\n')

write('brand-guidelines.html', h)

# ---------------------------------------------------------------- tokens 1.2.0
TOK = {"$note": "Tanggam construction (brand-guidelines.html, Graphic language). Units of the 24-unit symbol grid, not pixels.",
       "grid": {"value": 24}, "live-inset": {"value": 2, "use": "Product marks and app glyphs: 20u live area"},
       "icon-inset": {"value": 3, "use": "UI icons: 18u live area"},
       "gap-clearance": {"value": 1.5, "use": "Minimum gap between parts"}, "gap-seam": {"value": 2},
       "gap-channel": {"value": 2.5}, "chamfer-minor": {"value": 2}, "chamfer-major": {"value": 4},
       "chamfer-signature": {"value": 6}, "hole-min": {"value": 1.1}, "hole-max": {"value": 1.5},
       "tile-cut": {"value": "28%", "use": "App tile top-right cut"}, "tile-glyph": {"value": "60%", "use": "Glyph size on the app tile"},
       "motion": {"align": {"value": "150ms"}, "join": {"value": "280ms"}, "create": {"value": "120ms"}}}
tj = base('tokens/tokens.json')
tj = once(tj, '"version": "1.1.0"', '"version": "1.2.0"')
body = ',\n'.join(f'    {json.dumps(k)}: {json.dumps(v, ensure_ascii=False, separators=(", ", ": "))}' for k, v in TOK.items())
body = body.replace('{"', '{ "').replace('"}', '" }').replace('}}', '} }')
body = re.sub(r'(\d)}', r'\1 }', body)
end = tj.rstrip().rindex('}')
tj = tj[:end].rstrip() + ',\n  "tanggam": {\n' + body + '\n  }\n}\n'
json.loads(tj)
write('tokens/tokens.json', tj)

tc = base('tokens/tokens.css')
tc = once(tc, 'REKA design tokens v1.1.0', 'REKA design tokens v1.2.0')
tc = once(tc, """  --ease: cubic-bezier(.2, .85, .2, 1);
}""", """  --ease: cubic-bezier(.2, .85, .2, 1);

  /* Tanggam construction (1.2.0): units of the 24-unit symbol grid, not pixels */
  --tg-grid: 24;
  --tg-live-inset: 2;
  --tg-icon-inset: 3;
  --tg-gap-clearance: 1.5;
  --tg-gap-seam: 2;
  --tg-gap-channel: 2.5;
  --tg-chamfer-minor: 2;
  --tg-chamfer-major: 4;
  --tg-chamfer-signature: 6;
  --tg-hole-min: 1.1;
  --tg-hole-max: 1.5;
  --tg-tile-cut: 28%;
  --tg-tile-glyph: 60%;
  --tg-align: 150ms;
  --tg-join: 280ms;
  --tg-create: 120ms;
}""")
write('tokens/tokens.css', tc)
print('ok', len(h))
