# MELLANRUM – MAIN VIII / GRAPHICS-AUDIO / 2026-12-12

**THE RUPTURE, THE TWO PRESENCES & THE LIBERATION**

Status: `GRAPHICS_AUDIO_SOURCE_ONLY_COMPLETE / ARTISTIC_RECOMMENDATION / PHYSICAL_TIA_FEASIBILITY_NOT_RUN / REVISED_10B_LOGIC_ORACLE_PENDING / CONTROL_FROZEN / NO_IMPLEMENTATION`.

## Read order
1. `REPORT/MAIN_VIII_GRAPHICS_AUDIO_COMPLETE_REPORT.md` – full Swedish artistic and technical report.
2. `REPORT/MAIN_VIII_ILLUSTRATED_DESIGN_ATLAS.pdf` – 11-page image review; all illustrations are SYNTHETIC models.
3. `STORYBOARD/FEMTON_RUM_KONTAKTARK.png`, `STORYBOARD/BRISTNINGEN_TRE_PRINCIPER_TVA_FASER.png`, `STORYBOARD/ATTA_INTRANG_STORYBOARD.png`, `STORYBOARD/DOD_36_FRAMES_STORYBOARD.png`, `STORYBOARD/BEFRIELSEN_12_KEYFRAMES.png`.
4. `ORIGINALS/HAZARD_MASKS_AND_PALETTES.json`, `ORIGINALS/HAZARD_BITMAP_DATA_ONLY.inc`, `ORIGINALS/CAMPAIGN_16_BAR_ORIGINAL_SCORE.json`, `ORIGINALS/FINAL_20_SECOND_TWO_TIA_CHANNEL_SCORE.json`.
5. `REPORT/HEALTH_NATIVE_QUALIFICATION_HANDOFF.md` – TECHNICAL QUESTIONS, NOT a test activation.
6. `manifest.sha256`, `validate_package.py` – archive SHA/structure validator.

## Models and evidence
- All 15 campaign scenes rendered at original colorclock 160×212 and synthetic 4:3 aspect; their board mapping is matched to source design except explicit proposed 10B hazard cell34 overlay over old cell29.
- 36-frame owl death, eight invisible Presence intrusion GIFs, two-phase 4bit rupture, 48 sampled ending PNGs and a 20s GIF; timeline is 1200 NTSC frames.
- Five original synthetic WAV listening studies at 31,360Hz (not Stella, not exact TIA waveform), archived actual TIA pitch selectors used, original 16-bar F/Dm music and 20s finale.
- Static synthetic P1 same-cell overlap: 120/120 min213; shifted partial/full 5400/5400 min181 hazard-colored clock samples (threshold64), not actual TIA overlay/priority evidence.
- Source references under `SOURCE/` are LOCKED copies, not changes to source, ROM or accepted U3/Music B. No assembler/emulator or native integration executed.

## Reproduction
From clean extracted package:
```sh
python3 validate_package.py
# Rebuild deterministic source-only image/audio/report models on a separate copy:
python3 generate_graphics.py
python3 generate_audio.py
python3 make_report.py
python3 make_pdf.py
python3 validate_package.py
```
Model-only generation cannot reproduce native Stella/Gopher rendering or bit-exact TIA audio. A regenerated PDF can differ in metadata depending on the PDF writer's environment; `manifest.sha256` pins the delivered original.

## Frozen identity
CONTROL: `8ebcb2aa371376005ae277d29b56146fcbd76650edffb6f2a6917bde1621f908` (16KiB NTSC F6), source publication `50147965f6fa5a07d1f0f893cad9440922278f21`. Music B / U3 / 15 maps / 14 bankodes preserved, old source fatal on 10B29 superseded only in art overlay to 34 pending a new logic oracle. Campaign first, no FRI change or reservation. No implementation, HEALTH activation, merge, cutover, or release.
