# MELLANRUM MAIN VII / GRAPHICS-AUDIO — TARGETED R3 VISUAL REFINEMENT
**2026-12-09 · SOURCE_ONLY · NOT_STELLA_EVIDENCE · NO_ROM_CHANGE · NO_CUTOVER**

## Scope and locked sources
This is the explicitly activated MAIN VII graphics-only task from [c713cc8 order](https://github.com/Odourman/mellanrum/blob/c713cc85d5d3ffd5537b08e51bcbca4205797123/docs/MAIN_VII_TARGETED_VISUAL_DESIGN_REFINEMENT_2026-12-09.md). The user accepted the artistic direction: **a recognizable stone in a clearing-like target gestalt**, not a new game mechanic. Preserve R3's exact *nonblocking stone landing* after the Presence step, all puzzle rules, 23 map variants, score, original locked playable R3 HTML, U3 and Music B. No native implementation, new prototype engine, M8, later stages, merge or release.

- R3 maps source [Drive](https://drive.google.com/file/d/1FZKG9SX3TdDva8JYqyprBDwhwP2e8wx4/view) SHA256 `46d8f43c39cebdce68a88285ce1ece0b4e8749ca6a7cd0e017e22b966644ccb7`; source includes 15 main maps + 8 B configurations.
- Exact locked [R3 HTML](https://drive.google.com/file/d/1rOk85ZEfinAP7X-8FCzWwNiyVIkc9WBD/view) SHA256 `7d39257bc8c2e0e96e75bff48d4cf8fa05b6390bf0b793adb2d6055e25e2a089`.
- [GRAPHICS/AUDIO R2 original](https://drive.google.com/file/d/1st8zHURWogtpWWTi-4m56o5cOMWbrKpU/view) SHA256 `d2d81834306eb8c1be2f7b5606116e6acb0c271b7eb938e34c47a8a1f914f199`, including 30 Atari trick research matrix.
- [Visual G evidence](https://drive.google.com/file/d/100ognVKslvJ3QRW_YtqAW4emnjAoWl1H/view), real Gopher captures SHA256 `b5bd0ebd990ac81707abc6fbf75933b33c6152f9df6e3aea3a4a9e5c52f55c6d`; ROM SHA256 `29f7e97d9c5ad1a510530d07a1abed835b529126c5c2c6bdf3212716e882a25d`. Historical images only; missing original symbolic G assembler remains a separate HEALTH gate.

## Full artifact, including all original visuals and reproducible code
[**R3 GRAPHICS/AUDIO MAIN VII COMPLETE ZIP on Google Drive**](https://drive.google.com/file/d/1gV4oD9RmSBWYxUSqfpUnlxmc5h1jB9NV/view)
- Archive SHA256 **`baf10bbcd0bdbe5138de337b9d2ccaeb48594d8fd63cef150fc5e122f1a8cf34`**; 1,366,120 bytes, 329 ZIP entries, CRC PASS, 328/328 manifest hashes verified.
- 14-page Swedish illustrated PDF + complete 23.5KB technical report, exact original sources, 23 R3 map sets × three alternative color/silhouette families in native 160×192, 15 direct before/after four-panel comparisons, four heading masks × three subtle frames × three options, animated GIFs, all overlap studies, Gopher source screenshots *separately labelled actual*, 30-technique disposition, byte tables, measured model metrics and runnable Pillow/NumPy renderer and assertion suite.
- Run in extracted ZIP root: `python build_design.py && python build_extras.py && python verify_artifacts.py`.

## Ranked alternatives (same R3 coordinates; never alter engine)
| Art direction | Tree PF cell 5×4-bit | Stone PF cell 5×4-bit | Design conclusion |
|---|---|---|---|
| **A ANDNINGSSKOG** | `2 6 7 F 2` | `4 E F B 6` | **RECOMMENDED**: readable conifer, a clear faceted target stone, a dark organic negative-space Presence, restrained act palettes. |
| **B RITUALGLANTAN** | `2 6 E F 2` | `6 F B F 6` | Strong contrast & stone, more severe stage look; reserve if actual 1× readability fails. |
| C FELSPAREN | `4 6 E F 4` | `6 B F D 6` | Most experimental/dadaist; highest Act I/II contrast risk. |

**Stone-in-clearing contract:** PF-safe model clears immediate *decorative branch edges* of already blocking adjacent tree cells only. It never removes trees or adds a passable target cell. Stone PF shares COLUPF with forest; **extra-color halo example is explicitly NOT native TIA-safe** without a timed write/new object test. No second exit.

**Presence:** 8×20 single P1 color pixel glyph, 4 distinct heading silhouettes and 3 small internal shape states. Same logical heading + same logical cell across demonstration frame loop. No normal monster, eyes, blink-based danger, extra turn or sprite. Four headings use explicit 8-bit-wide native orientation; a 90° rotation of a 20×8 source is *not* falsely claimed to fit P1.

**Title/results:** single MELLANRUM title and separate clean room / total / record / code study; no new game mode or scoring.

## Evidence and budget
- **Model PASS:** 23/23 R3 maps ×3 variants =69 new art renderings with unchanged logical PF occupied cells; 4 distinct directions across each of 3 microframes. Minimum 8×20 heading Hamming distances A=33, B=32, C=46. Four concrete R3 maps ×3 variants×3 target overlay cases=36, min 218 stone-colored PF pixels survive in concept renderer; not proof of human perception.
- **PF storage proxy:** 23×6×20 = **2,760 raw PF bytes** per selected art. 43 unique 20-byte band vectors -> 860B data +138B 1-byte map indices = **998B idealized lower-level** before routine/page/bank cost. Does not prove G's missing source fits.
- **Presence extra:** 4 directions×3 phases×20 =240B vs 80 original, +160B raw. R2-style 30-byte padded:360 vs 120, +240B. No spare bank asserted. No extra permanent RAM in offline model.
- **Color codes:** R2/R3's real even TIA values. Suggested Act I/II/III A `BG B0/F2/A0; PF C6/D8/B8; P0 0E; P1 00`. Synthetic RGB proxies 3.60,3.34,5.41; **NOT** native composite color evidence.
- **Native:** F6 16,384B, 128B RIOT, 76 cycles/scanline, 262 NTSC frames; exact G code, beam, WCET, stack, bank, overlap and real audio **NOT_RUN**. G missing symbolic source still separate HEALTH recovery. Original Music B/HF-Q01 untouched; no new audio tests.
- 30 R2 techniques reviewed but no 30 hardware experiments claimed.

## MAIN VII action
Review exact report/pictures/G contrast at true 1x, especially which of A/B gives a visible Presence heading on each act/background and stone visibility during overlapped owl/P1. Prefer **A** until actual native scrutiny says B. The owner selects final art; **any new HTML integration, native ROM implementation, HEALTH tech probe, M8/cutover, independent verification or release requires new separately explicit authorization**. The design publication is not that authorization.

**Files in GitHub**: [compact exact A mask/palette data](./ART_A_SOURCE_ONLY.json), [technical handoff](./TECHNICAL_HANDOFF.md). **Full source scripts and every variant's masks on Drive ZIP.**