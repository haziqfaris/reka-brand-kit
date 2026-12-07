# REKA Tanggam construction (draft export)
> Draft of the ai-doc that would be exported from brand-guidelines.html #tanggam after owner approval.
> Not in ai-docs/ yet. Source of the proposal: explorations/tanggam/spec-draft.md

## What it is
Tanggam (Malay joinery) is REKA's construction language for new symbols: product glyphs, app icons, pictograms, patterns and explanatory illustration. Minimal Cyberpunk stays the identity. Tanggam never applies to the master mark, the wordmark, the stripes or Seth Linton, and does not change UI chamfers (7/9/12 px).

## Rules
- **Grid:** 24 units. Product glyphs use a 20u live area (2u inset); UI icons 18u (3u inset).
- **Angles:** 45 and 90 degrees only. The rising diagonal (the Scalpel axis) leads.
- **Parts:** 1 to 3 plates plus at most one key.
- **Gaps:** clearance 1.5 to 2u, seam 2u, channel 2.5u. Never under 1.5u.
- **Chamfers:** 2u minor, 4u major, 6u signature. Two tiers per glyph at most.
- **Holes:** radius 1.1 to 1.5u; one 2.1u signature hole at most; removed at 16 and 24 px.
- **Weight:** ink covers 55 to 85% of the live area.
- **Colour:** mono first. `#FB9800` on `#0B0B0C`; `#F1F1F0` on `#0B0B0C`; `#1D1D1D` on `#F7F6F3`; `#0B0B0C` on `#FB9800` for small tiles; `#E65D01` on `#F7F6F3` at 24 px and up. Never `#FB9800` on light (2.0:1). No gradients, shadows or textures.

## Primitives
BLOK block · SERONG chamfer · BAJI wedge · PUTING tenon · LUBANG socket · KAIT hook · PASAK key · EKOR dovetail · CELAH gap · JAMBATAN bridge · ALUR rail · TAKUK notch · RUJUK registration hole · CELAH SERONG slot · GARIS hatch · PIKSEL pixel module

## Levels
L01 flat (default) · L02 wireframe (documentation) · L03 matte spatial (explainers) · L04 machined (flagship, orange on the key part only).

## Motion
Separate, align (150 ms), join (280 ms), create (120 ms). `cubic-bezier(.2,.85,.2,1)`, transform and opacity only, plays once, reduced motion shows the end state.

## Do not
Envelopes, paper planes, monogram letters, chat bubbles or clouds as marks, skulls, any part of the master mark, arbitrary angles, more than three holes, gaps under 1.5u, gradients, glows, bevels, third-party symbols or alphabets.
