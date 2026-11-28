# CPU input bus – genuine native Gopher vs Stella callback
**PACHINKO diagnostic-only**, 2026-11-28. Exact PR62 commit `c983df385fef2181b5bde09e92e34090b97bf520`, 16384B F6 NTSC SHA256 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`. PR61 `ef23e846b6b5ed9ba120ffbced01670d1bd29cf7b8cb2d0dcce841820bb81bf8`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`.

[Complete own raw evidence, 10 detailed reports, 4 full real TIA WAVs, binaries, native scripts (Google Drive)](https://drive.google.com/file/d/1-Wfbw2P4DPjH4eIy-WEvdfxkLZSjBfwj/view) — 22,730,785 B; SHA256 `bbb4bb78b55201e018458391c72c9f7d0d4f1fbcab3a3c668b0519a3be09611c`; 283 ZIP entries, CRC PASS, 282/282 own file hashes independently checked on uploaded readback.

New real Gopher2600 headless `SCRIPT`, `TRACE STRICT 0x0280`, `TRACE STRICT 0x000c`, `TRACE STRICT 0x0282`, `ONTRACE CPU,TIA` with actual controller state.

**Normal:** actual CPU read from SWCHA=$7F (Right held; bit7 active low). **Controlled 1-frame Right release:** actual CPU reads SWCHA=$FF, runs no-direction path and stores moveDir FF/moveWait0; following Right gives new repeat sequence. Other SWCHB and INPT4 read-events and register snapshots in raw Gopher logs. Three 375-frame SCRIPT runs, zero parser errors. In the stack/bank traced 16-frame region, 16 FFF6 and16 FFF9 read events, zero stack F6–F8 access observed. 

**Historical anomalous Stella actual SWCHA read: NOT_RUN/INCONCLUSIVE** because the existing libretro core exposes frontend callback and 128B RAM, not a CPU input-read bus probe. Recommend native Stella source instrumentation with precise PC/register/flags/bank/RIOT/timer/beam and negative drop/shift comparisons.