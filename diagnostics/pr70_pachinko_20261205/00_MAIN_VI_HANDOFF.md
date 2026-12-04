# MELLANRUM THE LOGICAL FOREST V6 – PACHINKO → MAIN VI (2026-12-05)

**Role:** PACHINKO STRESS TEST, distinct from ROM DEVELOPMENT, independent VERIFICATION and release ownership. Product PR70 unchanged; no merge/tag/release.
**Disposition: PACHINKO_PASS_WITH_LIMITATIONS for bounded CPU/RAM logic and repeated plan/recall. ENGINE_FINAL_HARDWARE_GATE_INCONCLUSIVE.** Two confirmed testchain/reproducibility issues, no attributed product-ROM corruption.

## Exact pinned identity
- Draft PR70 source 8f832c50e37361b206acadeead17892875da171e; NTSC F6 ROM 16384B SHA256 b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7; Git blob 54a6ab7c91f7af67cfba7739a3fd6b0c7bab37c5.
- Protected PR69 commit 2c04b6f997c8c2a597d5a73fc7ef62108a4a6c23, ROM SHA256 7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068.
- Two own clean native DASM builds byte-identical to Drive/GitHub/CI original. Original developer 96,700,944B ZIP CRC+864/864, approved design 951,014B ZIP CRC+103/103, both actually downloaded and checked.

## Truly completed new independent emulator tests
- **900/900 real ROM plan flights**, room03 9, room08 81, room11 81, room15 729: total 692,978 actual Stella callbacks, 13,390 observed owl movement decisions, 31 winning plans, 869 failed-but-recalled plans, 0 disagreement with independently written PURE model. Every plan via real joystick/FIRE from authentic controller-navigated saved starts; no RAM POKE. Correct saved plan/physical map/initial owl state after 869 recall cases.
- **800 new risk controller seeds (200 per experimental room)**, four profiles and two distinct seed families, 384,000 additional actual Stella callbacks, 0 sampled guard/plan/cursor/phase invariant errors. Opposing directions are labelled electrically nonphysical diagnostic injections. Plan+RAIN active callbacks **1,076,978**.
- **Four complete 216,000-frame idle tests** from naturally reached red planning states, total 864,000 actual Stella frames, 0 unexpected room wins or monitored state bounds errors; music phase wraps sampled with 16 original TIA WAV snippets.
- Native Gopher 330 frames, 164 selected fully completed 262-scanline samples, observed F6 hotspots. Long 5512-frame Gopher attempt TIMEOUT and NOT COMPLETED.
- Cold genuine Stella 5512 callbacks from source-guided gameplay prefix, 26 distinct 1× original screenshots; full all-case art/play acceptance not done.

## Two material tool/reproducibility problems
1. **Stella/libretro retro_unserialize framebuffer defect:** CPU/RAM/logic update, but visual buffer frozen after save-state restoration. Therefore 900+RAIN+idle validate CPU/RAM only, NOT physical pixels, marker overlaps or raster. Cold uninterrupted Stella and Gopher remain the visual oracles.
2. **Actual native Stella CPU input differs on same requested callbacks**: 20 separate 800-frame normal FRI profile0 processes have one identical frontend mask sequence/PCM series, but 3 different RAM series and 2 framebuffer series. Run8 actual SWCHA in f618 at CPU cycle12287230 FF vs reference DF, first RAM divergence f618, framebuffer f619. Run19 f621 cycle12346966 FF vs DF, first RAM divergence f621. poll.tsv records differing controller event placement. Negative controlled Right release f445 produces real SWCHA FF rather than 7F at f446, with RAM/pixel/PCM differences from f446. Mechanism **CPU_BUS_INPUT_PHASE_DIFFERENCE_CONFIRMED**; exact core-vs-adapter origin INCONCLUSIVE. This does not justify a product-ROM patch.

## FRI, art and release limits
- PR70/PR69 four cold 2400-frame normal FRI variants plus extra PR70repeat (21,600 real frames). PCM parity in these measured phases; variant1 has visual variability even within same exact ROM (PR70 4/6, PR69 6/6 framebuffer histories). Strict normal full 50k×4 FRI parity INCONCLUSIVE; do not make a release claim. Native instrumented phase0 test 3×800 matching and 20-run P0 above.
- Global TIA asymmetrical crown 75/76 worst-case PF bus-write phase, all four banks, mirrored stack, regrowth near owl, recall -1/0/+1, all 900 cold pixel renders, physical Atari, human cold play and listening: INCONCLUSIVE/NOT_RUN.
- Puzzle-design observation: room03 random complete plan 5/9 wins (55.56%), higher blind-plan chance than room08 3/81, room11 5/81 and room15 18/729. This is a design concern, not proof of bug.

## Reproducible deliverable and verdict
[Full PR70 Pachinko 36MB ZIP on verified project Drive](https://drive.google.com/file/d/1OYIbtW9aXnsFLb7iW48zLyB2Vv3-v-jg/view), 36,059,868 bytes, SHA256 4fd2155f9382d0bf327c318b8874b7b88eb83a2663653488d7252d0e72070ef4, 2241 entries, all 2240 SHA manifest entries and CRC PASS upon actual download readback. Includes independent full reports, room/run matrices, original controller RLE, cold CPU bus/poll/RIOT/PCM, heatmaps of *endpoints*, 26 authentic PNG, 16 short TIA WAV, original developer video **clearly marked reference only**, source+design, two own DASM builds, pinned tools.

**Recommended gate:** prioritize independent actual SWCHA controller event queue and natural worst-case TIA deadline, then repeat strict cold normal graphics for all 900 plans, near-owl regrowth/recall edges and human art/play review. No new ROM changes/15-room integration without separate user authorization.