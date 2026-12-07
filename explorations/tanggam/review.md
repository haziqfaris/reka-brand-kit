# Tanggam review: for the owner

Status: REKA-mail mark chosen (SIMPANG) and refined; two decisions left · 7 December 2026
Gallery: `gallery.html` (open locally) or the published review link in the project thread.

## In one paragraph

Minimal Cyberpunk stays REKA's identity. Tanggam becomes the construction language for new symbols: plates, one key, even gaps and at most one registration hole, cut on the 45-degree axis that the official Scalpel already uses. Fifteen original REKA-mail candidates were built from sixteen primitives, tested at 16 to 64 px on dark and light, and three are shortlisted. Nothing has been merged and the master is untouched.

## Update: REKA-mail is SIMPANG

The owner chose SIMPANG (candidate 11) on 7 December 2026. It is refined in `reka-mail/` (built by `tools/mark.py` from `tools/simpang.py`):

- **Kept:** the idea. One inbound channel, two outbound routes, three fitted parts around a junction.
- **Fixed:** the round-2 version had knife-point corners at top and bottom right. The refined mark chamfers all four corners by 4u and moves the junction to the centre, so the two 45-degree seams cross the right-hand chamfers at right angles. Every corner is now 90 or 135 degrees.
- **Circle:** the registration circle stays in the wedge (r1.3u at 18.6,12), at the owner's request after a version without it. It drops out in the 16 to 24 px build (`reka-mail-mark-small.svg`) and the favicon.
- **Spec:** 24u grid, 20u live area; inbound channel 2.5u; outbound seams 2u; three parts, all separate at 16, 24 and 32 px; clear space a quarter of the mark's width; minimum 16 px (tile 24 px).
- **Files:** `reka-mail-mark.svg` (currentColor), `reka-mail-mark-small.svg`, plus orange, ink, near-black, white and secondary-orange builds; dark, light and orange tiles; an OS-mask source; favicon; 8x8 pixel build; construction sheet; clear-space sheet; `spec.json`.
- **Refinement path:** twelve variants (A to L, L final) and a pixel test in the gallery's REKA-mail section, with why each was kept or dropped.
- **Risks to watch:** the wedge plus channel can read as a "back" or "share" arrow at a glance, and the circle in the wedge can suggest an eye. Test it in the product beside real UI icons.

The icon family, illustrations L01 to L04 and the assembly motion now use SIMPANG.

## Decisions needed (round 2, kept for the record)

| # | Decision | Options | Recommendation | Blocks |
|---|---|---|---|---|
| 1 | REKA-mail mark | Any of the 15; shortlist PASAK, BILAH, LALUAN | Decided: **SIMPANG** (owner, 7 Dec) | Done |
| 2 | Grammar v0.2 | Approve, adjust, or keep v0.1 | **Approve** (see `spec-draft.md`) | Integration into the guidelines |
| 3 | Primitives vs the Motifs rule | Allow as a separate Tanggam kit; fold into Motifs; keep exploration-only | **Separate Tanggam kit** | Adding a guidelines section |

Also open, not blocking: is REKA-mail a confirmed product, and which colour family does it take (REKA orange as placeholder)? Added to `guide/07-open-questions.md`.

## Round-2 shortlist (superseded by the owner's choice)

1. **01 PASAK (key).** The most Tanggam: a real joinery idea (the peg) told in two plates and a key. Its gap runs on the Scalpel axis, so it belongs to REKA without quoting the disc. Three parts, all separate at 16 px.
2. **06 BILAH (blade).** The simplest and most legible: one plate, one 45-degree slot, one hole. Easiest to own at favicon size; least joinery story; test beside the master mark before choosing.
3. **02 LALUAN (route).** The clearest function metaphor: a channel routed through a plate. Strong on every surface; a less unusual silhouette.

## All candidates

Min gap is the narrowest gap in the 16 px build. "Separate at 16 px" is the raster test in `validation-report.md`.

| # | Candidate | Metaphor | Parts | Min gap at 16 px | Separate at 16 px | Ink | Risk | Status |
|---|---|---|---|---|---|---|---|---|
| 01 | PASAK (Key / peg) | Link | 3 | 1.33 px | yes | 71% | Diamond key can read as a target at a glance | Shortlist |
| 02 | LALUAN (Route) | Route | 2 | 1.67 px | yes | 80% | Less unusual silhouette | Shortlist |
| 03 | EKOR (Dovetail) | Exchange | 2 | 1.17 px | yes | 77% | Can read as K | Draft |
| 04 | TERIMA (Receive) | Exchange | 2 | 1.0 px | yes | 77% | Can read as lowercase n | Draft |
| 05 | SIMPUL (Node) | Hub | 5 | 2.12 px | yes | 58% | Five parts, busy at 16 px | Draft |
| 06 | BILAH (Blade) | Route | 1 | 1.67 px | yes | 79% | Strong disc echo beside the master at small sizes | Shortlist |
| 07 | TUKAR (Exchange) | Exchange | 2 | 2.0 px | yes | 76% | Close to the v0.1 study | Draft |
| 08 | KANCING (Clasp) | Link | 2 | 1.47 px | yes | 80% | Can read as a chart line | Draft |
| 09 | LAPIS (Layer) | Layer | 2 | 1.33 px | yes | 68% | Close to a common copy icon | Draft |
| 10 | ALIR (Flow) | Flow | 3 | 1.33 px | yes | 46% | Light weight (46% ink); close to stripe hatch | Draft |
| 11 | SIMPANG (Junction), chosen and refined | Hub | 3 | 1.33 px | yes | 79% | Can read as a share or play arrow | Draft |
| 12 | JARI (Finger joint) | Link | 2 | 1.17 px | yes | 63% | Busy seam at 16 px | Draft |
| 13 | SUSUN (Arrange) | Layer | 1 | 1.47 px | yes | 74% | Close to Meniscus hatch and the stripes | Draft |
| 14 | KEPING (Piece) | Exchange | 2 | 1.57 px | yes | 86% | Plain; folded-corner reading | Draft |
| 15 | PIKSEL (Pixel) | Exchange | 3 | 1.67 px | yes | 62% | Pixel only; weaker at large sizes | Draft |
## What is canon, draft and rejected

| Status | Items |
|---|---|
| Canon (unchanged) | Master mark and its three forces, lambda wordmark, stripes, Seth Linton, colour tokens, Poppins and JetBrains Mono, chamfer 7/9/12 px, HUD and dot grid, motion principles |
| Chosen, not yet in the kit | REKA-mail mark SIMPANG (`reka-mail/`) |
| Draft (this branch) | Grammar v0.2, 16 primitives, 15 REKA-mail candidates, 8 icon family studies, 6 patterns, L01 to L04 illustrations, assembly motion, integration proposal |
| Rejected | Envelopes, paper planes, R/M monograms, generic gradient SaaS marks, literal skull imagery, generated board logos and stripe approximations, the neon reference colour, any traced or copied reference form |

## How the brief was answered

| Task | Where |
|---|---|
| 1 Reconciliation with the kit | `audit.md`; gallery #reconcile |
| 2 Challenge and improve the grammar | `spec-draft.md`; gallery #grammar (nine rules, five revised with evidence) |
| 3 At least 12 REKA-mail concepts | 15 in `candidates/` (each with a 16 to 24 px build); gallery #mail, #matrix, #recommend |
| 4 Primitive library | `primitives/` and `primitives/sprite.svg`; gallery #primitives |
| 5 App icon family | `icons/` and `icons/tiles/`; gallery #icons (illustrative names, not a roadmap) |
| 6 Secondary graphics, patterns, illustration, motion | `patterns/`, `illustrations/`, `motion-demo.html`; gallery #patterns, #illustration, #motion |
| 7 Interactive gallery | `gallery.html` |
| 8 Integration proposal | `integration-proposal.md`, `integration/` |
| 9 Validation | `validation-report.md` (all checks pass) |
| 10 Commit to the branch | This branch; no merge, no pull request opened |

## Rebuilding

From `explorations/tanggam/`: `pip install shapely pillow`, then `python3 -I tools/build.py`, `python3 -I tools/validate.py`, `python3 -I tools/gallery.py`, `node tools/check-gallery.mjs`, and `python3 -I tools/validate.py && python3 -I tools/gallery.py` again to fold the gallery checks into the report.
