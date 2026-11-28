# Recommendations, ranked and gated
**PACHINKO diagnostic-only**, 2026-11-28. Exact PR62 commit `c983df385fef2181b5bde09e92e34090b97bf520`, 16384B F6 NTSC SHA256 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`. PR61 `ef23e846b6b5ed9ba120ffbced01670d1bd29cf7b8cb2d0dcce841820bb81bf8`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`.

[Complete own raw evidence, 10 detailed reports, 4 full real TIA WAVs, binaries, native scripts (Google Drive)](https://drive.google.com/file/d/1-Wfbw2P4DPjH4eIy-WEvdfxkLZSjBfwj/view) — 22,730,785 B; SHA256 `bbb4bb78b55201e018458391c72c9f7d0d4f1fbcab3a3c668b0519a3be09611c`; 283 ZIP entries, CRC PASS, 282/282 own file hashes independently checked on uploaded readback.

**P0:** instrument *actual* native Stella CPU SWCHA/INPT4/SWCHB at f363/f364, PC, flags, bank, RIOT timer and beam using an unchanged PR62 ROM. Repeat the exact original archived anomalous run and one-frame negative test. No product ROM patch from frontend callback evidence alone.

**P0:** independent true all-path x9/Presence/pending Stem13 bus-deadlines, stack F6/F7 mirror + bank1/2, F6 return from naturally reached Act II/III. Local sampled 262-line tests are insufficient.

**P1:** validate controller adapter before large random stress. PR62/PR61 both exhibit random trace non-repeatability with same frontend callbacks; paced and cold idle hold stable in tested scope. Test native Gopher or instrumented Stella rather than artificially declaring a million random frames PASS.

**P1:** FRI strict raw PCM vs PR58 fails but the 50sec difference is identical PR61/PR58; avoid new PR62-specific patch without verified audible and cycle-level cause. **P2:** PFREPAIR requires independent canary/complete TIA PF kernel verification; 32+16 bytes still 48 allocated. No timer, merge, RC2, release or unsanctioned product modifications.