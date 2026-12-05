# PACHINKO – THE LOGICAL FOREST V6 / PR70 final testchain recovery (2026-12-05)

**Role:** PACHINKO diagnostic only. Frozen PR70 commit 8f832c50e37361b206acadeead17892875da171e, exact 16,384B NTSC F6 ROM SHA256 b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7. Protected PR69 ROM SHA256 7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068. No ROM, source, music, original model, merge or release change.

**Disposition:** PACHINKO_PASS_WITH_LIMITATIONS for the completed diagnostic test cases; **PACHINKO_INCONCLUSIVE for full 15-room integration, all-path 76-cycle safety and physical/human final acceptance**.

## Native Gopher full campaign
Exact 5512 STEP FRAME from archived real controller sequence, no RAM POKE, correct HEADLESS stdin syntax, EXIT_CODE=0. 356/356 complete sampled TV frames had total262 scanlines. 12 direct guards reads F6=F7=00. The older 70s timeout is archived separately. Not all-frame raster observation.

## TIA register write bus
Actual pinned Stella C hook on same 5512 controller frames: 1,117,206 WSYNC (reg02), 73,950 PF0, 1,373,022 PF1, 1,377,798 PF2, 11,024 VSYNC, 16,533 VBLANK and 5,496 HMOVE, no backward timestamps. Distinct active mode/room signatures 11. Actual 800-frame FRI-TIA bus trace also captured. **No allpath proof for crown estimated75/76 CPU cycles, TIA beam cutoff, playfield change timing under all overlaps.** This remains P0 INCONCLUSIVE; sampled 262 totals are not equivalent.

## Dynamic RIOT writes (source read-only emulated)
Exact original ROM unmodified, RIOT POKE write vtable hook in diagnostic host. 203,540 true stack-range F8..FF writes; deepest gameplay address F9; F8 only once during startup zeroing, F6/F7 each exactly once during zero clear at frame0, no writes to protected F6/F7 thereafter. Instrumented and uninstrumented full 5512 RAM/input traces same. Raw source log combines tagged 5-column stack writes and an older auxiliary 9-column timer record; filter 5-field events exactly as in source. Bank F6 mapper observed in both cores but all possible hotspot/trampoline return pairs remain INCONCLUSIVE. Physical hardware NOT_RUN.
