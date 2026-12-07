# Tanggam reconciliation audit

Status: exploration · 7 December 2026 · read-only review of the brand kit at `design/tanggam-creative-language` (commit efd2539)

The brand kit is the source of truth. This audit records what Tanggam must respect, where the kit already supports it, where it conflicts, and what stays open. Nothing in `brand-guidelines.html`, `ai-docs/`, `tokens/` or `assets/` was changed.

## Files read

`AGENTS.md`, `README.md`, `FRAMEWORKS.md` (pointer), `brand-guidelines.html` (sections logo-system to governance, text extracted), `ai-docs/REKA_UNIVERSAL_BRIEF.md`, `reka-design-language.md`, `reka-colors.md`, `reka-typography.md`, `reka-ui-components.md`, `tokens/tokens.css`, `tokens/site.css`, `guide/01-reconciliation.md`, `guide/06-decisions-log.md`, `guide/07-open-questions.md`, `guide/08-website-system.md`, every SVG in `assets/` (rendered), `explorations/tanggam/*`, and the six owner reference images (viewed only, not committed).

## What the kit already gives Tanggam

| Kit rule | Source | How Tanggam uses it |
|---|---|---|
| The mark's Scalpel runs on a 45-degree axis | `assets/reka-scalpel.svg`, measured by principal-axis fit of the rendered shape: 44.7 degrees | The rising 45-degree diagonal is the grammar's lead axis. Glyphs share an angle with the master without quoting the disc. |
| Meniscus hatch and Lightning edges cluster at 45 and 135 degrees | `reka-meniscus.svg`, `reka-lightning.svg`, edge-orientation histogram | 45 and 90 degrees only. No other angles. |
| "Reveal structure: use explode/assemble to show how things are built" | `brand-guidelines.html` #motion | Assembly motion (separate, align, join, create) is this principle made specific, not a new one. |
| "Boot, don't bounce"; easing `cubic-bezier(.2,.85,.2,1)`; transform and opacity only | #motion, `reka-design-language.md` | Motion uses that easing and properties; no spring, no overshoot. |
| Product marks: reserved slots, each "relating to its division colour family and designed to sit alongside the REKA master mark" | #product-marks | REKA-mail would be the first product mark in this system. |
| Product tile: square with a 28% top-right cut | `reka-ui-components.md` sidebar brand header | Reused as the authored REKA app tile. |
| Public stripe hatches are 45-degree parallelograms | `reka-pubstripe-piece-*.svg` | Garis (hatch) primitive and ALIR derive from it. The stripes themselves stay untouched and primary. |
| Mark minimum 24 px in UI | #logo-sizing | Product glyphs are tested down to 16 px because favicons and tray icons go there; the master mark keeps its own floor. |

## Rules Tanggam must not break

| Rule | Source | Status in this exploration |
|---|---|---|
| Never redraw, recolour, rotate, stretch or add effects to the mark | `AGENTS.md`, #logo-misuse | Official files embedded unaltered (gallery header, favicon comparison, Scalpel analysis). No candidate uses the disc, the Meniscus, the bolt or the lambda. |
| `#FB9800` is the only orange, about 10% of surface | `reka-colors.md`, #color-usage | Orange is the glyph colour on dark and the key part in L04; layouts stay near-black. |
| Poppins and JetBrains Mono only | `REKA_UNIVERSAL_BRIEF.md` | Gallery and labels use only these. Stencil alphabet reference not turned into a typeface. |
| Chamfer cuts 7/9/12 px, 24 px top-right frame; no border-radius except nav pills (8px) and avatars | `reka-design-language.md` | Gallery uses the three tiers. Two radii only: the documented 8px nav pill in the sidebar mock and the OS mask preview, which the OS applies. |
| Orange on white fails text contrast | `reka-colors.md` | Also fails 3:1 for graphics on `#F7F6F3` (2.0:1). On light, glyphs are ink `#1D1D1D`, or `#E65D01` (3.3:1) when colour is needed. |
| Banned on the site: blobs, glows, rainbow strips, 3D words, fake UI mocks, filler stats | `guide/08-website-system.md` | None used. The three placements in the gallery are labelled illustrative. |
| No em dashes, no currency figures, flag illustrative data | `AGENTS.md` | Checked by `tools/validate.py`. |

## Conflicts and how this exploration handles them

| # | Conflict | Sources | Handling | Needs |
|---|---|---|---|---|
| T1 | Motifs: "Reuse these, don't invent new ones" vs Tanggam's sixteen primitives | #motifs vs this brief | Primitives kept in `explorations/`, presented as a separate named kit that builds symbols, not as new HUD motifs | Owner decision (gallery decision 3) |
| T2 | Glyph chamfer (units of a 24 grid) vs UI chamfer (7/9/12 px) | grammar v0.1 vs design language | Stated explicitly: glyph chamfers are symbol geometry; UI corners keep 7/9/12 px | Confirm in spec |
| T3 | v0.1 3-unit inset vs 16 px legibility | v0.1 vs raster test | 2-unit inset for product glyphs, 3-unit for UI icon keylines | Approve grammar v0.2 |
| T4 | Product marks "relate to division colour" but REKA-mail has no division | #product-marks, `reka-product-families.md` | Shown in REKA orange as a placeholder | New open question |
| T5 | Light background `#EDEFF2` (page) vs `#F7F6F3` (docs) | `guide/01` V2 | `#F7F6F3` | Already settled in 01 |
| T6 | HUD spin 46s vs 12s | `guide/01` V3 | No perpetual motion proposed; assembly plays once | None |
| T7 | Dark Mute `#76767C` is 4.36:1 on `#0B0B0C`, under 4.5:1 for small text | `reka-colors.md` | Gallery captions use the kit's outline token `#8A8A90` (5.7:1) | Note for the kit |
| T8 | Site style says "Co-founder"; kit says "Founder" | `guide/08` vs `AGENTS.md` | Not touched (unrelated to Tanggam); flagged only | Existing open item |

## Risks

- **Letterform readings.** TERIMA can read as a lowercase n, EKOR as a K, KANCING as a chart line. They stay in the comparison but out of the shortlist.
- **Generic icon readings.** LAPIS resembles a common "copy" icon; the Chat and Meet family studies sit close to common UI icons. Fine as family studies, weak as marks.
- **Disc echo.** BILAH's 2.1u hole and slot are strongly REKA, which is the point, but beside the master mark at small sizes the two could be confused. Test in context before choosing.
- **Trademark.** No clearance or uniqueness search has been done. Simple geometric marks need one before adoption.
- **Third-party references.** The six images are someone else's work with unknown rights. They are not in this repository and nothing was traced. `.gitignore` now blocks `explorations/tanggam/visuals/` and `references/`.

- **REKA-mail (SIMPANG) arrow reading.** The wedge and channel can read as a back or share arrow at a glance. Test in context beside real UI icons.

## Asset provenance

Every exploration SVG is generated by `tools/build.py` from operations in `tools/tg.py` and definitions in `tools/concepts.py`. No reference image, generated board or official mark geometry is used as source geometry. Official files appear only embedded, unaltered, in `gallery.html`.
