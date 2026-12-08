# Proposed integration into the REKA Brand Kit

> **Status, 7 December 2026:** applied on this branch by `tools/integrate.py` (guidelines section `#tanggam`, Motifs sentence, Motion card, REKA-mail product slot, Digital UI tile rule, downloads, `ai-docs/reka-tanggam.md` and pointers, `assets/tanggam/`, tokens 1.2.0). Not merged. Approved by the owner on 8 December 2026 (open questions 22 and 23 closed; guide/06).

Status: proposal only, not applied · 7 December 2026
The REKA-mail mark is chosen (SIMPANG). The rest applies after the owner approves the two remaining decisions in `review.md`. Until then nothing in `brand-guidelines.html`, `ai-docs/`, `tokens/` or `assets/` changes.

The order follows `AGENTS.md`: guidelines first, then the ai-doc exports, then tokens, then the decision log.

## 1. `brand-guidelines.html` (the master)

| Section | Change | Preview |
|---|---|---|
| 05 Graphic language, after `#motifs` | New section `#tanggam`: "Tanggam construction". Principles, grid, angles, primitives, gaps, holes, colourways, levels L01 to L04, do-nots. States that it builds symbols and never touches the master mark, stripes or UI corners. | `integration/guidelines-section-preview.html` |
| 05 Graphic language, `#motifs` | One sentence: "For new symbols, build with Tanggam (below); for interface instrumentation, reuse these HUD primitives." Resolves conflict T1 without loosening the HUD rule. | same file |
| 05 Graphic language, `#motion` | Add "Assembly: separate, align, join, create" under "Reveal structure", with timings and the reduced-motion end state. | same file |
| 02 Logo, `#product-marks` | REKA-mail slot with the SIMPANG mark: mono, dark, light and orange tiles, favicon and pixel downloads; clear space a quarter of the mark's width; co-lockup: official REKA lockup, a rule, then the product mark and name, keeping the master's own clear space. The other reserved slots stay. | gallery #reka-mail |
| 07 Digital UI | One line: app tiles use the product-header cut; OS masks are applied by the platform. | same file |

The guidelines page embeds downloads as base64 (`SRCDATA`). New SVGs would be added to that map the same way existing ones are.

## 2. `ai-docs/`

- New `ai-docs/reka-tanggam.md`, an export of the new section. Draft: `integration/reka-tanggam.md`.
- `reka-design-language.md`: a short "Tanggam" pointer after the stripe system, and the assembly line under Motion principles.
- `REKA_UNIVERSAL_BRIEF.md`: add `reka-tanggam.md` to the brief list ("for icons, pictograms and product glyphs"). No change to the always-true rules.

## 3. `assets/`

- New folder `assets/tanggam/` with `primitives/*.svg`, `sprite.svg` and the REKA-mail set from `explorations/tanggam/reka-mail/` (mark, colour builds, tiles, favicon, pixel).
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

- `06-decisions-log.md`: the REKA-mail choice is logged (7 December 2026); add the grammar and primitives decisions when made.
- `07-open-questions.md`: remove the Tanggam questions once answered (they were added on this branch).
- `01-reconciliation.md`: no change needed; Tanggam introduces no conflict with the October decisions.

## 6. Checks before merge

Re-run `tools/validate.py` and `tools/check-gallery.mjs`; open `brand-guidelines.html` and check the new section at 360, 768 and 1280 px; confirm the new downloads match the files in `assets/tanggam/`; confirm no em dashes. A pull request to the default branch only with the owner's go-ahead.
