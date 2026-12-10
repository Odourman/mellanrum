# Visual G reconstructed native contracts

Scope: exact Visual G, not Andningsskog G1; no new art, rendering changes or behavior. All addresses below are reconstructed from the native listing and frozen binary, not inferred original author naming. Low-address envelopes include alignment and data, not measured free space.

## F6 layout and reset

| Bank | Contents | Low envelope | Next gateway | Nominal gap to gateway |
|---|---|---:|---|---:|
| 0 | Parent Music B/HF-Q01 and causal cues | $F000..$F429 (1066 B) | $FFB0 | 2950 B |
| 1 | Parent logic, occupancy, variants, scores | $F000..$F4DE (1247 B) | $FFB3 | 2772 B |
| 2 | Sprite prep, text and generated BCD/glyph data | $F000..$FBB0 (2993 B) | $FF93 | 994 B |
| 3 | Active field/coda, terrain and sprite data | $F000..$FC5D (3166 B) | $FF90 | 818 B |

The physical ROM has four 4096-byte banks. `org` uses physical file offsets, `rorg` uses $F000–$FFFF bank-local CPU addresses. F6 hotspots $FFF6/$FFF7/$FFF8/$FFF9 select banks 0/1/2/3. Do not move trampoline instructions independently. Every bank has reset vector $FFE0; BIT $FFF9 selects bank3 and execution continues at $FFE3 with JMP $F000 (Init). No extra RAM/chip, no mapper changes.

| From | Exact switch and continuation | To |
|---|---|---|
| 3 VBLANK | $FF90 BIT $FFF8 -> bank2 $FF93 JMP $F000 | 2 PrepFrame |
| 2 game prep | $FF96 BIT $FFF9 -> bank3 $FF99 JMP VBlankContinue | 3 game renderer |
| 2 text or 3 game overscan | $FFB0 BIT $FFF7 -> bank1 $FFB3 JMP $F000 | 1 Logic |
| 1 logic | $FFC0 BIT $FFF9 -> bank3 $FFC3 JMP $F003 | 3 OverscanWait |
| 3 overscan | $FFC6 BIT $FFF6 -> bank0 $FFC9 JMP $F000 | 0 MusicFrame |
| 0 music | $FFD0 BIT $FFF9 -> bank3 $FFD3 JMP WaitTimer | 3 frame wait |

The fixed cross-bank continuation addresses are part of the frozen contract; preserve the unused legacy gateway bytes and data for identical rebuild. `FrameStart` $F042 / `VBlankContinue` $F058 / `WaitTimer` $F16C in bank3. `PrepFrame` $F003 / `TextTitle` $F1D6 / `TextWin` $F200 / `TextResult` $F23A / `BuildNumber` $F29E in bank2. All reconstructed cross-references resolve through labels in the assembler. No raw executable byte dump or INCBIN in normal source.

## RAM and mode aliases (128 bytes)

- Common envelope $80–$BF (64 B): logic state, input edge latches, render state, score/record/seed, coda and HF-Q01 clock. Exact per-variable symbols in `r3.asm` / listing. `$A7` attemptMask/winView reused in disjoint modes, `$A8` old owlFrame alias / codaStage. `$A9` old fieldColor unused in active G renderer. `$AA` rowsLeft; `$BC` phaseMax. `$BD–BF` position or BCD scratch.
- Active prep $C0–CF (16 B): posX/Y, mask base/blank, six OwlRows and six ShadeRows. Bank3 game-render pointers `$D0–D9` (10 B): four 16-bit PF pointers + one color pointer. Active envelope $80–D9 = 90 B. `$DA–FD` = 36 bytes, observed unchanged in 23 injected legal-map guard tests; not proven free in all modes. `$FE–FF` are used by JSR return addresses; opcode samples minimum SP=$FD.
- Text `$C0–FB` = 60 bytes (four 15-byte PF arrays TextL1,TextL2,TextR1,TextR2). Reuses $9B–9F as glyph offsets, $A0–A4 as text phase/index/mode/row/format; no game prep on text path. Envelope $80–FB = 124 B, $FC–FF four-byte stack reserve, not exhaustive stack high-water proof. Native `BuildNumber` uses one JSR from text prep, no nested helper. Do not use terrain scratch while text buffer live.

## Game renderer data

All 23 approved maps ×6 rows plus six blank legacy title rows. `MapPF` $F1AF selects row base = map*6. `PrepXPosG` legacy x-position table $F1C7 retained, active prep uses original bank2 `PrepXPos`. `TerrainNormal*` $F200–F2FF and `TerrainReverse*` $F300–F3FF each contain eight 32-byte templates, each 30 active scanline values (bottom-up Y=29..0) and two zero pad bytes. `PFLeft1Lo` $F400, `PFLeft2Lo` $F490, `PFRight1Lo` $F520, `PFRight2Lo` $F5B0; each 144 low pointer bytes. The two 4-bit shapes per register represent the two adjacent cells. Normal PF1 upper/lower nibble, reverse PF2 bit order. The generator reconstructs 16 slots from four extracted editable shapes (first/second tree and stone), ORing disjoint nibbles. Pointer indices are calculated from original cell geometry, never copied from a delta. Storage 512 B templates +576 B low pointers (plus base table and padding), vs 16560 B for fully expanded 23-map 4-register×30-row data. This is Visual G's art, not A30/G1.

Ten scanline color profiles $F700–F83F, 30 active values +2 padding each; low/high tables $F840/$F84A. Normal/Win select by act, coda selects 6+codaStage. Existing legacy ActPF/ActWin/CodaPF scalar values retained but not active G PF selection. All terrain shares COLUPF per scanline in G. The stone is still colored with the forest: this known artistic defect is preserved deliberately, since Track B must be byte-exact. No independent gray stone has been attempted.

Sprite bank3 masks: OwlMask $F920 / OwlMask1 $F97E / OwlMask2 $FA20; ShadeE $FA7E / ShadeS $FB20 / ShadeW $FB7E / ShadeN $FC20. Each 30-byte bottom-up bitmap is flanked by 32 zero bytes each side; `RowPointer` uses the row delta to choose mask+offset or blank pad, Y<=29, page-safe. Three U3 masks exactly match frozen AV parent; Presence masks are exact G (changed relative to parent). `generate_art.py` reproduces these from `art_g.json` rather than storing a binary overlay. `NUSIZ0/1`, `CTRLPF` remain as in G. P0 and P1 retain their original G position and priority behavior.

## Current kernel timing (static accounting, not an all-path beam proof)

Bank3 `RowSetup` $F0E0 has two WSYNC setup lines per cell, then 30 lines at `Kernel` $F124. One steady line from completion of WSYNC has these instruction-end cycles, assuming no indexed page crosses (the data/pointers are page-safe): COLUPF 3, GRP0 11, GRP1 19, left PF1 27, left PF2 35, right PF1 43, right PF2 51. DEY 2, BMI not-taken 2, next color LDA (zp),Y 5, JMP 3, WSYNC 3 -> 66 cycles. Row boundary path: DEY 2, BMI taken 3, INC 5, DEC 5, BEQ not taken 2, JMP 3, WSYNC 3 -> 74 cycles; final row path uses BEQ taken, then WSYNC -> 72 cycles. These are CPU instruction end counts, **not** TIA write-latency, hardware, or future local-color-window proof. G uses one scanline-wide color; no new timed COLUPF window researched or implemented in Track B. Native sampled 262-line results separately documented. Do not infer universal WCET or spare cycle guarantee from these counts.

## Text renderer data and timing

`TextStaticLine` $F400 (label bands); `TextBand` $F433; `TextNumericCenterLine` $F500 (scores and centered code); `TextNumericSplitLine` $F52F (two codes in result); `Glyph` $F591; static label tables $F700–F82C; BCD pages $F900/$FA00/$FB00. Each text band has five glyph rows × four scanlines, top/bottom gaps, explicit right-half PF timing; `BuildNumber` packs five digits via tables and decimal ADC then CLD. Numeric center uses PF0 on right to bridge middle gap. Unused legacy code-label data and decimal constants retained. `INTIM` read before overscan rearm in text path is retained exactly. UI observed in actual Stella score screenshot, actual Gopher text/coda sample runs 40/40 262 lines. No change to title, scoring, graphics or sound.

## Build provenance and limits

AV parent source (commit 00ba2c1aa315c547134955df9828d9da0cc025fd) provides all bank0/1 instructions and tables, and position/row clipping. Text G and terrain G logic reconstructed directly from machine bytes and parent patterns; new descriptive labels and comments are not the missing original author's names. `extract_art_reference.py` reads frozen G once to reconstruct bitmap JSON; subsequent builds do not read either frozen ROM. `generate_art.py` regenerates every G-specific art include; optional `generate_logic.py --check` reproduces parent logic tables. Two isolated clean builds verify generated includes, symbol table and final ROM. Separate controls independently reconstruct old parent then apply 197 recorded delta runs, and build the historical byte assembly; never used in normal build.

Evidence is HEALTH laboratory/developer evidence, not independent Verification. No long idle final gate, full WCET, exhaustive all-phase bank/reset/stack, continuous 6400 real emulator audio trace, physical hardware or new full natural two-emulator campaign attempted in this reconstruction. Existing G art/video review is not upgraded by a byte-identical rebuild. MAIN must accept the new maintainable source and separately activate any subsequent lab.
