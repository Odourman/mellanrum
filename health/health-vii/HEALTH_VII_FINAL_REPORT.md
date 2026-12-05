# MELLANRUM — HEALTH VII: PR70 kernel headroom and resource lab

**Disposition:** `HEALTH_ARCHITECTURE_LAB_PASS_WITH_LIMITATIONS`  
**Role:** HEALTH; bounded technical audit and experiment, not ROM Development, PACHINKO, or independent Verification.  
**Date:** 2026-12-05  
**Product under audit:** PR70 V6, commit `8f832c50e37361b206acadeead17892875da171e`, NTSC F6, 16,384 bytes, SHA-256 `b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7`.  
**Separate experiment ROM:** SHA-256 `4a6caa65ad677cb73356424fa8f4de4028178818a1794151b4ee4bdc61f9c184`, 16,384 bytes. It exists only in this lab package and is not a product candidate approval.

## Decision for MAIN VI

I built and measured a narrowly scoped crown-loop experiment. It reduces the instruction-count path at the crown-to-stem transition from the PACHINKO-reported 76 cycles to 72 cycles by moving an X preload before the crown and using a same-page fall-through/table load arrangement. This meets the work order’s 72-cycle ambition for that transition. The crown PF write positions in the candidate remain at the same observed color clocks as PR70, and a one-NOP positive control moved all four crown writes by exactly +6 color clocks. The nominal smallest PF margin remains **1 color clock at foot PF1L**, unchanged from PR70. The experiment therefore recovers transition instruction budget but does not resolve the tightest raster deadline.

Across the captured 5,512-frame PACHINKO controller sequence, candidate vs frozen PR70 had zero differences in input callback, framebuffer hash, visible-frame hash, or PCM callback hash. There were 15 frame-RAM snapshot differences, all confined to byte `$FC`, attributable within this sampled trace to changed JSR return-address residue after code relocation. That is a bounded sample, not a universal proof of FRI, all campaign states, or physical TIA equivalence.

**Recommendation:** give ROM DEVELOPMENT the candidate patch as a separately reproducible, narrow timing experiment to test on its own branch, with a specific warning that PF1L foot has only one nominal color-clock margin and that broad parity and gameplay gates remain open. Do not merge it, call it LAB_BEST, or release it. Keep frozen PR70 as the accepted baseline until a separately authorized product implementation and independent re-verification complete.

## Authority and identity

The complete HEALTH VII work order and current live project sources were checked. The frozen target is PR70, not PR69. PR69 remains protected and is not used as the new PURE-map rules oracle. The original PURE archive was read from its project Drive source; downloaded SHA-256 is `9110e7fb3827bf26b62d483f1198303de35ad413df0fda0dca244a03629bb7c4`. PACHINKO II’s final package SHA-256 is `47192f974dbb351e050d22a09a18bcd9e9f7b0b2bf9266097f9de26dc374bc8c` and report disposition is `PACHINKO_INCONCLUSIVE`; those are prior specialist results, not this lab’s tests.

The HEALTH experiment branch is isolated from product branches and rooted at the frozen PR70 source commit. The candidate source is the PR70 bank3 `main.asm` plus the diff in this package; banks 0–2 were not edited. No product branch, PR70, PR69, merge, or release was changed.

## G0 — identity and toolchain

**Status: PASS_BOUNDED.** The current shared Atari toolchain package was downloaded from the user’s common Drive toolchain folder and verified against its included SHA256 manifest. The ZIP was 13,614,509 bytes (SHA-256 `b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b`); the nested tar SHA-256 was `ae8b407a53457589d302ed493bcbf1e5bcadb5631d758c9396be9ca2331561c3`. Package-listed versions: native DASM 2.20.14.1 (Debian package), Stella 6.7.1, Gopher2600 v0.55.0; the actual executable and package hashes are in the evidence files. Native DASM smoke and repeat build passed; Gopher smoke ran 1,800 frames; FFmpeg/FFprobe decoded a real stereo TIA WAV. The full packaged smoke stops at `xvfb-run: command not found`. Native Stella GUI screenshot smoke is therefore `NOT_RUN`; Stella 8.0_pre libretro build8005 was used for the real captures and its exact `.so` SHA is recorded. No system tool was installed.

The PR70 binary from Drive, PR70 checked-in source ROM and downloaded CI artifact all identify as SHA-256 `b30f680…bec7`. Two independently invoked clean native DASM baseline builds match those exact bytes. CI build1 and build2 both compare byte-for-byte equal to the Drive and checked-in ROM. The full baseline and candidate per-bank hashes are included.

## G1 — architecture and baseline resource map

**Status: PASS_BOUNDED.** The relevant F6 architecture is ordinary four-bank 4,096-byte banking: bank0 and bank2 carry score/control streams; bank1 includes score data/driver and decoding; bank3 carries Reset, title/campaign/FRI/coda code and tables. F6 hotspots are `$FFF6–$FFF9`; reset/IRQ vectors are at `$FFFC–$FFFF`; common-bank return/reset trampolines must preserve identical PCs. There are no cartridge-RAM or coprocessor resources. The current native build asserts all four bank lengths, the F6 bank-return stubs and vectors, and coda not crossing the hotspot.

Bank0, bank1 and bank2 are byte-identical between PR70 and the experiment. Bank3 SHA changes; 565 byte positions differ after code/data address relocation. This count is differing byte positions, not 565 inserted bytes. Candidate stays exactly 16,384 bytes. The separately reported 121 bytes of explicit bank3 `$EA` padding are fragmented at fixed origins and are not demonstrated as safe, contiguous, reachable capacity. No safely reclaimed ROM byte is claimed. No bank calls were added to the visible renderer.

The source allocates 118 working bytes from `$80–$F5`, with `$F6/$F7` reserved and `$F8–$FF` the stack/RAM mirror. `pfbuf` occupies 32 bytes `$80–$9F`, `owlRenderScratch` 16 bytes `$A0–$AF`, and `mapRows` 8 bytes `$B0–$B7`; named state and pointers fill the remaining working region. The complete 128-byte owner/region table is attached. It is a static allocation map, not global interprocedural liveness proof. In both 5,512-frame trace captures the lowest observed SP was `$F8`; stack writes reached `$F8` and no sample wrote `$F6/$F7`. This gives two observed bytes below the sample’s deepest stack write, not proof for every reachable call sequence. Current product introduces no RAM byte and the candidate introduces none.

The captured baseline/candidate stack/RAM traces corroborate the `$FC` residue change in that input sequence. Do not conclude that any byte is aliasable or free from that fact. RIOT timer/frame-phase, all-mode worst-case CPU headroom, all indirect targets and complete CFG reachability are not exhaustively proven by this lab.

## G2 — crown timing and measured raster writes

**Status: PASS_BOUNDED for the narrow crown experiment; raster deadline target not met.** PACHINKO II reported 74 CPU cycles crown-repeat, 76 crown-to-stem, 73 stem-repeat and 72 stem-to-foot. HEALTH reproduced the campaign and measured the candidate’s visible PF-write PCs/hctr through the read-only Stella core adapter. Candidate write groups appeared in all four campaign rooms. The candidate’s nominal writes are:

| Band | PF1L | PF2L | PF2R | PF1R | Minimum nominal margin |
|---|---:|---:|---:|---:|---:|
| Crown | 51 (31 CC) | 78 (36 CC) | 144 (2 CC) | 171 (7 CC) | 2 CC |
| Stem | 18 (64 CC) | 42 (72 CC) | 144 (2 CC) | 153 (25 CC) | 2 CC |
| Foot | 81 (1 CC) | 111 (3 CC) | 144 (2 CC) | 174 (4 CC) | **1 CC** |

Parenthetical values are `deadline − (measured hctr + PF pipeline delay)`, using the project’s 84/116/148/180 CC nominal first-pixel deadlines and measured two-CC PF delay. This is the documented model/convention, not silicon capture. Candidate beam rows show the measured counts sum to 287,232 observations per target hctr/write over the four rooms; exact room counts are in the raw beam histogram. Crown writes agree with PACHINKO’s 51/78/144/171 report.

The native candidate listing shows `BPL LFCrownContinue` from `$F9C0` back to `$F995`, a same-page branch. The candidate path arithmetic from the final crown write through the non-taken branch and stem setup to the next `WSYNC` is 72 CPU cycles, four cycles fewer than the 76-cycle frozen baseline path. The repeated crown path is also 72 instruction cycles in the candidate; branch is same-page. The kernel body and timing outside the isolated transition must still be independently recalculated for every path. No code change shifts the existing PF deadlines in the candidate trace.

A calibration-only specimen inserted one NOP before crown PF1L; its ROM SHA is `2ae9f91416a228009997f396a30de1aa63dedf5449f4e1c0f06da54ff36383bc`. All four candidate crown writes moved exactly +6 CC (two CPU cycles), as expected, while the other bands did not move. This is a useful positive sensitivity control for beam hctr, not a product candidate. The negative input experiment is inconclusive: mask changes did not produce the expected input-callback hash divergence through this frontend queue; later RAM/frame/audio diverged. Do not qualify the input-callback channel as independently sensitive from this experiment.

## G3 — resource recovery and 15-room feasibility

**Status: INCONCLUSIVE for broad reclamation; no bytes/RAM are proven reusable.** The experiment improves a single loop path by four instruction cycles. It does not reclaim ROM capacity or a general per-frame CPU budget; there is no measured net ROM-byte savings, VBLANK/overscan slack result, or new stack margin. Bank0–2 remain exactly unchanged. No alias, compressed codec, deleted legacy path, FRI simplification, timer reuse or added hardware was attempted. This is deliberate: the baseline’s 4-room campaign has only 4/15 of the PURE maps, and a false RAM/ROM “recovery” claim would compromise future parity.

The PURE source describes 15 maps, 55 tree-pairs total, maximum six pairs in one room, and 120 logical row bytes at an uncompressed 8-row-per-map representation. PR70’s live campaign uses four maps: 32 base row bytes, six pair slots per map / 24 pair positions per side (48 side-coordinate bytes), and 8 one-byte per-room metadata arrays (32 bytes). A straight 15-room representation at the same simple layout would need at least 120 row bytes, 110 pair endpoint bytes, and 120 metadata bytes: 350 bytes, about 238 bytes beyond those current fields before extra status, art, interaction and control data. This is a lower-bound layout estimate; compact/alternative encoding may change it, but no such encoding is tested. Current explicit bank3 padding is 121 bytes and fragmented; it does not on its own cover this simple 238-byte delta, and no guarantee of future 15-room fit is supportable. Full-room integration is outside this authorization.

The complete 30-technique re-audit is attached. Only the combined crown prefetch/layout experiment and beam positive control were newly measured in this binary. The other technique labels describe current source/use or future design status and are not new technique benchmarks.

## G4 — parity/regression gate

**Status: NOT_RUN as a full candidate gate; bounded same-sequence parity PASS.** Native candidate builds were run twice from a clean output directory with shared native DASM and produced byte-identical 16 KiB F6 ROMs. The same 5,512 controller frames were captured in stock and bank/beam-hook configurations for both PR70 and candidate; no per-frame field changes occurred between stock and hook captures for either ROM. The C wrapper reported zero frame-boundary errors. Core is Stella 8.0_pre build8005, SHA-256 `2130ed1153cef66ef3f34bf9063f675f1f3342bc18320eb9ae5101743e3042df`; campaign mask SHA-256 `d6e2f79522ef8b1bbc046afb5f26a129caf6c3a56e08082a5ea0cc023cebb43c`.

Across the base-vs-candidate hook traces, 5,512 frames: 15 RAM snapshot differences, all at `$FC`; 0 input callback hash differences; 0 framebuffer hash differences; 0 visible-frame hash differences; 0 PCM callback hash differences. The captures are actual Stella callback/frame outputs. The PNG is a real candidate emulator frame, not a concept image. The WAV is real two-channel, 16-bit, 31,440 Hz Stella callback PCM, 91.85 seconds; FFprobe recognized it and FFmpeg decoded it.

This lab did not run candidate playthroughs in native GUI Stella and Gopher; all 900 physical plan configurations; the 13,390 model logical steps as actual game; 216,000 idle frames per room; 100 active starts per room; 720-frame coda; full title/FRI parity; all 262-line profiles per path; randomized stress; full restoration/Presence/echo edge suite; per-pixel independent geometry oracle; or all-path stack/bank proof. Existing PR70 tests are not relabeled as candidate tests. Human playability, physical Atari, and independent Verification/PACHINKO are `NOT_RUN`.

## G5 — candidate choice and open risk

**Status: PASS_BOUNDED for choosing what to hand off; NOT a release selection.** The experiment is better than unchanged PR70 for one measurable target: 76→72 cycles at crown-to-stem with the same nominal PF-write phases and no observed same-sequence visible/audio/input differences. Yet it misses the separate aspiration of ≥3 CC on every PF deadline: foot PF1L remains at 1 CC. It also lacks the broad gameplay and parity evidence required for `LAB_BEST`. Therefore select this as the **recommended narrow ROM Development experiment**, while retaining frozen PR70 as the official baseline. If further work is authorized, ROM Development should first reproduce the same-SHA build and 72-cycle path, then explore a separate way to increase foot PF1L margin without moving another PF write, changing any pixel/line or touching protected FRI/music; it must then perform the full candidate gates. This work order itself does not authorize product integration.

## Gate matrix

| Gate | Result | Reason |
|---|---|---|
| G0 identity/toolchain | `PASS_BOUNDED` | Frozen ROM/source/CI bytes reconciled; common toolchain verified; one GUI smoke blocked by absent Xvfb. |
| G1 architecture/resource map | `PASS_BOUNDED` | F6 map, banks, declared RIOT allocation, bounded stack/capture evidence; full CFG/liveness not proved. |
| G2 kernel timing | `PASS_BOUNDED` | Crown path 76→72; PF writes/calibration measured; 1 CC foot deadline remains. |
| G3 resource recovery | `INCONCLUSIVE` | No reusable ROM/RAM bytes or broad CPU budget proved; 15-room fit lower bound only. |
| G4 parity/regression | `NOT_RUN` | Same-sequence 5,512-frame parity bounded; complete required room/plan/idle/stress/oracle suite not run. |
| G5 candidate selection | `PASS_BOUNDED` | Narrow experiment recommended only for ROM Development evaluation; no `LAB_BEST` or product acceptance. |

## Reproduction and artifacts

The evidence package includes both source trees’ bank3 assembly, candidate patch/listing/build manifest/ROM, PR70 baseline ROM, per-bank hashes, RAM/room/technique matrices, same-SHA stock/hook traces, beam calibration table, candidate real PNG/WAV, capture logs and checksums. Toolchain use was native/local. See `REPRODUCE.md` and `SHA256SUMS` inside the ZIP for exact file hashes and local reconstruction notes.

## Scope and next action

This HEALTH result is a scoped experiment and diagnosis only. No product code was merged or published as a release. MAIN VI may decide whether to send the narrow source diff to ROM DEVELOPMENT for reproduction and broader tests. If that later implementation is accepted, order a new independent Verification and PACHINKO review on its exact final SHA. Do not treat this report or its green emulator capture as independent approval.
