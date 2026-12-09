# MELLANRUM – MAIN VII: ANDNINGSSKOG A30 / targeted final visual refinement

**2026-12-09 · SOURCE_ONLY / SYNTHETIC / NOT_STELLA_EVIDENCE / ART_SELECTION_PENDING / NO_ROM_OR_HTML_CHANGE**

Authority: [MAIN VII correction order, commit d2ccfaa](https://github.com/Odourman/mellanrum/blob/d2ccfaa541b6078b9adfbf462ecef470d71a8d28/docs/MAIN_VII_TARGETED_ART_INTAKE_AND_CORRECTION_GATE_2026-12-09.md). The previous A proposal remains **working reference, not user-final art**.

### Full artifact and byte verification

[**Complete A30 graphical source, models, 1× and 4:3 comparisons, animation, 5-page illustrated PDF, Markdown report, full locked R3 and previous V1 archive – Google Drive**](https://drive.google.com/file/d/1bnxDIe4ep-wAX-rMDpVghHmUvafP7tZU/view).

- ZIP SHA256 **`a14f97f43710a7c9bdc5215f563f1615803917b31bab92ec9631a63f4eb5fe0c`**, **2,414,192 bytes**, **296 files**.
- ZIP CRC PASS; **295/295 manifest sha checks PASS**; Google Drive raw-file download **byte-identical / SHA PASS**.
- Offline full extracted ZIP validation PASS; rerunning the Python graphics generator regenerated all archived model assets **byte-identically**. The report's PDF may have platform-added Content Credentials, so PDF binary recompilation is a distinct step; this does not change model results.

### Exact ref locks
- 23 accepted R3 maps: `46d8f43c39cebdce68a88285ce1ece0b4e8749ca6a7cd0e017e22b966644ccb7`.
- Complete locked playable R3 HTML: `7d39257bc8c2e0e96e75bff48d4cf8fa05b6390bf0b793adb2d6055e25e2a089`.
- Prior accepted video Visual G ROM identity: `29f7e97d9c5ad1a510530d07a1abed835b529126c5c2c6bdf3212716e882a25d` (not edited).

### Main fixes from MAIN VII intake
1. The previous GitHub **A W P1 mask export had 51 out-of-range values**. It is **corrected in this branch at the same original pathname**: [ART_A_SOURCE_ONLY.json](../main-vii-r3-visual-refinement-20261209/ART_A_SOURCE_ONLY.json), with original Git commit history preserved. V1 W phase0 starts `00,18,1C,1E,3C,78,FC,FE,FC,F8,FE,FC,78,3C,1E,1C,18,10,00,00`; full V1 240-byte mask validation PASS.
2. B acts I/III and C act I had **P1=$00 against BG=$00**, making shadow invisible on empty cells. B/C historical palette pairs now use P1=$0C, strictly distinct BG and proxy ratio >2 in all acts, **not an artistic selection of B/C**.
3. New A30: **30 single-scanline PF geometry masks for trees and low horizontal boulder**, versus previous cross-like five 6-line bands. Stone glade uses original nonblocking target cell with negative-space clearing, no extra exit or phantom walkable tile. Exact 30-row and compact A5 fallback 4-bit art in [A30 JSON](ART_A30_V2_SOURCE_ONLY.json); full 23 map-specific encoded PF four-byte-per-scanline data in ZIP.
4. New P1 irregular negative-space absence has **4 directions ×3 small internal frames** (8×20 each). All 3 acts, heading stills and GIFs in native 160×192 source size plus 4:3 aspect-correct images. Numeric 3×3 cross-heading minimum Hamming ≥43 pix, internal centroid shift <0.7 model pixel; **not human readability proof**.
5. U3 and three original wing frames unchanged, native Music B/HF-Q01 untouched; exact R3 maps, score, coordinates and all puzzle rules unchanged. No ROM edited/built.

### Actual offline model gates
23 original maps ×2 styles = **46/46 occupancy tests PASS**; all 23/23 old-vs-A30 and all 23/23 A30-vs-A5 images have nonzero RGB diffs; 9/9 A/B/C act P1/BG pairs are distinct (digital proxy only); 24/24 selected actual overlay model cases retained PF-colored stone pixels, minimum **124**. 12 GIF native 1× + 12 aspect-correct heading previews. More detailed source/model evidence in ZIP.

### Critical resource gate
Uncompressed A30 23 maps ×6 bands ×30 rows ×4 PF register bytes = **16,560 bytes**, impossible by itself in **16,384-byte F6**. A raster row catalogue in the model has 214 unique four-byte rows => 856 byte dict +4140 1-byte indices=**4,996 byte theoretical**, **excluding all CPU decoder/ROM bank/RAM/raster overhead**. Complete 120-byte-band dict ≈7,698 bytes. Compact A5 43×20+138=**998 byte theoretical**. New P1 mask set 240 byte replaces previous same-size 240 byte set (net 0 mask data). Do not assume real fit!

### Authority and next
GRAPHICS recommends **A30 as next artist review original** with **A5 compact fallback**. User/MAIN choose; no native assembly, Stella/Gopher, RTC monitor, hardware, human uncoached 1× test or independent Verification has been performed. The missing original G symbolic generator is still an independent HEALTH gate. No later HTML integration, native ROM, M8, cutover, merge, or release authorized by this publication.

[Technical handoff](TECHNICAL_HANDOFF.md) | [Exact new JSON](ART_A30_V2_SOURCE_ONLY.json) | [Original issue and review thread](https://github.com/Odourman/mellanrum/issues/81)