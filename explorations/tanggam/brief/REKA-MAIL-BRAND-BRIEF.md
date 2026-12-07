# REKA-mail preliminary brand brief

> **Preliminary.** For product teams and agents starting REKA-mail (also called REKA Email) work in another repository.
> Status 7 December 2026: the mark is chosen by the owner; the Tanggam rules behind it are draft and not yet in `brand-guidelines.html`.
> Source: `haziqfaris/reka-brand-kit`, branch `design/tanggam-creative-language`, folder `explorations/tanggam/`.
> Attach this file together with `ai-docs/REKA_UNIVERSAL_BRIEF.md`. Where the two differ, the universal brief and `brand-guidelines.html` win.

---

## 1. What is fixed and what is not

| Status | Item |
|---|---|
| **Canon** (brand kit, unchanged) | REKA master mark and wordmark, orange `#FB9800`, surfaces and ink, Poppins and JetBrains Mono, chamfer cuts (no border-radius), dot grid, HUD brackets, stripes, motion principles, copy rules |
| **Chosen by the owner** | The REKA-mail mark: SIMPANG, with its registration circle (7 December 2026, `guide/06-decisions-log.md`) |
| **Draft** | Tanggam construction grammar v0.2, the primitive library, the app icon family, Tanggam patterns and illustration levels |
| **Open** | Final product name (REKA-mail or REKA Email), whether it is a confirmed product, its colour family (REKA orange for now), product lockup rules (`guide/07-open-questions.md`, 22 to 24) |

Do not present the draft items as final brand rules in public material. Do not put any of these files into a production build without checking this brief's status first.

## 2. The mark: SIMPANG

**Idea.** *Simpang* is Malay for a junction. One inbound channel, two outbound routes, three plates fitted around them: messages arrive and are routed. It is built with Tanggam (Malay joinery) on the same 45-degree axis as the Scalpel in the REKA master mark.

**Geometry** (24-unit grid):

- 20u live area (2u inset); octagonal plate with four 4u chamfers
- Junction at the centre (12, 12); inbound channel 2.5u wide from the left edge
- Two outbound seams, 2u wide, at 45 degrees, crossing the right-hand chamfers at right angles (no acute corners)
- Registration circle, radius 1.3u, centred at (18.6, 12) in the wedge
- Three parts, all separate at 16, 24 and 32 px

**Files** in `explorations/tanggam/reka-mail/`. Raw links follow the pattern `https://raw.githubusercontent.com/haziqfaris/reka-brand-kit/design/tanggam-creative-language/explorations/tanggam/reka-mail/<file>`.

| File | Use |
|---|---|
| `reka-mail-mark.svg` | Master glyph, `currentColor` (inherits text colour) |
| `reka-mail-mark-small.svg` | 16 to 24 px build: circle removed |
| `reka-mail-mark-orange.svg`, `-ink.svg`, `-black.svg`, `-white.svg`, `-secondary.svg` | Fixed-colour builds |
| `reka-mail-tile-dark.svg`, `-light.svg`, `-orange.svg` | Authored app tiles (square with a 28% top-right cut) |
| `reka-mail-tile-os.svg` | Full-bleed square source for iOS, Android and desktop icons; the OS applies its own mask |
| `reka-mail-favicon.svg` | Browser tab icon (small build on near-black) |
| `reka-mail-pixel.svg` | 8 x 8 pixel build for LED panels and loaders |
| `reka-mail-construction.svg`, `reka-mail-clearspace.svg` | Reference sheets |
| `spec.json` | All values above, machine-readable |

Use the files as they are. Do not redraw, rotate, stretch, outline, add effects to, or recolour them outside the colourways below.

## 3. Using the mark

**Clear space.** X = a quarter of the mark's width on every side. Nothing intrudes.

**Minimum size.** Glyph 16 px (use the small build from 16 to 24 px). App tile 24 px.

**Colourways.**

| Foreground | Background | Contrast | Use |
|---|---|---|---|
| `#FB9800` | `#0B0B0C` | 9.0:1 | Default: app tile, splash, dark UI |
| `#F1F1F0` or `#FFFFFF` | `#0B0B0C` | 17.4:1 | Single-colour dark UI, system tray |
| `#1D1D1D` | `#F7F6F3` | 15.6:1 | Light, public surfaces |
| `#0B0B0C` | `#FB9800` | 9.0:1 | Small accent tiles only |
| `#E65D01` | `#F7F6F3` | 3.3:1 | Coloured glyph on light, 24 px and up |

Never `#FB9800` on a light background (2.0:1, below the 3:1 that graphics need). No gradients, glows, shadows, textures or two-tone fills.

**With the REKA master.** Use the official REKA lockup from `assets/` unaltered, then a thin rule, then the REKA-mail mark and the product name in Poppins 600. Keep the master's own clear space (X = the height of its logomark). Never put the REKA-mail mark inside the REKA disc or merge the two. This lockup is a study until the owner approves product-lockup rules.

**In product UI.** In the sidebar brand header (`ai-docs/reka-ui-components.md`), the mark sits in the 22 px orange header tile in `#0B0B0C`, or stands alone in orange on the dark sidebar.

## 4. Product UI essentials (from the brand kit)

- **Type:** Poppins (UI, headings, body; 400 to 800), JetBrains Mono (labels, timestamps, data; uppercase, tracked 0.08 to 0.14em). No other typefaces.
- **Colour:** near-black `#0B0B0C` home surface; `#161618` panels; `#1D1D20` raised; ink `#F1F1F0`, secondary `#B9B9BD`; orange `#FB9800` for the one primary action and the key path, about 10% of the surface. Public screens are light-first: `#F7F6F3` ground, `#FFFFFF` panels, ink `#1D1D1D`, orange text `#E65D01`.
- **States:** use the kit's state tokens (error, success, warning and their tints, tokens 1.1.0). Do not invent new reds or greens.
- **Corners:** chamfer cuts with `clip-path`, 7 px (chips), 9 px (panels), 12 px (hero), 24 px top-right on the outer frame. No border-radius, except 8 px nav pills and round avatars.
- **Texture and instrumentation:** 20 px dot grid; HUD corner brackets at about 40% accent opacity on hero panels only. Sparse.
- **Tokens:** `tokens/tokens.css` and `tokens/tokens.json`. Copy them; do not edit them in the product repository.

## 5. Icons and graphics (draft Tanggam rules)

Product icons built for REKA-mail should follow the same construction as the mark, so they read as one family:

- 24-unit grid; UI icons in an 18u live area (3u inset), product glyphs in 20u.
- 45 and 90 degree angles only. Solid plates, not outlines.
- Gaps: 1.5 to 2u between fitted parts, 2.5u for a channel; never under 1.5u.
- Chamfers: 2u minor, 4u major, 6u signature; two tiers per icon at most.
- Circles only as registration holes (radius 1.1 to 1.5u, at most three); remove them at 16 and 24 px.
- 1 to 3 plates and at most one key part per icon.

Starting points: the 16 primitives in `explorations/tanggam/primitives/` (with `sprite.svg`) and the icon family studies in `explorations/tanggam/icons/` (Drive, Docs, Calendar, Chat, Tasks, Meet, Hub). The names in that family are illustrative, not a product roadmap.

Secondary graphics (draft): plate tessellation, seam rail, registration grid and pixel field in `explorations/tanggam/patterns/`, used sparsely. The official stripes stay the primary graphic. Illustration: flat first (L01); wireframe (L02) for explainers; matte (L03) and machined (L04) rarely. See `explorations/tanggam/illustrations/`.

Never use envelopes, paper planes, @ signs, letter monograms, chat bubbles or clouds as the product mark or its stand-ins.

## 6. Motion

- Micro-interactions 120 to 150 ms; panels 250 to 300 ms; easing `cubic-bezier(.2,.85,.2,1)`. Animate only transform and opacity.
- **Assembly (draft):** on launch or first view, the three plates separate, align (150 ms), join (280 ms), then the mark takes its colour (120 ms). It plays once, never on a loop. See `explorations/tanggam/motion-demo.html`.
- Respect `prefers-reduced-motion`: show the end state at once.
- No new perpetual motion. Loaders follow the kit (slow, 12 s for small spinners).

## 7. Words

- The product name is REKA-mail for now. REKA in capitals. British spelling.
- Follow the REKA copy rules: no em dashes; no currency figures; flag illustrative figures "(illustrative)"; no fabricated metrics, users, partners or security claims.
- Do not claim encryption, AI features, compliance or certifications until they are confirmed facts. The brand work implies none of them.
- Founder title: "Founder", never CEO.

## 8. Checklist for the product team

- [ ] Use only the files in `reka-mail/`, unaltered, in the colourways above.
- [ ] Small build at 16 to 24 px; full mark at 32 px and up.
- [ ] Mark on near-black by default; ink on light surfaces; never orange on light.
- [ ] Poppins and JetBrains Mono only; chamfers, not radius; orange about 10%.
- [ ] Reduced motion gives a static end state.
- [ ] No unconfirmed feature claims in copy.
- [ ] Check this brief's status before release: once the owner approves integration, the files move to `assets/tanggam/` in the brand kit and this brief is replaced by an ai-doc export.

## 9. Where to look

| Need | File |
|---|---|
| Always-true brand rules | `ai-docs/REKA_UNIVERSAL_BRIEF.md` |
| Colours, type, UI components | `ai-docs/reka-colors.md`, `reka-typography.md`, `reka-ui-components.md`, `tokens/` |
| The Tanggam rules in full | `explorations/tanggam/spec-draft.md` |
| Why SIMPANG, and alternatives | `explorations/tanggam/review.md`, `gallery.html` |
| Decisions and open questions | `guide/06-decisions-log.md`, `guide/07-open-questions.md` |
