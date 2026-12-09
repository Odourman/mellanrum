# MELLANRUM MAIN VII – GRAPHICS/AUDIO technical handoff
**SOURCE_ONLY / NO_ROM_EDIT / DESIGN_SELECTION_PENDING / NO_CUTOVER**

## Art recommendation
A ANDNINGSSKOG. Same accepted Replay R3 8×6 cells and twenty 6-scanline PF bytes per row; 23 maps (15 campaign, 8 B) and same bird/hunter/spawn/stone cells. Real source lock via [full ZIP](https://drive.google.com/file/d/1gV4oD9RmSBWYxUSqfpUnlxmc5h1jB9NV/view), verified local SHA256 `baf10bbcd0bdbe5138de337b9d2ccaeb48594d8fd63cef150fc5e122f1a8cf34`.

PF tree family A 5 nibbles: `$2,$6,$7,$F,$2`; stone `$4,$E,$F,$B,$6`. Neighbour crown-edge trimming is determined **at art-row generation time**; remains blocked per original logic. No new occupied cell. Header/title/score rendered separately as **graphics concepts**, not new text kernel.

The separate colored glow study is **NOT** a proven native effect: stone+trees share COLUPF. Stay with PF same-color visual faceting and negative clearing unless a later targeted HEALTH raster proof justifies midline register writes/other objects.

P1 Presence uses 8x20 by 4 headings with 3 subframes; exact tables in ART_A_SOURCE_ONLY.json and complete ABC masks (all R3 maps) in Drive ZIP. Intended P1 sprite always at original hunter cell; shape jitters only in pixels and **does not move the hunter**. Full heading ambiguity at actual 1x and overlapping colors not resolved without native testing. U3 sprites and Music B unchanged.

## Risks, expected instruction costs
- F6 standard 4×4096, 128B RIOT RAM, TIA 76cycles/line, 262NTSC; no new conventional RAM/cart or coprocessor.
- Map art raw 23*6*20=2760 bytes; unique20row 43 implies 998 bytes **idealized** 860 dictionary plus138 indices; G actual bank free-space and row-decoder missing original symbolic source are **UNMEASURED**.
- Presence 3phase 240 raw sprite bytes (+160 over 80 one-frame). R2 30byte-padded build would be 360 (+240 over 120). A static 4-heading reserve can save all additional bytes if selected future compiler cannot fit.
- PF / P1 palette changes must be applied at original VBLANK or safe setup; no new raster writes in this design. Display width single P1=8, all directions are explicit 8wide native masks; not a 20px turned sprite.
- U3 P0 and P1 shadow overlap, PF stone under them, critical object layering and NUSIZ/HMOVE/clocks remain **UNTESTED** in new ROM. No automatic spare scanlines or register slots.
- REAL G source is **not yet recovered symbolically**, so this is not a ready-to-apply patch. HEALTH research is independently scoped. Art handoff does not authorize implementation.

## Model gates from exact locked R3 maps
23×3/69 map occupancy passes; all original tree / stone and empty cells preserved. 36 stone overlap art-only tests, >=218 residual PF pixels. 4 heading × 3 subframes each, 3 candidate families, nearest Hamming between different basic directions: A33/B32/C46. 14-page illustrated PDF + exact JSON, GIF and 30-tech matrix in ZIP. All model images explicitly marked SYNTHETIC and none claimed as actual Gopher/Stella results. Actual Visual G source images in ZIP in G_ACTUAL archive folder with separate provenance.

**MAIN recommendation:** choose A after human native-size visual review, B as contrast reserve, reject C for production without detailed readability proof. Avoid art-based changes to puzzles, R3 HTML, score, Music B or cutover. Future G HEALTH byte/source gate separately, and user authorizes later integration only when ready.
