# HEALTH XVII – all 30 tricks reassessed for B
Original list and prior source audit: https://github.com/Odourman/mellanrum/blob/7050a8ea921b01c838478e196cf82b7f0064c3e5/research/health_xiv_seam_resource_20261214/tricks_30.csv ; prior review https://docs.google.com/document/d/1ASGA7wDZNsYNILVOswdQJfdvpOBtDKM2/edit. Each assessed individually, no automatic authorization. Current B3ELF is bounded experimental fit.

| # | Technique | Decision for B |
|---|---|---|
|1|Sprite multiplexing|Existing per-row clipping; repack legal windows, no extra actor.|
|2|Mid-scanline GRP rewriting|Avoid extra writes; compare actual GRP times.|
|3|Venetian blinds|Considered intentional P2 erasure; no global alternate-line kernel, keep original U3 outside effect.|
|4|Sprite flickering|Use authored blank/fragment phase selection, not alternating sprites globally.|
|5|Dynamic playfield sprites|Core B: deletion-only PF windows and group AND.|
|6|Mid-frame resizing|Preserve Bristningens NUSIZ, no new size trick.|
|7|Asymmetric playfield|Core group-specific deletion; fixed right PF clock.|
|8|Two-line kernel|Existing hazard paths retained, no coarsening normal image.|
|9|VDEL|Rejected new pipeline; would alter first/last rows.|
|10|HMOVE fine positioning|Retain original positions and measure clocks.|
|11|Late HMOVE|No; cannot assume portable hardware or free timing.|
|12|Raster color changes|P2 palette and existing audio phase changes; no new unconditional color writes.|
|13|48-pixel six-digit score kernel|Not needed; reuse PF password UI, modal-only gateway.|
|14|Multiple display kernels|Existing text, normal, hazard, coda; modal reuses text, no separate FRI.|
|15|NUSIZ duplication|Rejected new copies/false positions.|
|16|REFP reflection|Keep explicit original directional masks; shared fragment intersection instead.|
|17|Missile/ball reuse|Preserve actual hazard M0/M1 timing; no P2 body.|
|18|Playfield score mode|Reject additional color ownership.|
|19|Priority switching|Avoid changing hazard/portal occlusion outside approved mask.|
|20|Hardware collision latches|Never replace logical cells/shield rules.|
|21|RIOT timer scheduling|Native first polls separate from raster, no extra frame/timer.|
|22|Stack/RAM mirroring|Audit guard/scratch; no assumed extra physical RAM.|
|23|Undocumented opcodes|Reject, standard instructions and portability.|
|24|Precomputed tables/cycle-exact kernel|Core optimization: overlapping aligned windows, source AND, carry through WSYNC, 3+3c vs NOPs.|
|25|Stack-based TIA tricks|Reject, protect call stack and mirrors.|
|26|Timing-based horizontal scrolling|Reject false positions and unintended geometry.|
|27|SCABS|Forbidden by mapper.|
|28|Superchip/Supercharger RAM|Forbidden.|
|29|DPC|Forbidden.|
|30|DPC+/CDF/ARM|Forbidden.|

Cross-project research revisited from HEALTH XVI source report: THE CABIN CL1 audit https://docs.google.com/document/d/1ANaTHWCzcyXEOZ9cy1cOsk-gdw4et0fzck_w4-M_y8E/edit (265-line negative despite same renderer; measure RIOT and raster separately); LET ME OUT audit https://docs.google.com/document/d/1LanX-VxxOp8dtJO-1ecndw-MPquEmujyo3n8h6K7g3E/edit (RAM mirrors/bank ownership and strict reference oracles); SKRAUN combinations https://docs.google.com/document/d/1dFgqNPsUrEuSajvVC8gGB8odt3WPm54KQXlzUAMCbFI/edit (multiplexing does not buy independent X/Y and color ownership). Prior research methods, not new foreign native evidence or imported canon. External advisory: Stella Programmer's Guide https://www.atariage.com/2600/programming/2600_101/docs/stella.html (76 CPU cycles per scanline, WSYNC and timed TIA writes); 6502 indexed page-cross timing, tested here by actual B2ELF/B3ELF trace rather than inference. Exact PF window greedy packing is upper bound not lower bound. See pack_study.py, pack_legal.py, visible_bounds.py and actual trace logs.
