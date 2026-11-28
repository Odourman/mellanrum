# Independent Verification — PR62 GLOBAL HOLD FINAL POLISH II (2026-11-28)

**Status:** `INDEPENDENT_VERIFICATION_INCONCLUSIVE`, bounded PASS for clean build, 15/15 Stella rooms and native digital graphics; **no confirmed new PR62-specific ROM defect**, but critical same-ROM controller reproducibility RCA remains unresolved.

## Immutable tested versions
- PR62 HEAD `c983df385fef2181b5bde09e92e34090b97bf520`, 16,384-byte NTSC F6 ROM SHA256 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, Git blob `333661a74384397cc9442a299fccc45b56ba21d6`.
- PR61 comparator ROM `ef23e846b6b5ed9ba120ffbced01670d1bd29cf7b8cb2d0dcce841820bb81bf8`.
- PR58 comparator ROM `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`.

## New independent findings
1. 2/2 **correct frozen-source** native DASM builds byte-identical to PR62. Two initially wrong-source trials built PR61 instead; kept as invalid-harness pilots.
2. **20** cold separate Stella/libretro PR62 1337-frame controller replays, same ROM/input/state callback and core: **15 RAM-divergent**, first f179..530; 10 PR61 runs also varied. **2/2 native Gopher** replay logs byteidentical and 262 sampled scanlines. 6507 SWCHA/INPT4 reads at the *first divergent Stella frame* not directly captured; **root cause remains INCONCLUSIVE**.
3. Independent Stella **18,714 frames, 15/15 rooms, coda and title return** PASS_BOUNDED. New full Gopher run **NOT_COMPLETED** (timeout, not fabricated PASS).
4. Independent original-frame matched 18,714-frame pulse audit **PR61 509 → PR62 4**, by acts 235/272/2 versus 0/0/4 (large same-room crop RGB changes).
5. 60 cold 240-frame FRI captures: four phase comparisons **PR62 vs PR61 PCM identical**; PR62 vs PR58 PCM differences **22/33334/28390/52128 / 250472 int16 per phase**, exactly inherited from PR61→PR58. Long strict developer-PCM FAIL against PR58 retained; no unconditional same-ROM long-FRI oracle.
6. Conditional source-based stack CFG max 4 simultaneous JSR / 8 stack bytes, Stem13 ordinary path 75/76 cycles. Native Gopher forced act2 bank1 trampoline FF90/FF93/FF96/FF99 and 262 lines, **FORCED_RAM_DIAGNOSTIC**, not natural full-bank attest. Global all-path TIA/RIOT input/sound deadline **INCONCLUSIVE**.

## Reports and reproducibility
- [MAIN V concise handoff](00_MAIN_V_HANDOFF.md)
- [Full technical report with all 20 required questions](01_INDEPENDENT_VERIFICATION_REPORT.md)
- [Controller reproducibility root-cause assessment](02_CONTROL_REPRODUCIBILITY_RCA.md)
- [FRI visual/audio differential](03_FRI_REGRESSION_REPORT.md)
- [Native CPU/raster/RAM/stack/F6 scope](04_CPU_RASTER_RAM_STACK_BANK_REPORT.md)
- [31-test machine matrix](05_FINAL_TEST_MATRIX.csv)
- [Pachinko recommendations](06_PACHINKO_RECOMMENDATIONS.md)
- [ROM Development recommendations](07_ROM_DEVELOPMENT_RECOMMENDATIONS.md)
- [Commands and pinned tools](08_REPRODUCE.md)
- [Five core independently executed Python harnesses](scripts/)

**Full original independent raw evidence:** [Google Drive ZIP](https://drive.google.com/file/d/1x2snztOYK9KlLHs4zPdZcoAt2AJ_9UsT/view), **7,063,433 bytes**; SHA256 **`3302246b66a37a7d200765e4b31e89520e68353815132e8e683451f6aba96678`**; **644 ZIP entries, 643/643 SHA256SUMS verified, CRC PASS**. Original 6507/Gopher CPU logs, 60 short FRI PCM captures + longer raw runs, 20 PR62 + 10 PR61 cold reproductions, source snapshot, 4 native builds with invalid source-selection pilots, Stella 15-room frames, PR61/62 pulse audit, no invented Gopher full pass.

Protected product PR62/61/58 was **not changed**, no merge, tag, release, PFREPAIR integration or new implementation. Physical Atari/RetroN77, human cold-play and audio/art review NOT_RUN. Report is decision evidence, not release acceptance.
