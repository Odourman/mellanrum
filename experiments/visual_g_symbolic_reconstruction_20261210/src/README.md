# MELLANRUM Visual G — maintainable symbolic reconstruction

Exact reconstruction for MAIN VII / HEALTH Track B. **Not the lost original authoring workspace.** The new source is suitable for review as a maintainable replacement of the *same* binary. No new ROM candidate and no G1 color work.

## Build

Use the approved shared ATARI2600 TOOLCHAIN and obtain a fresh actual `SMOKE_PASS` (see project order; use the official X11 helper when needed). In this directory:

```sh
python3 generate_art.py
python3 generate_logic.py --check
/path/to/approved/dasm r3.asm -f3 -or3.bin -lr3.lst -sr3.sym
sha256sum r3.bin
```

Expected: 16384 bytes, SHA256 `29f7e97d9c5ad1a510530d07a1abed835b529126c5c2c6bdf3212716e882a25d`. The normal build consumes only the assembler, includes and the editable map/art sources. It neither reads nor patches the reference ROM. `extract_art_reference.py` is a one-time extraction provenance aid, not a build step. Do not use any older generator that overwrites these files. All frozen inputs and output identities must remain intact.

- `r3.asm`, `music_b.inc`, `logic.inc`: parent AV assembly, unchanged audible/gameplay machine bytes. RAM aliases added for G and original bank3 replaced with include.
- `prep.inc`: parent position and clipping logic; text include redirects to reconstructed code. Cross-bank references resolve to the G sprite addresses.
- `text_g.inc`: reconstructed labeled binary-to-BCD, glyph packing, centered number, split codes, text bands and timing; native instructions, not raw code bytes.
- `bank3.inc`: reconstructed labeled game/coda palette selection, per-cell pointer preparation, 30-line asymmetric PF kernel and exact F6 gateways. Timing-sensitive instructions and padding are deliberate.
- `art_g.json`: editable top-down bitmap strings, palettes, digit glyphs, static text; extracted from G's data and given new semantic names. Some unused legacy tables remain for identity. `locked_maps.json`: exact map projection from AV parent, checked against approved R3.
- `generate_art.py`: computes terrain pair templates, symbolic low-pointer arrays, color profiles, padded sprites, packed text and BCD tables; independent of ROM. `terrain_g.inc`, `sprites_g.inc`, `text_data_g.inc` are reproducible generated data, not code dumps.
- `generate_logic.py`: optional exact recreation of the parent's logical map/score table source (`--check` does not write). Original `logic.inc` is preserved.

See the complete source/evidence package for dual clean-build procedure, native tests, frozen inputs and bank/RAM contracts. MAIN/owner must approve this reconstructed source before a separately authorized color experiment. Never merge or release from this branch.
