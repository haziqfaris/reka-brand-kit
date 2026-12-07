# Tanggam construction specification, draft v0.2

Status: draft for owner approval · 7 December 2026 · supersedes the v0.1 geometry in `README.md` only once approved

Tanggam is how new REKA symbols are built. It applies to product glyphs, app icons, pictograms, secondary patterns and explanatory illustration. It never applies to the master mark, the wordmark, the stripes or Seth Linton, and it does not change UI corner rules.

## 1. Principles

1. **Bentuk (form).** Every glyph is a few plates, not a drawing.
2. **Padan (fit).** Parts meet with an even gap. A gap is a decision, not an outline.
3. **Sambung (connect).** At most one key part locks the others.
4. **Kukuh (strength).** Plates are thick enough to survive 16 px and a laser cutter.
5. **Reka (create).** The meaning comes from how the parts fit, not from a picture of the thing.

## 2. Grid

| Item | Value | Note |
|---|---|---|
| Canvas | 24 x 24 units (u) | 1u = 1 px at 24 px, 2 px at 48 px |
| Live area, product glyphs | 2u inset (20u) | v0.1 had 3u. At 16 px an 18u glyph is 12 px and gaps fall under 1 px. |
| Live area, UI icons | 3u inset (18u) | Keeps optical size consistent beside line icons in product UI |
| App tile | Glyph at 60% of the tile, centred | Authored tile: square with a 28% top-right cut (from the product header) |
| Snap | 0.25u for vertices; holes centred on 0.1u | Generated geometry is rounded to 0.01u |

## 3. Angles

Only 45 and 90 degrees. The rising diagonal (lower-left to upper-right) leads: it is the Scalpel axis, measured at 44.7 degrees on the official SVG. Use the falling diagonal only as a secondary cut inside a glyph that already shows the rising one.

## 4. Primitives

Sixteen named operations, each a function in `tools/tg.py` or `tools/concepts.py`:

| Name | English | Rule |
|---|---|---|
| BLOK | Block | Base plate. Rectangle, optionally chamfered. |
| SERONG | Chamfer | 45-degree corner cut in one of three tiers. |
| BAJI | Wedge | Right-angle triangle on the 45-degree axis. |
| PUTING | Tenon | A tongue that enters a socket. Minimum 3.5u wide. |
| LUBANG | Socket | The opening a tenon enters, with clearance on every side. |
| KAIT | Hook | A bar that turns back on itself. |
| PASAK | Key | One small part that locks two others. At most one per glyph. |
| EKOR | Dovetail | A tenon that widens. Locks in one direction. |
| CELAH | Gap | The stencil gap (see section 6). |
| JAMBATAN | Bridge | Material left in a slot so the plate stays one piece. Minimum 2u. |
| ALUR | Rail | A long notched bar for edges and dividers. |
| TAKUK | Notch | A 45-degree bite that marks alignment. |
| RUJUK | Registration hole | The only curve (see section 7). |
| CELAH SERONG | Slot | A 45-degree slot with bridges. 2.5u wide. |
| GARIS | Hatch | Parallel 45-degree bars, from the public stripe. Patterns only. |
| PIKSEL | Pixel module | 2.5u module (8 x 8 in the live area) for LED, loader and pixel glyphs. |

## 5. Chamfer tiers

| Tier | Size | Use |
|---|---|---|
| Minor | 2u | Softening an outer corner that is not the silhouette's main cut |
| Major | 4u | The cut that defines the silhouette |
| Signature | 6u | One per glyph, at most, where the cut is the idea (BILAH) |

At most two tiers in one glyph. Chamfer corners on opposite diagonals (tl with br, or tr with bl) unless the glyph is about one corner. These are symbol units; UI corners keep 7, 9 and 12 px.

## 6. Gaps

| Name | Width | Use |
|---|---|---|
| Clearance | 1.5 to 2u | Between fitted parts (key in notch, tenon in socket) |
| Seam | 2u | Standard split between plates |
| Channel | 2.5u | A route or slot that carries meaning |

Never under 1.5u (exactly 1 px at 16 px). Keep gaps parallel to the edges they separate. Optical correction: a 45-degree gap may be widened by 0.25u when it sits beside orthogonal gaps of the same nominal width.

## 7. Holes

- Detail hole: radius 1.1 to 1.5u. Signature hole: radius 2.1u, one per glyph at most.
- Centre at least 1.5u plus the radius from any edge or gap.
- Use two holes on one diagonal, or one hole on the key part. Never more than three.
- **Small build:** remove every hole at 16 and 24 px. Holes return at 32 px and above.

## 8. Composition and weight

- 1 to 3 plates plus at most one key. Five-part glyphs (SIMPUL) blur at 16 px.
- Ink cover 55 to 85% of the live area, so glyphs in one family carry the same weight.
- A glyph should still be recognisable as a solid silhouette with all gaps filled.
- Minimum solid feature 2u (1.33 px at 16 px).

## 9. Colour

Mono first. Approved colourways, all from existing tokens:

| Colourway | Contrast | Use |
|---|---|---|
| `#FB9800` on `#0B0B0C` | 9.0:1 | Default on dark, app tiles, splash |
| `#F1F1F0` on `#0B0B0C` | 17.4:1 | Mono on dark, system tray |
| `#1D1D1D` on `#F7F6F3` | 15.6:1 | Public, light-first |
| `#0B0B0C` on `#FB9800` | 9.0:1 | Small accent tiles only |
| `#E65D01` on `#F7F6F3` | 3.3:1 | Coloured glyph on light, 24 px and up |

Never `#FB9800` on light for a glyph (2.0:1). Never gradients, textures, shadows or colour separation between parts. A division colour replaces orange only on that division's product, by the division-colour rule.

## 10. Levels of expression

| Level | What | Where |
|---|---|---|
| L01 Flat | Mono or single-colour plates | Default: product glyphs, diagrams, decks |
| L02 Wireframe | 1px lines, exploded views, JetBrains Mono labels | Documentation, explainers |
| L03 Matte spatial | Isometric extrusion with flat neutral faces | Explanatory illustration |
| L04 Machined | L03 with fine edge lines and orange on the key part only | Flagship moments, sparingly |

No gradients at any level. No mandatory wood or architecture: Warisan (heritage wood) stays a storytelling exception.

## 11. Motion

Separate (start state, parts 3u apart along their own normal) then align (150 ms) then join (280 ms) then create (120 ms: the assembled mark takes its colour). Easing `cubic-bezier(.2,.85,.2,1)`. Transform and opacity only. Plays once on a trigger or on first view, never loops. Reduced motion shows the assembled end state. Demo: `motion-demo.html`.

## 12. Patterns

Plat (plate tessellation), Alur (seam rail), Garis (stencil hatch module), Rujuk (registration grid), Piksel (pixel field), Stensil (stencil sheet). Sparse: one accent piece per view. The official and public stripes stay primary and are never replaced or imitated.

## 13. Do not

Envelopes, paper planes, letters as monograms, generic cloud or chat bubbles as marks, skulls, the REKA disc or any part of the master mark, arbitrary angles, hole confetti, gaps under 1.5u, gradients, glows, 3D bevels, the neon reference colour, third-party alphabets or symbols.

## 14. Validation

`tools/validate.py` and `tools/check-gallery.mjs` check every rule that can be measured: XML, viewBox, canvas bounds, colours against tokens, no raster, gradients or filters, part separation at 16 and 24 px, contrast, copy rules, gallery overflow and interactions. Results: `validation-report.md`.
