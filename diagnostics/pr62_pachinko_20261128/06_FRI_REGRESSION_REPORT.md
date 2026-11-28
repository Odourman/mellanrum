# FRI SKOG – complete 50 s real TIA PCM capture, phase1
**PACHINKO diagnostic-only**, 2026-11-28. Exact PR62 commit `c983df385fef2181b5bde09e92e34090b97bf520`, 16384B F6 NTSC SHA256 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`. PR61 `ef23e846b6b5ed9ba120ffbced01670d1bd29cf7b8cb2d0dcce841820bb81bf8`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`.

[Complete own raw evidence, 10 detailed reports, 4 full real TIA WAVs, binaries, native scripts (Google Drive)](https://drive.google.com/file/d/1-Wfbw2P4DPjH4eIy-WEvdfxkLZSjBfwj/view) — 22,730,785 B; SHA256 `bbb4bb78b55201e018458391c72c9f7d0d4f1fbcab3a3c668b0519a3be09611c`; 283 ZIP entries, CRC PASS, 282/282 own file hashes independently checked on uploaded readback.

Four cold libretro-Stella processes with same phase1 controller input, original PR62 twice, PR61 once, PR58 once. **3000 genuine frames EACH**, 1,571,476 native audio callback stereo-frames each, and all 1,571,476 recorded in WAV at 31,440Hz, 16-bit stereo (~49.9833s) – not a truncated 40s file from a 200s run.

Pair | Different sampled framebuffer after activation (2963) | PCM-int16 mismatches / 3142952
---|---:|---:
PR62/PR62 | 0 | 0
PR62/PR61 | 0 | 0
PR62/PR58 | 0 | **1,226,398**
PR61/PR58 | 0 | **1,226,398**

Strict FRI PCM FAIL relative to PR58 is inherited from PR61 in this measured window. Peak pairwise sample delta 10,922, RMS 3,088.806. No proven PR62-only PCM change vs PR61 in selected phase. 4 FRI variants ×5 full 12k runs and first divergent TIA AUDx bus instruction NOT_RUN; listening/artistic effect INCONCLUSIVE.