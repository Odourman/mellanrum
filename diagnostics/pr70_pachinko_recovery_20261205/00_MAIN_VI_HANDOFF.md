# PACHINKO – THE LOGICAL FOREST V6 / PR70 final testchain recovery (2026-12-05)

**Role:** PACHINKO diagnostic only. Frozen PR70 commit 8f832c50e37361b206acadeead17892875da171e, exact 16,384B NTSC F6 ROM SHA256 b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7. Protected PR69 ROM SHA256 7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068. No ROM, source, music, original model, merge or release change.

**Disposition:** PACHINKO_PASS_WITH_LIMITATIONS for the completed diagnostic test cases; **PACHINKO_INCONCLUSIVE for full 15-room integration, all-path 76-cycle safety and physical/human final acceptance**.

## Completed new independent gates
- **Actual video recovery:** 20 fresh native C Stella starts produced byte-identical RAM/raw and visible pixels and valid 1x PNGs. One native C 241-frame cold-versus-retro_unserialize replay gave 241/241 matching video/RAM/PCM/callback frames, with 19 real post-restore framebuffer changes. The previous Python video method had stale/garbled output.
- **900 real 1× red plan graphics** from source-guided natural room states and actual joystick+FIRE, zero POKE, original F6 ROM: room03 9, room08 81, room11 81, room15 729. **900/900** physical maps and tree graphics outside predeclared stone/cursor ROI match approved independent plan+metamorphic image oracle. Strict full-image compositional only **167/900**; other 733 differences *inside ROI* unresolved, not hidden. Original room08 plan25 serial restore failed once; **20/20 separate clean-process repeats PASS**. New batch **49,530 real frames**, fresh case25 repeats 760. These are new RED renderer controls, not replayed full BLUE flights.
- **Actual CPU SWCHA** normal cold PR70: 20×800 native Stella profiles same requested masks and callbacks; two RAM/FB/PCM histories. At f448 run05 receives actual **SWCHA FF rather than 7F** while Right requested held; first RAM/PCM delta f448 and first pixel f449. Stella internal event queue differs. 20 frame-latched diagnostic repeats were stable but change normal semantics; 8+8 normal paced runs stable. **Root owner emulator-versus-adapter/initialization still INCONCLUSIVE.** Do not patch product ROM based on this.
- **Gopher2600 full exact controller sequence:** 5,512 STEP FRAME actual executions, EXIT_CODE=0; **356/356** sampled raster observations 262 NTSC lines; 12 sampled F6/F7 zero; no POKE. This closes the earlier debugger timeout at actual campaign level but not all-path beam or stack.
- **TIA:** real native 5,512-frame register-write trace records **1,117,206 WSYNC, 73,950 PF0, 1,373,022 PF1, 1,377,798 PF2** and other true VSYNC/VBLANK/HMOVE events over 11 observed room/mode paths. All-path asymmetric crown 75/76 worst-case PF write deadline remains INCONCLUSIVE.
- **RIOT actual stack writes:** 203,540 writes to F8–FF within same controller campaign; deepest gameplay write F9. Only F8–FF and protected F6/F7 initial zero clear at boot; **no F6/F7 write postboot**. Instrumented/noninstrumented 5,512 RAM and callback traces match.
- **48 new boundary recalls**, four rooms, three beat boundaries, -1/0/+1/+2 frames, **7,224 real Stella frames, 48/48** saved map/plan, owl start/red mode and F6/F7 intact. Near-owl echo+regrowth simultaneous states not exhaustive.
- **FRI SKOG normal:** 4×50,000-frame profiles ×2 ROMs ×2 same-ROM clean repeats = **800,000 real native Stella frames**. Both PR70 and PR69 same-ROM repeats bit-identical all RAM, framebuffer, visible pixels and per-frame PCM hashes. PR70 versus PR69 strict visible+PCM exact for 200,000/200,000 matched frames; only RAM stack residue at FC (30–33 startup frames/profile) differs, remaining 127 RAM bytes equal. All-path FRI inputs not proved.
- **Brute/strategic plans:** 1000 reproducible seed permutations per room using previous *actual 900 ROM win/loss outcomes*, real input transport cost and independent movement model. **MODEL_ADVISORY only, ZERO new ROM frames for strategy.** Room03 blind complete-plan 5/9 wins is a design concern, not a bug.

## Remaining release blockers
Full CPU event ownership P70-INP-002; strict composition of cursor/stone ROI and blue-flight rendered overlaps; all-path 75/76 TIA deadlines + F6 across all bank returns; near-owl regrowth/Presence/recall at exact same event; human first-play and physical Atari all NOT_RUN or INCONCLUSIVE. No 15-room cutover authorized.

## Actual readback-verifiable evidence

Complete 119,769,531-byte ZIP, SHA256 af3f0d90c85bacc0bde2d99eb147bd39c6970094fc1ac79fc27c11f7d0f982d3; 2,690 ZIP entries; CRC and 2,689/2,689 internal SHA256 file hashes PASS. One-piece upload exceeded the Drive connector limit, so four unmodified byte-range parts uploaded. All **four downloaded back**; rejoined exact original SHA, CRC and internal file manifest all pass. Full ZIP may also be supplied as a local conversation download.

- [part00](https://drive.google.com/file/d/1lENoVxAFC6nEz3Tt7lluQt65rWbz9f1N/view)
- [part01](https://drive.google.com/file/d/1F_WlupId-Q1NGGyQfSc56O_I_Mg1_MH2/view)
- [part02](https://drive.google.com/file/d/1N3mjTYk4BoMO3iak8XCZTN6bLiovvv1d/view)
- [part03](https://drive.google.com/file/d/1SdFQJrKtl2tWyFpcGl-OcQ_PZbMLcFeO/view)
- [manifest](https://drive.google.com/file/d/1TDeZ-Vv2Xfp-p_V-TzQmEHM_s0sxEpDb/view)
