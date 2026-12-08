# MELLANRUM: SKOGEN SOM LYSSNAR — Mellan skuggorna
GRAPHICS/AUDIO → MAIN VI, 2026-12-08.
**ART_DESIGN_MODEL_PASS_BOUNDED / MAIN_REVIEW_REQUIRED / NATIVE_INTEGRATION_NOT_RUN / NO_CUTOVER / NO_RELEASE.**

## Complete deliverable
[Download complete original design archive (Google Drive)](https://drive.google.com/file/d/1c4SMZad-7p6_aizc2zbRFBbNd1vD_QlV/view).
File: MELLAN_SKUGGORNA_GRAPHICS_AUDIO_DESIGN_2026-12-08.zip; 113854 bytes; SHA256 `efe787c17d4ab6b942ec29d9902c1513d9a05933a62a14b63c138b984c7b15b7`.
39 payload files and MANIFEST.sha256. ZIP CRC and payload hashes verified locally. Full REPORT_TO_MAIN_VI.md in archive, SHA256 `816c5f614f8a29c35b02078297bd720816bf8128ecc797cfe75961afd3579ba1`. Includes reproducible offline Python model, ART_DATA.json, both PF dictionaries, music tables, 6400-frame model register trace, 160x192 original models, four animated GIFs, contact sheet, archived real PR80 image clearly separated, 30-technique review, results. No ROM or production code.

## Authority
[MAIN order](https://github.com/Odourman/mellanrum/blob/4f3b28ffe9daf4a6122371080b2d8a96cbbf8279/docs/MAIN_VI_PR80_HEALTH_CLOSURE_INTAKE_AND_ART_DESIGN_GATE_2026-12-08.md).
PR80 frozen head 93cc894a14627c6efd0e5260ac5db9dbc394c0ae, 16384-byte standard NTSC F6, ROM SHA256 f6388c983cef281b626659738a88d2e4bb447529022b15f6d68391fb88b04e0b. Actual source/evidence archive and ROM read, 326/326 evidence manifest PASS; V2 HTML byte parity. 120/120 PR80 PF row vectors decoded against ROM, 2400 PF bytes. Actual approved U3 source read; S music B source 005611f97d281e878cf3c53a9e96689ffb9c5545. No implementation authorized.

## Art recommendation A
Five existing phases, each 6 lines, PF1/PF2 only, 8x6 cells, X centers 24/40/56/72/104/120/136/152. Tree A nibbles top-down 2,6,7,F,2; trim left outer bit AND 7 if occupied neighbor or stone in same half (except x0/4); trim right AND E if same-half occupied neighbor or stone (except x3/7). B reserve 2,6,2,7,2, trim right only for adjacent stone in same half. Stone 0,6,9,9,6, a hollow faceted seal, same PF color, not an exit or tree. U3 immutable top-down masks: 18 7E DB F7 F7 7E 7E 24 / 18 7E DB F7 F7 FF BD 24 / 18 7E DB F7 F7 FF FF 24; double each line, 16 scanlines. P1 black absence with directional notch. No monster or predictive arrow. Palettes COLUBK/COLUPF/COLUP0/COLUP1: I B2/CA/0E/00; II F2/DA/0E/00; III A2/B8/0C/00. Win PF CC/1A/BC. No mandatory change of logic. Gliding horizontal 4 color clocks/frame, 4 frames normal and 8 across center gap; fallback H0 retains existing 4-frame cell timing. Vertical clipping model only, optional later if qualified. New PF title, three acts, ambiguous 720-frame coda proposal, FRI concept. Preserve V2 mechanics (direct gliding, stone exact landing, deterministic shadow after legal move, FIRE local restart and fresh advance, no time pressure). No new levels.

## Evidence and bounds
Per A/B: 1280/1280 valid occupancy/stone row combinations roundtrip, zero phantom/missing cells and zero joined neighbor phase edges; PR80 baseline model 4608 joins. 4096 centered stone/P1 heading cases per variant, at least 131 model stone pixels visible. 8 boards 27 unique rows; existing 20-slot diagnostic set 38/51 unique rows, 1090 data bytes (no increase). Full domain has 1280 unique vectors; future campaign not guaranteed to fit 51-row cap. Model images not new TIA evidence. Existing 75/76 static visible path not extra slack; 43 allocated RAM bytes; 83 guards not free. Planning total 12807B, projected 3577 reserve not established free ROM. Bank2 active 3584B legacy stream can defeat plan. No new builds, no new emulator claims.

## Audio
Preserve Music B source note and volume tables: 1186→724 tonal bytes (462 saved at data level only); 6400 clock pairs exact, 3200-frame phrase nominal 53.3s. Channel0 music, channel1 event cues. Proposed tuples (duration,AUDC,AUDF,AUDV): glide (3,12,29,1)(3,12,23,1); blocked (3,12,15,2)(3,12,29,1); Presence step (3,8,29,2)(3,8,29,1); turn (2,8,29,3)(3,8,29,1); normal land (4,12,23,1); stone win (6,12,19,2)(8,12,29,2); reset (4,12,31,1); advance (4,12,23,1); FRI (3,12,29,1). Quiet AUDV1=0. No idle noise or new game timing. Exact old active stream and new scheduler/PCM parity still NOT_RUN; artistic audition required.

## Decision request
MAIN reviews design A vs reserve B and palette/cues. Then separately owner-authorized puzzle design and actual row-count gate; later exact-SHA technical integration and independent/human/physical verification. No change to PR80,79,77,76, F/S; no new diagnostic ROM, merge or release. Full native resource/timing/vertical interpolation, audio and final map fit INCONCLUSIVE/NOT_RUN. All technical claims scoped to offline model or explicitly named frozen evidence.
