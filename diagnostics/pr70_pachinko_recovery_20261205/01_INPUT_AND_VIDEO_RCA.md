# PACHINKO – THE LOGICAL FOREST V6 / PR70 final testchain recovery (2026-12-05)

**Role:** PACHINKO diagnostic only. Frozen PR70 commit 8f832c50e37361b206acadeead17892875da171e, exact 16,384B NTSC F6 ROM SHA256 b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7. Protected PR69 ROM SHA256 7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068. No ROM, source, music, original model, merge or release change.

**Disposition:** PACHINKO_PASS_WITH_LIMITATIONS for the completed diagnostic test cases; **PACHINKO_INCONCLUSIVE for full 15-room integration, all-path 76-cycle safety and physical/human final acceptance**.

## P70-INP-002
Same 800-frame normal frontend callbacks, two distinct true CPU outcomes in 20 cold PR70 processes. Run05 first genuine SWCHA input f448 reference 7F versus anomalous FF while same Right requested; followed by RAM and PCM divergence at f448 and pixel at f449. Instrumented poll-event queue differs, so ROM code is not proven to process equal CPU inputs inconsistently. Historical previous Pachinko f618 and f621 differences belong to another profile. 20/20 frame-latched repeats stable; 8/8 normal 100µs sleep and 8/8 normal 1000µs sleep stable, limited samples only. Frame-latching diverges from natural timing at f30, so it is only a negative diagnostic control. **Root cause ownership between Stella internal event scheduling, input-adapter update phase, and initialization INCONCLUSIVE.**
## P70-TST-001
Python wrapper sometimes returns stale or corrupt graphics even without savestate (20 same-RAM cold cases had 6 distinct visible histories). Native C correctly owns libretro callback pixels: 20/20 cold equal; paired native C serialize/restored 241/241 exact RAM/FB/visible/PCM and 19 post-restore changes. Original room08 case25 serial-state failure preserved; 20/20 independent clean processes succeeded. Do not claim a universal native Stella core serialization bug. Logs and native source in ZIP.
