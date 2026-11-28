# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

## Testad raster och CPU-buss

Native Gopher2600 originalpinnad 6507/TIA med källstyrd naturlig controllerinput: **18 714 TV FRAME-observationer**, varav **18 713 fulla 262 linjer**, en partiell första boot-scan på 20. Observerade 172 spelstatuscheckpoint och vinster 15/15. Ingen global pixelbeam-spårning av samtliga TIA-registerdeadlines för alla giltiga brancher utförd. 262 scanlines är varken full deadline- eller all-path-bevis.

Original source och ny native DASM: normal `Stem13` historiskt villkorat **75/76 CPU-cykler** i kompatibel renderdomän, med bara **1 CPU-cykel** marginal; HUD x9 känt **76/76** vid visst giltigt FIRE-target, **0 marginal**. Detta prov körde **inte** egen full x9/pending/Presence/echo/terminal kombinationsmatris. `Top16`, `StemLastFast`, `NextRow`, VSYNC/VBLANK timer, RIOT INTIM under naturliga samtidiga worstcase är fortsatta öppna gränser. F6-hotspottrampoliner och bankbytes är korrekta och en hel kampanj med ljud spelar igenom, men full pre/under/post CPU-bus stacktrace vid alla bankval är inte nyprovad.

**Viktig faktisk ny tidsskillnad:** Riktat Gopher TRACE STRICT visar fem CPU-cykler tidigare TIA-ljudskrivning vid FIRE f33/34 i FRI3. Sju 6507-busaccesser under frame34 blir 15 colorclocks tidigare, inte identiska trots lika registervärden. Negativ FIRE-utelämning tar bort hela det uppmätta diffmönstret. Eventuellt förändrad oscillator-/ljudfas är plausibelt men det ursprungliga nyfångade PCM-felutfallet har ännu inte isolerats till precis detta klocksteg med ett experiment som också bevarar render/inputstart exakt. Tabellen i `ANALYSIS/ANALYSIS_AUDIO_BUS_LEDGER.json` har exakta register, bank-PC, frame/scanline och klockvärden. **Ljudtimingparitet FAIL_BOUNDED; global all-path timing INCONCLUSIVE.**

Datakälla: Gopher raw `TRACE STRICT`, inte PC-instruktionsstart som proxy för faktisk skrivklocka. 76-cykelgräns och olika TIA-registers beamdeadlines får inte förenklas till en enda universell siffra. Ingen fysisk Atari-pass.