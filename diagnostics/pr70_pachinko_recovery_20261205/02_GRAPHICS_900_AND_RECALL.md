# PACHINKO – THE LOGICAL FOREST V6 / PR70 final testchain recovery (2026-12-05)

**Role:** PACHINKO diagnostic only. Frozen PR70 commit 8f832c50e37361b206acadeead17892875da171e, exact 16,384B NTSC F6 ROM SHA256 b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7. Protected PR69 ROM SHA256 7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068. No ROM, source, music, original model, merge or release change.

**Disposition:** PACHINKO_PASS_WITH_LIMITATIONS for the completed diagnostic test cases; **PACHINKO_INCONCLUSIVE for full 15-room integration, all-path 76-cycle safety and physical/human final acceptance**.

## Authentic PR70 C-rendered 900 RED planning cases
| Room | Cases | Mask and physical map | Nonoverlay tree pixels exact | Full image compositional exact |
|---|---:|---:|---:|---:|
| 03 | 9 | 9 | 9 | 5 |
| 08 | 81 | 81 | 81 | 11 |
| 11 | 81 | 81 | 81 | 26 |
| 15 | 729 | 729 | 729 | 125 |
| **Total** | **900** | **900** | **900** | **167** |
Every one of 900 original 160×228 1x pixel PNGs in ZIP comes from actual Stella C video callback after original saved natural room start and joystick mask playback, no POKE. The predeclared stone/cursor ROI was x70..79,y121..128 for 03/08, y81..88 for 11, y161..168 for15. All 733 strict full-image residuals localize there, so whole-frame pixel equivalence is NOT claimed. 900 C case frames 49,530 including preserved room08 case25 initial serial-restore failure; twenty new clean-process case25 repeats 20/20 same map+image.

## Recall timing sweep
4 rooms × 3 near-flight-tick positions × relative frame -1,0,+1,+2 = 48 real source-controller F6 tests / 7,224 frame callbacks. All 48 returned RED, preserved plan and physical map, owl returned home, guarded F6/F7. This does not cover all simultaneous Presence/echo/regrowth/win states; NOT_EXHAUSTIVE.

