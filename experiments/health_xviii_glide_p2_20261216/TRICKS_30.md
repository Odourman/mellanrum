# HEALTH XVIII – 30 tricks, DF component
Prior project assessment: https://github.com/Odourman/mellanrum/blob/3dc18ccaf312db5c6c972c3fc3c3f4a4f0b0e756/experiments/health_xvii_presentation_20261215/TRICKS_30.md. Reassessed for budget/scheduler, not imported proof. No new generic research or hardware.

| # | Technique | Assessment |
|---|---|---|
|1|Sprite multiplexing|No new actor; preserve renderer; no claimed gain.|
|2|Mid-scanline GRP rewriting|Reject extra writes in component; previous VST-01 separate.|
|3|Venetian blinds|Not introduced; diagnostic palette only.|
|4|Sprite flickering|Not introduced; Bristning readable.|
|5|Dynamic playfield sprites|Keep DF; actual B integration blocked.|
|6|Mid-frame resizing|Preserve hazard size.|
|7|Asymmetric playfield|Preserve bank3 unchanged.|
|8|Two-line kernel|No new kernel; no visible cost assumed.|
|9|VDEL|No new pipeline.|
|10|HMOVE fine positioning|Unchanged bank3, full timing equivalence not proven.|
|11|Late HMOVE|Reject portability/timing risk.|
|12|Raster color changes|Diagnostic COLUBK using existing publication; GWS4 shares brightness, not approved art.|
|13|48-pixel six-digit score kernel|No counter/HUD; FIRE modal absent on DF.|
|14|Multiple display kernels|Reuse existing, preserve title/coda aliases.|
|15|NUSIZ duplication|No new object.|
|16|REFP reflection|Preserve original masks.|
|17|Missile/ball reuse|No new body for P2; preserve hazard.|
|18|Playfield score mode|No HUD or counter.|
|19|Priority switching|Avoid occlusion changes.|
|20|Hardware collision latches|Never replace logical collision; charge at StartAnim.|
|21|RIOT timer scheduling|132 actual polls, 422/215/420 minima; not WCET.|
|22|Stack/RAM mirroring|4 mode-alias bytes B3/B6/B4/B5; no extra physical RAM; liveness open.|
|23|Undocumented opcodes|Reject portability risk.|
|24|Precomputed tables/cycle exact|30B exact room table, packed 37-state scheduler plus identity/flag byte, reuse 89B alignment gap; no blanket fit proof.|
|25|Stack-based TIA tricks|Reject; existing stack protected.|
|26|Timing-based horizontal scrolling|Reject false positions.|
|27|SCABS|Forbidden F6 only.|
|28|Extra cartridge RAM|Forbidden 128B RIOT.|
|29|DPC|Forbidden.|
|30|DPC+/CDF/ARM|Forbidden.|
