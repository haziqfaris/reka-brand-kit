# 06 Decisions log

Newest first. Earlier strategy changes: `reference/strategy/` (playbook v0.3, amendments, RECONCILIATION).

## 11 December 2026: PLExyz moves under Harmonik

- **PLExyz sits under Harmonik, not AntaraX** (owner, haziqfaris: "properly sync where PLExyz product family under Harmoniks then under REKA. Right now it is under AntaraX which should be under Heuristiks"). The structure is REKA › Harmonik › PLExyz (Grid, Crowd, Trace and the concepts), beside REKA › Heuristik › AntaraX. This restores the guidelines' own placement (PLExyz as Harmonik's flagship) and settles reconciliation P1; the October rule that PLExyz is an AntaraX product in the Edge family no longer applies.
- **The PLExyz name stays** as Harmonik's spatial line.
- **Division names end in "-ik"** (owner: "it should be Malay ish, so it should -ik"): Harmonik, Heuristik, Kinetik, Esoterik. The "-iks" names (Heuristiks, Esoteriks, Data Harmoniks, Tempa Harmoniks) are REKA's internal frameworks, not divisions. This closes the AntaraX kit's open question 34.
- **Assets:** the approved PLExyz marks (AntaraX kit, 11 October 2026) are copied unchanged into `assets/harmonik/plexyz/` The Harmonik emblem concepts stay private in `haziqfaris/plexyz` until approved. The Harmonik sheet is [10](10-harmonik.md).
- **Not yet decided:** the credit line, one purple, the Harmonik mark and domains (open questions 18 to 21). `brand-guidelines.html` already places PLExyz under Harmonik and is unchanged.

## 13 November 2026: states, tints and surface steps (tokens 1.1.0)

- **The kit owns REKA's state colours** (error, success, warning, each with a tint and, for warning, an ink), light and dark, the orange tint and its ink, the light surface steps 1 to 4, an outline for controls, and three dark steps (sunken, surface 3, surface 4). Owner: "Do all", on open question 17 and its recommendation. Added to `brand-guidelines.html` (Color, "States, tints and surface steps"), `ai-docs/reka-colors.md` and `tokens/` 1.1.0.
- **Where a colour was close to one the kit already had, the kit's won:** the orange tint is reka.re's `#FFF2DF` (RESAM had `#FFF1DC`); secondary text is Ink 2 `#565656`; dividers are Line `#E5E4E1`; on dark, secondary text is Ink 2 `#B9B9BD`, outlines are Mute `#76767C` and dividers are `#26262C`. The one exception is the outline for controls: Ink 3 `#9A9A9A` is only 2.6:1 on the ground, under the 3:1 a control's border needs, so `#8A8A90` (3.2:1) is added.
- **Checked:** every text colour against its own tint at WCAG AA or better (5.2:1 to 10.4:1).
- **Who takes them:** RESAM's kickoff look takes them with its sync script (its backlog B-33). The diagram colours stay RESAM's.

## 17 October 2026: REKA Almanac typefaces

- **The REKA Almanac may use typefaces beyond Poppins and JetBrains Mono.** The Almanac (`haziqfaris/reka-almanac-blog`) is a fiction blog in which two keepers record each topic: Luma Raia (hopeful) and Nyx (doubting), who overwrites her by hand. Its two hands need two materials:
  - **Luma Raia:** Cinzel, Cinzel Decorative and Cormorant Garamond, on aged parchment, with square double-ruled frames rather than chamfer cuts.
  - **Nyx:** Rock Salt, a handwritten face, in `#FB9800` on near-black.
- **REKA stays underneath:** JetBrains Mono for labels, chamfer cuts on REKA surfaces, the HUD, the three forces of the mark, and only official assets, unaltered. The Almanac's runes are built from the parts of the official and public stripes and used as single glyphs. The stripes themselves are tiled as `ai-docs/reka-stripe-web.md` shows.
- **Scope:** the Almanac only. Every other REKA site, document, deck, product UI and campaign keeps Poppins and JetBrains Mono, and `brand-guidelines.html` is unchanged.

## 10 October 2026 (night): Ripple and Loom

- **Intelligent Automation is built on AntaraX Ripple**, not Loom. Yara takes work from manual to digital; Ripple automates it from there.
- **AntaraX Loom is data synthesis:** data from many sources woven into one picture, and synthetic data where real data is short or sensitive. This is close to the guidelines' original "Loom (ingest)". Full record in the AntaraX kit's decisions log.

## 10 October 2026 (evening): reka.re Phase 3

- **2016 drive direction: Melaka to Kuala Lumpur.** Press accounts saying KL to Melaka are wrong on this point; REKA's own 2023 decade post was also wrong. The car model is still open.
- **reka.re home logo strip stays** as is: Murata, Perodua, MARii, Autoware, TIER IV.
- **reka.re product pages stay, in AntaraX branding on REKA's theme.** /plexyz, /tinara, /antarax and /products describe the products as AntaraX products from REKA's research (October facts: PLExyz Grid and Crowd, Tinara as B2B intelligence, AntaraX as the product line) and link to antarax.ai. They show the AntaraX mark and family colours on REKA's light surface with chamfer cuts.
- **Public surface is light-first** (guidelines V1): `#F7F6F3` ground, `#1D1D1D` ink, `#E65D01` for orange text on light. Dark (`#0B0B0C`) stays for the hero, the Lab, the nav, the footer and calls to action. Calls to action are dark with one orange button, not full orange bands.
- **Primary line: "AI for the physical world."** It is the home page headline. "Built for Progress" stays as a campaign line (the /about/progress page, the footer).
- **Method: SEE → PROVE → BUILD → ADVANCE** replaces the six stages (Diagnose to Run) on reka.re.
- reka.re now carries the four divisions (About and the footer), "recognised" for Frost & Sullivan, and "Malaysia's first self-driving car on open roads" wherever the 2016 car is named.

## 10 October 2026

- **REKA Brand Guidelines v1.0 adopted as the master** for the REKA brand kit: `brand-guidelines.html` at the repository root, its briefs in `ai-docs/`, its assets in `assets/`. Conflicts with later product decisions are listed in 01 Reconciliation until the guidelines are updated.
- **reka.re becomes multi-page** once the AntaraX work is finished; the plan comes first (direction in 07).
- **Brand kits split:** REKA and AntaraX each have their own brand kit repository, the reference for all development and marketing.
- **Managed AI runs the AntaraX closed pilots.** Frame, PLExyz Crowd, Angka, Tinara, Loom and Motion are offered as closed pilots run by REKA's Managed AI.
- **Company pages:** About, careers and legal for AntaraX live on reka.re. AntaraX keeps its own product story at antarax.ai/story; the full REKA story belongs on reka.re.
- **REKA-hosted product pages** use AntaraX branding on REKA's theme: professional, minimal cyberpunk, with a bit of the REKA orange gradient.
- **Every AntaraX illustration includes REKA, AntaraX and Seth** cameos.
- **Mole** is the event-technology collaborator (mole.is, sense.mole.is).
- **Shared blog:** recommended at reka.re/blog (not yet confirmed).
- **Staging Worker** `antarax-ai-staging` is to be deleted (owner's Cloudflare action).

## June 2026

- REKA Brand Guidelines v1.0 and its ai-docs exports (positioning "AI for the physical world", four divisions, colour system, Poppins and JetBrains Mono, chamfer cuts, HUD graphic language, stripes, dashboard system).

## 9 October 2026

- Founder-confirmed early history (2013–2016) and the 2018–2021 and pandemic chapters added to the REKA story draft.
- "Malaysia's first self-driving car" stays a REKA-only claim.
- Frost & Sullivan: "recognised", not "award".

## 7 October 2026

- Kinetik named as REKA's autonomy and robotics division; graduation rule added; the AntaraX bridge points to Yara first; REKA no longer sells PLExyz, Tinara or AntaraX as its own products (playbook v0.3).
