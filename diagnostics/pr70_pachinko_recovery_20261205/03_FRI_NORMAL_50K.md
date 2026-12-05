# PACHINKO – THE LOGICAL FOREST V6 / PR70 final testchain recovery (2026-12-05)

**Role:** PACHINKO diagnostic only. Frozen PR70 commit 8f832c50e37361b206acadeead17892875da171e, exact 16,384B NTSC F6 ROM SHA256 b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7. Protected PR69 ROM SHA256 7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068. No ROM, source, music, original model, merge or release change.

**Disposition:** PACHINKO_PASS_WITH_LIMITATIONS for the completed diagnostic test cases; **PACHINKO_INCONCLUSIVE for full 15-room integration, all-path 76-cycle safety and physical/human final acceptance**.

## Full normal 50,000-frame FRI SKOG probes
Exactly four original normal controller profiles, each extended from 12,000 genuine original masks to 50,000 by repeating original frames 120..11,999, documented exact masks in ZIP. For each profile cold PR70_A, PR70_B, PR69_A, PR69_B =16×50,000=800,000 actual native Stella frames, NO savestate and NO frame-latched input. Per frame raw 128-byte RAM and raw+visible framebuffer and PCM callback SHA256 recorded, 16 full TSV traces kept in ZIP.
| Profile | PR70 repeat deltas RAM/video/PCM | PR69 repeat deltas | PR70 versus PR69 visible/PCM | PR70 vs PR69 RAM differing frames |
|---|---|---|---|---:|
| 0 | 0/0/0 | 0/0/0 | 0/0 | 30 |
| 1 | 0/0/0 | 0/0/0 | 0/0 | 31 |
| 2 | 0/0/0 | 0/0/0 | 0/0 | 32 |
| 3 | 0/0/0 | 0/0/0 | 0/0 | 33 |
All cross-ROM RAM-different frame rows have one byte only: 0-based RAM index 124 = stack address FC, during early first 30..33 frames, no visible/PCM effect. This is stack residue not evidence of divergent gameplay; independent actual stack bus probe also performed. **Strict normal visible+PCM parity 200,000/200,000 PASS_BOUNDED**, human listening and all possible input shapes NOT_RUN. Original actual PCM values for all 800k are represented by per-frame callback count + SHA256 rather than 800k-frame PCM WAV, so do not call WAV original or auditory acceptance.
