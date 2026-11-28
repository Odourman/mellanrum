# MAIN V handoff — PR62 PACHINKO
**PACHINKO diagnostic-only**, 2026-11-28. Exact PR62 commit `c983df385fef2181b5bde09e92e34090b97bf520`, 16384B F6 NTSC SHA256 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`. PR61 `ef23e846b6b5ed9ba120ffbced01670d1bd29cf7b8cb2d0dcce841820bb81bf8`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`.

[Complete own raw evidence, 10 detailed reports, 4 full real TIA WAVs, binaries, native scripts (Google Drive)](https://drive.google.com/file/d/1-Wfbw2P4DPjH4eIy-WEvdfxkLZSjBfwj/view) — 22,730,785 B; SHA256 `bbb4bb78b55201e018458391c72c9f7d0d4f1fbcab3a3c668b0519a3be09611c`; 283 ZIP entries, CRC PASS, 282/282 own file hashes independently checked on uploaded readback.

**Disposition:** `PACHINKO_PARTIAL_WITH_OPEN_BLOCKERS / INPUT_DROPOUT_EQUIVALENCE_CONFIRMED / ROOT_CAUSE_INCONCLUSIVE / FRI_PCM_INHERITED_FAIL / NO_RELEASE`.

**Highest-value new proof:** Verification archived paced anomaly at f364 is reproduced bit-for-bit in full 128-byte RAM and framebuffer hashes over 390/390 frames by an independent Stella run with **Right intentionally released for frontend f363 only**, on the unchanged ROM. At f364 state is moveDir=FF,moveWait=0; at f365 cursorX3. Control with uninterrupted Right has moveDir=00,moveWait=1 and cursorX2. Prior anomalous callback did NOT show a release: therefore actual historical Stella CPU SWCHA read is **still unknown**. Native Gopher CPU bus confirms SWCHA 7F with Right and FF with controlled release, but this is not a Stella bus measurement.

12 new PR62 cold random runs: 9 RAM/7 pixel sequences despite identical callbacks; 8 PR61 runs: 5 RAM/3 pixels; 20 new paced PR62 runs completely repeatable. Confirmed input testchain non-repeatability with random input, NOT a proven PR62 ROM defect.

Four native 3000-frame Stella FRI recordings with full 49.9833s PCM callbacks: PR62 same-ROM exact; PR62–PR61 0/3,142,952 PCM scalar differences; PR62–PR58 = PR61–PR58 1,226,398/3,142,952. Inherited raw PCM difference, no new PR62-only difference in measured phase1 window.

Independent original native DASM rebuild exact PR62 byte equality. Gopher 3×375 frame scripts, 12 sampled 262-line full frames, 16 observed FFF6 + 16 FFF9 hotspots in bounded Act I interval, no observed F6/F7 stack accesses in that window. Full 76-cycle beam/stack/F6 bank1/2 unproven.

**Recommendation:** No ROM change yet. Get instrumented Stella *actual* SWCHA/INPT4/SWCHB PC/bus/beam at f363/f364; do not count future random Stella fuzz until input method is reliable. Preserve Draft PR62, no merge/tag/release or automatic PFREPAIR integration.