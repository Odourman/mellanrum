# MELLANRUM – MAIN VIII / GRAPHICS-AUDIO II – FINAL ARTISTIC POLISH
**2026-12-13 | SOURCE_ONLY / SYNTHETIC_PROPOSALS / CODA262_FROZEN / NO_ROM_EDIT / MAIN_ART_REVIEW_PENDING**

## Read this instead of starting another renderer project

**[Complete, SHA-checked 30-file artistic decision package on Google Drive](https://drive.google.com/file/d/1F1yoTrh8tZGEiaboVYHiYcqFq_Vu4NhB/view)**

- **ZIP SHA-256:** `7c34a672a5d6dcc00231d96526d13b995be2ed2a42988e9b4502f953bbfa195d`
- **657,037 byte ZIP**; 29/29 source SHA-256 entries PASS, CRC PASS, uploaded Drive readback byte-for-byte identical and same hash; clean regeneration of **18/18** image/GIF/audio/JSON outputs byte-identical.
- **This exact ZIP is also on this GitHub documentation branch** as five sequential Git binary parts in [archive_parts](archive_parts/), verified by their actual Git blob SHA-1 against local split original. Use [assemble_verify.py](assemble_verify.py) to concatenate and verify. No product source path was changed.
- Open the actual full 8-section Swedish report **inside the ZIP**: `REPORT/KONSTNARLIGT_BESLUTSUNDERLAG_MAIN_VIII.md`, alongside exact masks and proposed replacement values in `DATA/EXACT_ARTISTIC_PROPOSALS_SOURCE_ONLY.json`.
- Actual Gopher video sampling reference: `REFERENCE/CODA262_20_REAL_VIDEO_SAMPLED_FRAMES.png` (20 samples from the **original locked CODA262 video**), plus `IMAGES/ACT_I_II_III_SAME_FRAME_COMPARISON.png`, `IMAGES/CODA_SEAM_ACTUAL_VS_MODEL.png`, `IMAGES/EIGHT_INTRUSIONS_BORDER_MASK_CONTRACTS.png`, `IMAGES/DEATH_SPRITE_EXACT_30_ROW_MASKS.png`, 2×36f GIFs and one short original **synthetic, not TIA** F major/F minor comparison WAV.
- `SOURCE/reproduce_from_locked_inputs.sh` uses exactly locked four inputs, FFmpeg and two local Python libraries, no new ROM build or network operations.

### Exact project source identity
[Official MAIN VIII order](https://github.com/Odourman/mellanrum/blob/6fc39b0bc29dda789c2fb03651d4ed7287765720/docs/MAIN_VIII_ARTISTIC_FINAL_POLISH_REVIEW_ORDER_2026-12-13.md).
Frozen CODA262 NTSC F6 16KiB ROM SHA-256 `68d638b3b248cf8672ef90f8f131a23f5389feb6f0a50941309bceb7d569bbfc`. Locked same-SHA Gopher video SHA-256 `1b55b4dd624dec6c0a66ed51a88340c905a750717b5a17ad71c7755c6265e33b`. Exact source/evidence archive SHA-256 `c23f34879e069cd27de664b7119987749f8311901d204268a528b250beeb7dba`. Prior GRAPHICS original ZIP SHA-256 `43a94b89a4d47e821802c8087cb1e8aac2c1dff871e74e30857e1e605f4acc4b`. Actual `src/coda12` files read; no reuse of other project canon.

### Eight reviewed areas and bounded decision options
| Area | Preferred artistic next comparison | Exact source-only cost hypothesis | Engineering approval |
|---|---|---|---|
| Act palettes | A `ActBG $B2,$72,$A2` vs actual `$B2,$62,$A2`; B `$B2,$82,$A2` reserve | one existing byte changed, net +0 ROM | NOT_RUN |
| Geometric Rupture | **Keep original four 30-row motion arrays**, embrace alien hard geometry instead of failed renderer reopening | +0 | Owner acceptance STILL OPEN |
| Invisible Presence | eleven exact byte replacements in four existing 15-byte peripheral masks, never on live hazard cells | net +0 | NOT_RUN |
| Death dissolution | keep ordinary U3, add two 30-byte masks for original 56→29→15 set pixels → blank, still36f | +60 art +4 ptr +12–30 selection bytes = 76–94 ROM excluding page align | NOT_RUN |
| Main music | **Keep CH0/Bass** and Music B. Two `CueF` existing-note replacements for triggered CH1 motifs | net +0, no extra free channel | Real listening NOT_RUN |
| SFX | optional `ProfileF[6]:$13→$18` for sparse borrowed Ab3/Fm cue; preserve death SFX | net +0 if allowed, reuse risk | NOT_RUN |
| Liberation | first **keep** existing special 1200f kernel, RLE music, dramatic sky band; optional exactly `LibSkyColor[64:65] $08,$04→$84,$84` | net +0 | Native alternate NOT_RUN |
| Artistic coherence | The forest gradually loses its grammar; recurring motifs progressively interrupted, not randomized glitches or cliched horror | design principle, no byte cost | owner decision |

**Key candor:** Current `MusicFrame` silence on CH1 when no gameplay cue; swapping `CueF` cannot magically create a continuous melody or 4-voice jazz chords. The videos demonstrate real CODA262 appearance, but all proposed recolors, fragment masks, boundary shapes and sound models are source-only visualizations. No native build/emulator test, artistic owner approval, new HEALTH work or later release step performed.

**Guardrails:** CODA262 protected, 15 maps/14 passwords, U3 and three normal wing masks, black visible Presence, 36f death, eight intrusion contracts, 1200f final, original Music B, NTSC F6 16KiB/128 RAM. Not automatically free FRI resource bytes. No production integration, new renderer, implementation, cutover, merge, or release.

**Status:** `ARTISTIC_REVIEW_DELIVERED / SOURCE_MODEL_PASS / HUMAN_ART_AUDIO_APPROVAL_OPEN / CODA262_UNCHANGED / NO_NATIVE_INTEGRATION`.
