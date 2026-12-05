# PACHINKO – THE LOGICAL FOREST V6 / PR70 final testchain recovery (2026-12-05)

**Role:** PACHINKO diagnostic only. Frozen PR70 commit 8f832c50e37361b206acadeead17892875da171e, exact 16,384B NTSC F6 ROM SHA256 b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7. Protected PR69 ROM SHA256 7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068. No ROM, source, music, original model, merge or release change.

**Disposition:** PACHINKO_PASS_WITH_LIMITATIONS for the completed diagnostic test cases; **PACHINKO_INCONCLUSIVE for full 15-room integration, all-path 76-cycle safety and physical/human final acceptance**.

## Model-policy analysis using previous exact ROM outcomes (not fresh emulator frames)
1000 reproducible unique random complete-plan orderings per room, sorted enumeration, ternary reflected Gray sequence, using prior PACHINKO 900 real ROM won/lost results and 900 authentic controller red-plan transport costs. Exact win rates 03=5/9 (55.56%), 08=3/81 (3.70%), 11=5/81 (6.17%), 15=18/729 (2.47%). Median attempts to first winner in 1000 seeded unique random orderings: 03=1,08=17,11=10.5,15=27. **Zero new emulated frames in this strategy-only reuse.** Human cold puzzle difficulty and intuitive feedback NOT_RUN.

## Open issues (rank)
- P70-INP-002 P2 tester reproducibility: genuine SWCHA input byte differs on same requested callbacks, event queue/adapter origin not isolated. No product repair authority.
- P70-TST-001 P2 old Python video adapter fails; recovered C video within tested bounds.
- P70-GFX-ROI P2 733/900 full-image noncompositional pixels confined to stone/cursor area; unresolved true overlay vs test oracle.
- P70-RST-SERIAL P2 room08 plan25 initial multi-restore failed, 20/20 independent cold reproductions PASS; retain failure as harness warning.
- P70-CROWN-DEADLINE P0 OPEN original code estimates 75/76; real timestamps collected but not allpaths; do not promote as proven safe.
- P70-NEAROWL-REGROW P1 OPEN deferred echo near owl with simultaneous recall and active Presence not exhausted in exact ROM.
- P70-DESIGN-ROOM03 design: 55.56% of complete plans win; too easy for random full-plan brute force may be intentional but needs owner judgement.
- Human cold-play, TIA musical judgement, genuine physical cartridge all NOT_RUN. Independent Verification not subsumed.
