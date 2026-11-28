# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

| Grind | Status | Beslutskonsekvens |
|---|---|---|
| Exakt 16KiB F6 ROM/4 banker, 2 clean native + CI | PASS | Identitet låst |
| Full 18 714 image-RCA 248 fixed +737 retained | PASS_BOUNDED | Kan gå vidare för grafiskt jämförande prov |
| FRI long profile all four strict raw PCM against PR62 | **FAIL i stock fase 3** | Kräver uttryckligt ställningstagande eller separat fixorder före eventuell promotion |
| Native FRI audio BUS writing timestamp | **FAIL i f34 scoped**, −15 colclock×7 | Sound-timing inte globalt identisk |
| Ärvd PR58-PCM-causality | INCONCLUSIVE | Ej släckt |
| PR65 15/15 i Stella och Gopher | PASS_BOUNDED | Spelbar körväg |
| 12/12 U3 och fyra naturliga markörer i jämförbar scen | NOT_RUN denna runda | Developer/graphics referenser finns, inte egna PASS |
| Full read-before-write samt stack/RAM/F6 allpath | INCONCLUSIVE | Bytebudget skyddad, ingen releasegaranti |
| Alla giltiga 76-cycle/TIA deadlines | INCONCLUSIVE | Kräver särskild riskgranskning |
| 3.24M idle och minst 1M aktiv Pachinko | NOT_RUN | Senare separat PACHINKO |
| Mänsklig playability, audio/art | NOT_RUN | Separat godkännande |
| Äkta Atari2600 original och RetroN77 | NOT_RUN | Ej emuleringsbevis |
| Merge, tagg, release | NOT_AUTHORIZED | Ingen åtgärd |