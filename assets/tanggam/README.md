# Tanggam assets

Built with Tanggam, REKA's construction language for new symbols (brand-guidelines.html, section Tanggam construction; ai-docs/reka-tanggam.md).

- `primitives/`: the 16 parts on the 24-unit grid, one SVG each, plus `sprite.svg` (symbol ids `tg-<name>`). `currentColor`.
- `reka-mail/`: the REKA-mail mark (SIMPANG). `reka-mail-mark.svg` is `currentColor`; `-orange`, `-ink`, `-black`, `-white`, `-secondary` are fixed colours; `-mark-small.svg` drops the registration circle for 16 to 24 px; tiles, favicon, 8x8 pixel build, construction and clear-space sheets; `spec.json` holds the geometry.

Source and tooling: `explorations/tanggam/` (rebuild with `tools/build.py` and `tools/mark.py`, then `tools/integrate.py`). Do not edit these files by hand.
