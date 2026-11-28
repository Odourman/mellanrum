# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

## Snabbnavigering

- `00_MAIN_VI_EXECUTIVE_SUMMARY.md` — beslutsrelevant slutsats.
- `01_FINAL_VERIFICATION_REPORT.md` — full teknisk granskning, inklusive båda regressionerna.
- `02_SOURCE_AND_ROM_IDENTITY.md` / `03_NATIVE_BUILD_VERIFICATION.md` — källor, byteidentiska byggen.
- `04_GRAPHICS_REGRESSION_VERIFICATION.md` / `05_AUDIO_REGRESSION_ANALYSIS.md` — faktiska nya emulatorfynd.
- `06_RAM_STACK_AND_LIVENESS.md` / `07_CPU_TIA_RIOT_TIMING.md` — gränser och öppna risker.
- `08_GAMEPLAY_VERIFICATION.md` / `09_TEST_TOOL_QUALIFICATION.md` — nya kampanjer i Stella och Gopher, naturliga controllersekvenser.
- `10_FAILURES_AND_OPEN_BLOCKERS.md` — bevarade negativa kontroller och ogiltiga piloter.
- `11_PACHINKO_HANDOFF.md` — möjlig senare specialgranskning, inte aktiverad.
- `12_RELEASE_GATE_MATRIX.md` — PASS/FAIL/INCONCLUSIVE/NOT_RUN separat.
- `REPRODUCE.md`, `PROVENANCE`, `ANALYSIS`, `TEST_SCRIPTS`, `EVIDENCE`, `BUILD`, `ROMS` och `SHA256SUMS.txt`.

**Publiceringsregel:** Ett PASS gäller enbart faktiskt exekverat test. GitHub- och Drive-rapporterna ändrar inte PR65, tidigare PR eller release-status.