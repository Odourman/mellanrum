# Reproduction notes

- Frozen PR70: source commit `8f832c50e37361b206acadeead17892875da171e`; project native build helper is `source/build_f6.py`.
- Candidate source lives at `source/HEALTH_VII_candidate_bank3_main.asm`; substitute only into a clean copy of source tree and use the exact current project bank0/1/2 source files.
- Shared package: DASM 2.20.14.1, Stella 6.7.1, Gopher2600 0.55.0. Local Stella capture core: 8.0_pre build8005, SHA in report.
- Capture input: `campaign.mask` SHA in report, 5,512 frames. The original PACHINKO recovery archive is available at `https://drive.google.com/file/d/1TDeZ-Vv2Xfp-p_V-TzQmEHM_s0sxEpDb/view`; this bundle contains the exact controller mask and capture adapter sources used here.
- C capture adapter sources/hashes: `arch_capture.c` `2a23bca36a5c91c98249404152a5d67fce70089b30b9c57d2fcdea1d265b2df8`; `arch_bank_capture.c` `479b18525676e1709f91b52f4d7777b5078af98db957e23046990595ae112a00` (`arch_bank_capture.c` is versioned by SHA256SUMS).
- Manual compile: `cc -O2 -Wno-deprecated-declarations evidence/arch_bank_capture.c -ldl -lcrypto -o native_replay`. Adapter usage is `native_replay CORE ROM PROFILE TRACE OUTDIR [detail] [serialize] [fast]`; set `ARCH_HOOK=1` for read-only bank/beam/stack capture and `MELLANRUM_PCM=1` to write the real PCM file. Compare unhooked and hooked runs using the same profile to check instrumentation self-consistency.
- Calibration-only NOP ROM SHA `2ae9f91416a228009997f396a30de1aa63dedf5449f4e1c0f06da54ff36383bc`; it must never be treated as candidate.
- `candidate_pf_write_hctr.csv` uses actual trace `pc_next` after the TIA write. Hctr is color clocks within the scanline; two-CC PF delay is taken from the instrumented core. Nominal deadlines are the PACHINKO/project model, not an independent hardware oracle.
