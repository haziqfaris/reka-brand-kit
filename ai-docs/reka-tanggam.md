# REKA Tanggam: how new symbols are built
> Export of brand-guidelines.html, section Tanggam construction (Graphic language). Grammar v0.2 · approved 8 December 2026.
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
- **BLOK** (block): The base plate. Rectangle, optionally chamfered.
- **SERONG** (chamfer): 45-degree corner cut: 2u minor, 4u major, 6u signature.
- **BAJI** (wedge): Right-angle triangle on the 45-degree axis.
- **PUTING** (tenon): A tongue that enters a socket.
- **LUBANG** (socket): The opening a tenon enters.
- **KAIT** (hook): A bar that turns back on itself.
- **PASAK** (key): A small piece that locks two others.
- **EKOR** (dovetail): A tenon that widens: locks in one direction.
- **CELAH** (gap): The stencil gap: 2u standard, 1.5u clearance, 2.5u channel.
- **JAMBATAN** (bridge): Material left in a slot so the plate stays one piece.
- **ALUR** (rail): A long, notched bar for edges and dividers.
- **TAKUK** (notch): A 45-degree bite that marks alignment.
- **RUJUK** (registration hole): The only curve: a hole that says where parts align.
- **CELAH SERONG** (slot): A 45-degree slot with bridges, on the Scalpel axis.
- **GARIS** (hatch): Parallel 45-degree bars, from the public stripe.
- **PIKSEL** (pixel module): 2.5u module for pixel glyphs (8x8 in the live area).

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
