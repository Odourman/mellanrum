# HEALTH TECHNICAL QUESTIONS — GRAPHICS SOURCE_ONLY HANDOFF
Not an implementation assignment, not a request to modify protected Visual G or R3 HTML. MAIN decides separate authorization after its source recovery gate.

Exact new art + data: https://drive.google.com/file/d/1th3qU3IOaPKkN9EPzrJ5wIq3mvFsCJEF/view
SHA256: 018376200d751ea87d1768e0f7365630855a01a2d735c6fe7204d84bb959b4ed
Original SHA locked maps 46d8f43c39cebdce68a88285ce1ece0b4e8749ca6a7cd0e017e22b966644ccb7; HTML 7d39257bc8c2e0e96e75bff48d4cf8fa05b6390bf0b793adb2d6055e25e2a089; Visual G ROM 29f7e97d9c5ad1a510530d07a1abed835b529126c5c2c6bdf3212716e882a25d.

**Model-proven shared register issue:** 18/23 cart maps, 234/299 visible stone scanlines, show simultaneous green PF tree and gray PF stone. A single gray COLUPF for whole row turns 4328 tree pixels gray. Not acceptable.

1. Could a timed gray->green (with prepositioned green->gray) COLUPF window bracket a 16-colorclock nonblocking target cell on as many as 13 rows, at target x-columns 0..7, with actual 6507 color-write latency and sprite overlays? Two STA-zp operations require at least 6 CPU cycles total but not necessarily a 6-cycle separation; do not assume feasible or impossible without actual beam trace.
2. What actual remaining worst-case 76 CPU cycle/scanline budget exists once current PF0/PF1/PF2 changes, P0 U3, P1 Presence and Music B are accounted for? Verify 262 NTSC, 128B RIOT live variables/stack, standard F6 banks/hotspots.
3. Could a technically safe P0/P1/M0/M1/BL/single PF alternate exist? Missiles inherit P0/P1 colors; BL inherits PF color. Score mode ties PF halves to COLUP0/COLUP1 and can affect user-protected sprite colors. No independent third object color has been demonstrated.
4. Is proposed art packing legal: raw 23*6*30*4=16560B impossible uncompressed; model dictionary 220*4+4140=5020B theoretical before code/banks/timing? Include a separate fallback only if it preserves green trees AND stone gray, never silently weaken owner requirements.
5. If later authorized, provide exact commit, same-SHA ROM and 23 room-color tests across 3 acts, win, presence/wing overlap, scanline and cycle trace, actual screen captures. No native test has occurred in GRAPHICS.

All exact images 160x192 are SOURCE_ONLY / SYNTHETIC / NOT_STELLA_EVIDENCE. U3 sprites and Music B completely unchanged.
