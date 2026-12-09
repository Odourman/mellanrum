# HEALTH — Replay R3 AV restoration (2026-12-09)

Disposition: AV_RESTORATION_EXPERIMENT_PASS_BOUNDED / FULL_TECHNICAL_CLOSURE_PARTIAL / NO_CUTOVER / NO_RELEASE.

Native source and ROM commit: 00ba2c1aa315c547134955df9828d9da0cc025fd. Frozen parent: c13f42a96a09b1ad4f70d1e4aacfb4546a0d19fe. ROM 16384-byte NTSC F6, SHA-256 be56edc62745ad590fbd7998dc497bc5975c1e768b55cdaeeb7f05c8b31ddbc3.

Actual shared toolchain SMOKE_PASS, two identical native builds. 86104/86104 transitions, 256/256 campaigns, 5888/5888 scoring cases, 38400/38400 music phase/tonal tests, 432000 opcode music frames. Stella and Gopher each code000 and code255, 60 wins, 602/602 state checkpoints, 72/72 text screens. Native idle 600 frames per map x23, not full 216000/map. Native audio register trace 333/333 bounded, full debugger 6400-frame trace timed out. Full timing/stack/reset/bank qualification remains open; CH1 R3 causal adaptation not exact old S sound effects. Human and independent testing NOT_RUN.

See [technical report](REPORT_TO_MAIN_VII.md). Full evidence and media hosted on Drive; all five uploaded files checked against local SHA-256:
- [ROM](https://drive.google.com/file/d/17sLp4k8Mw2EwkFy7WztYoM2uUViqqIiB/view) — be56edc62745ad590fbd7998dc497bc5975c1e768b55cdaeeb7f05c8b31ddbc3
- [Source ZIP](https://drive.google.com/file/d/1H2MIOqw17vZpu1OojzAynoZ21yoPwYIQ/view) — eb67cbc8028e8abfdb331ae01eb14246782f7657e822146bcbde4426b8f7b746
- [Actual complete Gopher video](https://drive.google.com/file/d/10tqMjtULKjpZfFf_95k6QN8GW-5PlTum/view) — 51c5da51c589608c373ee131049934e42a02ff9263fffd08606776ea8005cd5e; 10487 frames, 174.783s encoded; authentic TIA PCM 5587729 samples, no clipping. Encoded capture is not frame-exact wall-clock evidence.
- [Evidence ZIP](https://drive.google.com/file/d/179RZJIFT76YAvEwxX4C14mwdrlYHBe1u/view) — 6dda2c684b9a5688fa8b821158a6b5fc2498a9ccd16c98f58cfeeb1e1977805f; 1242 manifest entries
- [Report](https://drive.google.com/file/d/1ZnbDwrIM8g2-cKkjRPS6Aj8__zzrNcNS/view) — 307d4ae3fd40c640e65144a285944c4c9b6e1c26bac21abf555c9cf4a47a3a28

Protected PR76/77/79/80 and earlier HEALTH branch verified unchanged. No production modification, merge, release, or later specialist activation.
