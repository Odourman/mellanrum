# MELLANRUM – MAIN VII: ANDNINGSSKOG WITH NEUTRAL GRAY STONE
2026-12-10 | GRAPHICS/AUDIO SOURCE_ONLY | SYNTHETIC | NOT_STELLA_EVIDENCE | NO_ROM_OR_HTML_CHANGE

**User decision:** the stone must never be green. The trees remain green, the stone keeps the original nonblocking R3 goal cell, and all 15 rooms/8 B variants, U3, Music B, 256 codes and scoring are protected.

Authority: https://github.com/Odourman/mellanrum/blob/d7d410d65029fcfcfa4a31430db6e609ddc43d94/docs/MAIN_VII_A30_INTAKE_NON_GREEN_STONE_GATE_2026-12-10.md

## Exact full design evidence on Drive
[Complete 194-file package on Google Drive](https://drive.google.com/file/d/1th3qU3IOaPKkN9EPzrJ5wIq3mvFsCJEF/view)
**ZIP SHA-256:** 018376200d751ea87d1768e0f7365630855a01a2d735c6fe7204d84bb959b4ed
908678 bytes; ZIP CRC PASS; 193/193 file SHA checks PASS. Returned Drive file has matching exact SHA and byte-for-byte identity.
From a freshly extracted ZIP, Python regeneration yielded 184/184 generated RESULTAT files byte-identical; static model source validator PASS.

## Exact original graphics published in GitHub
- [30-line tree and gray-stone masks plus palette data](STONE_AND_TREE_ORIGINALS_SOURCE_ONLY.json)
- [Three R3-act images as source-only scalable SVG](THREE_ACTS_SOURCE_ONLY.svg)
- [Before/after mask atlas as source-only SVG](TREE_AND_ROCK_COMPARE.svg)
- [Questions for HEALTH: technical coordination, not authorization](TECHNICAL_QUESTIONS_FOR_HEALTH.md)
- The Drive ZIP includes every native 160x192 pixel PNG, two full artistic proposals, all 23 source maps, 15 comparison panels, all four U3/P1 overlap cases, 3 GIFs, 5-page illustrated PDF, exact packed PF byte tables, reproducible offline Python, per-room conflict CSV and a detailed Swedish report.

**G1 recommended only for owner art review:** neutral gray stone ($08 acts I/II, $06 act III), silver win ($0A acts I/II, $08 act III). TIA hue nibble of every stone state is zero. Green trees use $C6/$C6/$C4. Distinct from preserved U3 P0 and P1 Presence. These colors are actual even NTSC candidate bytes but their RGB on CRT is not measured.
**G2 optional:** same stone with a barely warm glade light. This is free-color SYNTHETIC concept, not a native TIA halo proof.

## Key technical barrier
Stone and trees both use the same physical COLUPF register. 18/23 R3 configurations have visible PF tree and stone pixels at the same scanline, 234/299 active stone scanlines. A single whole-line gray COLUPF recolors 4328 forest pixels gray across maps, violating the tree requirement.
Candidate technical approach: local time-window COLUPF gray only across the 16-color-clock stone cell, then restore green. Two stores are at least 6 CPU cycles of code total, excluding data prep and TIA write latency; it has NOT been verified to fit 76 cycles/scanline with current PF, P0, P1 and Music B. A shared-gray PF fallback is NOT acceptable: trees would cease to be green.
Raw complete PF data 16560 bytes > F6 16384-byte cart. Idealized scanline dictionary: 220 four-byte vectors and 4140 indexes = 5020B before decoder/ROM/RAM/bank/timing. Not a real memory PASS.

**PASS:** deterministic source-only 23-map art and all 3 acts normal/win hue constraints; exact R3 source checks; 184/184 regenerated assets; 193/193 manifest; Drive readback identity.
**NOT_RUN:** native DASM, ROM SHA, TIA/Stella/Gopher, 262 NTSC, WCET/RIOT/stack/F6, screen/human tests, independent Verification. Graphical model is NOT an emulator image.

**Decision boundary:** MAIN VII and owner choose/reject art. Any HEALTH feasibility/HTML render-only/native ROM tests, M8, cutover, merge or release require a separate expressed authorization. This GitHub publication does not create one.
