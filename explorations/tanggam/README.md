# TANGGAM / REKA Creative Language
Status: exploration, owner review required · 7 December 2026
Scope: extension of REKA Brand Kit, not a rebrand.

## Start here
This handover consolidates the design discussion that began with REKA-mail. Read the repository's README, brand-guidelines.html (visual master), ai-docs/REKA_UNIVERSAL_BRIEF.md, reka-design-language.md, reka-colors.md, reka-typography.md, reka-ui-components.md (under ai-docs), tokens/, guide/01-reconciliation.md and guide/08-website-system.md before designing. The current master and subsequent recorded decisions govern. Do not treat exploratory boards as authoritative. See [Claude handover](CLAUDE-HANDOVER.md), [visual archive index](VISUAL-ARCHIVE.md), and [editable glyph study](glyph-study.svg).

## Decision record
- User asked for several REKA-mail logo concepts; initial envelope, paper-plane, R/M and conventional mail imagery were rejected. Subsequent generic gradient SaaS marks were not adopted.
- User identified AntaraX's Batik inspiration as the reference for a distinct REKA cultural inspiration. We explored Tanggam (joinery), Ukiran (carving), Anyaman (weaving), Songket (textile). User accepted Tanggam. Use joinery as a metaphor for purposeful components, fit, connection, modularity and ingenuity; avoid claiming specific historic construction techniques without research.
- User explicitly required compatibility with existing Minimal Cyberpunk REKA Brand Kit. That is the controlling direction. Tanggam is the underlying creative construction logic, NOT a new master logo, design system replacement, or mandatory architectural/wood aesthetic.
- User supplied six visual references: industrial plate shapes, stencil primitives, mechanical skull glyphs, orange abstract symbol grids, pixel glyphs and modular stencil alphabets. Interpret their visual grammar rather than tracing or copying them.
- User has not selected any final REKA-mail mark, approved new fonts, approved a final geometry spec or authorised a master-logo redesign. "Go" authorised exploration.
- Working names: TANGGAM / REKA Creative Language; The Art of Assembly (creative philosophy, not a replacement tagline). Mission remains Enable People to Create (respect canonical casing in source). AntaraX Batik is a user-stated premise; do not revise its independent brand kit.

## Brand compatibility / non-negotiables
Read current sources at implementation time. Verified on default branch claude/inspiring-davinci-6ehjo4:
- Existing disc mark: Meniscus (Order/structure), Scalpel (Discovery), Lightning (Chaos); lambda A wordmark. Use official SVGs, never generated approximations. Preserve Seth Linton and existing stripe assets.
- Official orange #FB9800, ~10% surface accent, not a background default. Public light-first #F7F6F3, ink #1D1D1D, panel #FFFFFF, line #E5E4E1. Internal dark #0B0B0C, surface #161618, raised #1D1D20, ink #F1F1F0. Existing highlight/secondary and state tokens retain their roles. Division colours remain meaningful, not decorative.
- Poppins (display/body/UI) and JetBrains Mono (technical/data labels). No replacement typography. Experimental stencil glyph alphabet may be studied as decorative graphics only, never as a default font or replacement wordmark.
- Chamfered brand UI: 7/9/12px micro/medium/large; 24px single top-right outer frame where appropriate. No generic rounded brand UI; preserve documented exceptions (nav pills, avatars and existing website-specific trays). OS-required app icon masks are separate from authored UI.
- Dot grid 20px; HUD brackets with ~40% accent opacity where appropriate; official and public stripes from real SVGs. Sparse instrumentation, never decorative clutter. Existing website rules ban filler metrics, fake UI mocks in production, blobs, rainbow strips, decorative glows, etc. Mockups here are illustrative only.
- Motion: 120–150ms micro, 250–300ms panels; slow HUD spin on brand pages (~46s), 12s on small loaders per reconciliation; respect reduced motion. No new perpetual motion by default.
- Existing June master and October/November decisions differ; follow guide/01-reconciliation.md and guide/08-website-system.md for current use; do not resolve unrelated portfolio/copy disagreements silently. Do not edit website-exported tokens directly.

## Six exploratory expressions
Asas (foundation: simple, flat), Struktur (engineering: exploded diagrams), Futuristik (advanced research/hero material), Warisan (heritage storytelling, selective wood), Modular (reconfigurable product family), Dinamik (motion/assembly). Early boards were architectural and frequently used fabricated REKA logos, rounded UI, too much orange, inaccurate type and different neutrals. Archive as exploration only. Proposed hierarchy: Asas default, Modular product, Struktur documentation, Dinamik motion, Futuristik flagship, Warisan selective storytelling. No usage percentages are standards.

## Proposed geometry v0.1 (not yet approved)
Bentuk/Form, Padan/Fit, Sambung/Connect, Kukuh/Strength, Reka/Create. Construct with purposeful block, tenon, socket, wedge, hook, key. Propose 24x24 normalized grid, 3-unit safe inset, 2-unit chamfer, 45/90-degree cuts, 2–3 major components, consistent gaps, optical correction where necessary. Curves are allowed only with clear purpose (e.g. circular registration holes); original master mark exempt. These are symbol rules, not a change to UI corner pixels. Optional plate holes, seams, notches, stencil gaps, modular rails, cut corners and negative space should have coherent placement. Simplify holes and details at small sizes. Test single-colour black/white, orange-on-dark, dark-on-light, 16/24/32/48/64 px, high contrast, silhouette and favicon. No dependence on gradients, texture, 3D, shadows or colour separation. Avoid arbitrary blocks, aggressive military/skull imagery in mail, and generic tech marks. Respect intellectual property: references are inspiration, not templates.

## Visual expression
L01 flat primary glyphs; L02 technical wireframe and exploded diagram; L03 spatial matte neutral components for explanatory illustrations; L04 signature precision-machined material only where suitable. Flat-first, not a furniture or architecture brand. Keep orange restrained, never force all graphics into blocks. Assembly motion: separate, align, join, create; use transform/opacity, reduced-motion static end state; motion should clarify function rather than distract. Patterns: sparse plate tessellations, seams, rails, stripes and stencil modules; original stripes remain authoritative.

## REKA-mail exploration
Function metaphor: message exchange, routing, connection, organised communication. No envelope, folded paper, paper plane, R/M letter monogram, generic cloud or gradient SaaS symbol. Six concept names: Exchange (complementary halves), Route (offset paths), Hub (convergent elements), Flow (directed progression), Layer (stacked context), Link (joining parts). Earlier board emphasised Exchange, but this is not a user selection. Latest user references shift direction to flat, bold, mechanical/stencil glyphs with occasional precision holes, distinct silhouettes and modular cuts. Generate additional original designs, not just repetitions of Exchange. Consider both asymmetrical and balanced forms. No actual security/compliance/AI feature claims inferred from generated copy. Product naming and scope remain to be confirmed. Future mail/drive/docs/calendar/chat/tasks/meet/hub icon family was illustrative, not confirmed product roadmap.

## Roadmap
1. Creative foundation: Tanggam accepted.
2. Six visual exploration boards: completed as concepts.
3. Brand kit reconciliation: read-only review completed.
4. Minimal Cyberpunk × Tanggam revised boards: explored.
5. Geometry grammar: draft, validate.
6. REKA-mail product glyphs: explored, refine using latest references; owner selects.
7. Illustration, stencil pattern, motion and reusable icon system: pending detailed implementation.
8. Integrate into brand master only after approval, regenerate exports and tokens only as needed.
9. Claude Code review, testing, implementation and PR; approval required before merge.

## Exploration round 2 (7 December 2026)

Start with [review.md](review.md), then open [gallery.html](gallery.html). Everything below is draft and lives only in this folder.

| File | What |
|---|---|
| [review.md](review.md) | Decisions needed, shortlist, every candidate with its risks, canon/draft/rejected |
| [gallery.html](gallery.html) | Interactive review gallery (self-contained) |
| [audit.md](audit.md) | Reconciliation with the brand kit: rules, conflicts T1 to T8, risks, provenance |
| [spec-draft.md](spec-draft.md) | Construction grammar v0.2 (revises v0.1 below; not approved) |
| [integration-proposal.md](integration-proposal.md), [integration/](integration/) | Proposed changes to the guidelines, ai-docs, assets and tokens, with previews |
| [validation-report.md](validation-report.md) | SVG, small-size, contrast, brand-rule and gallery checks |
| [brief/REKA-MAIL-BRAND-BRIEF.md](brief/REKA-MAIL-BRAND-BRIEF.md) | Preliminary REKA-mail brand brief for product teams in other repositories |
| `reka-mail/` | The chosen REKA-mail mark, SIMPANG refined: mono, colours, tiles, favicon, pixel, construction, clear space, spec |
| `candidates/` | 15 round-2 REKA-mail candidates, each with a 16 to 24 px build |
| `primitives/` | 16 primitives and `sprite.svg` |
| `icons/` | 8 app family studies (illustrative names) and `tiles/` |
| `patterns/`, `illustrations/` | 6 patterns; L01 to L04 illustrations |
| [motion-demo.html](motion-demo.html) | Assembly motion with reduced-motion mode |
| `tools/` | The generator (`tg.py`, `concepts.py`, `build.py`), validator and gallery builder |

Roadmap update: the owner chose SIMPANG for REKA-mail (7 December 2026); it is refined in `reka-mail/`. Steps 5 (geometry grammar), 6 (REKA-mail glyphs) and 7 (illustration, pattern, motion and icon system) are drafted and validated; each waits for the owner decisions in review.md. Step 8 (integration) is proposed, not applied.

## Deliverable boundaries
Current branch is a design exploration handoff. No master assets, existing tokens, website or product code changed. Generated board marks/stripe approximations and text are not official assets. All dimensions, glyph examples and proposed extensions are subject to review.