# Proposed integration into the REKA Brand Kit

Status: proposal only, not applied · 7 December 2026
Applies after the owner approves decisions 1 to 3 in `review.md`. Until then nothing in `brand-guidelines.html`, `ai-docs/`, `tokens/` or `assets/` changes.

The order follows `AGENTS.md`: guidelines first, then the ai-doc exports, then tokens, then the decision log.

## 1. `brand-guidelines.html` (the master)

| Section | Change | Preview |
|---|---|---|
| 05 Graphic language, after `#motifs` | New section `#tanggam`: "Tanggam construction". Principles, grid, angles, primitives, gaps, holes, colourways, levels L01 to L04, do-nots. States that it builds symbols and never touches the master mark, stripes or UI corners. | `integration/guidelines-section-preview.html` |
| 05 Graphic language, `#motifs` | One sentence: "For new symbols, build with Tanggam (below); for interface instrumentation, reuse these HUD primitives." Resolves conflict T1 without loosening the HUD rule. | same file |
| 05 Graphic language, `#motion` | Add "Assembly: separate, align, join, create" under "Reveal structure", with timings and the reduced-motion end state. | same file |
| 02 Logo, `#product-marks` | Once a mark is chosen: REKA-mail slot with mono, dark tile and light tile downloads and the co-lockup rule (glyph never inside the disc, X clear space from the master). The other reserved slots stay. | after decision 1 |
| 07 Digital UI | One line: app tiles use the product-header cut; OS masks are applied by the platform. | same file |

The guidelines page embeds downloads as base64 (`SRCDATA`). New SVGs would be added to that map the same way existing ones are.

## 2. `ai-docs/`

- New `ai-docs/reka-tanggam.md`, an export of the new section. Draft: `integration/reka-tanggam.md`.
- `reka-design-language.md`: a short "Tanggam" pointer after the stripe system, and the assembly line under Motion principles.
- `REKA_UNIVERSAL_BRIEF.md`: add `reka-tanggam.md` to the brief list ("for icons, pictograms and product glyphs"). No change to the always-true rules.

## 3. `assets/`

- New folder `assets/tanggam/` with `primitives/*.svg`, `sprite.svg` and, after decision 1, `reka-mail.svg`, `reka-mail-small.svg`, `reka-mail-tile-dark.svg`, `reka-mail-tile-light.svg`.
- No existing asset path moves or changes. Exploration files stay in `explorations/tanggam/` as the record.

## 4. `tokens/`

Optional, only if product UI needs it. `tokens.json` and `tokens.css` together (they must stay in step), version 1.2.0:

```css
/* Tanggam symbol geometry (1.2.0): units of a 24-unit glyph grid, not UI pixels */
--tg-grid: 24; --tg-live-inset: 2; --tg-icon-inset: 3;
--tg-gap-clearance: 1.5; --tg-gap-seam: 2; --tg-gap-channel: 2.5;
--tg-chamfer-minor: 2; --tg-chamfer-major: 4; --tg-chamfer-signature: 6;
```

No colour token changes. `site.css` and `site.json` are website exports and are not edited here.

## 5. `guide/`

- `06-decisions-log.md`: one dated entry recording the owner's three decisions.
- `07-open-questions.md`: remove the Tanggam questions once answered (they were added on this branch).
- `01-reconciliation.md`: no change needed; Tanggam introduces no conflict with the October decisions.

## 6. Checks before merge

Re-run `tools/validate.py` and `tools/check-gallery.mjs`; open `brand-guidelines.html` and check the new section at 360, 768 and 1280 px; confirm the new downloads match the files in `assets/tanggam/`; confirm no em dashes. A pull request to the default branch only with the owner's go-ahead.
