# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

## Egen source-guided verklig Stella-kampanj

Egen ny stock Stella process från titel, med kall ROM-start och exakt 18 714 callback-inputmasker. Alla 15 rum 0..14 nås i rätt ordning; spelregelbaserade vinststatusar fångade; coda vid frame17985 och återgång till titel vid 18705. Inga RAM-POKE eller produktkodändringar. PR65 egen andra kall process producerade **0/18 714** RAM/framebuffer/PCM batch-differenser. Alternativa vägar, 15 kausala FIRE-omissions och 15 SELECT-återhämtningar utfördes **inte** nyss på PR65: tidigare utvecklarresultat är annan bevisklass.

## Egen ny native Gopher2600-kampanj

Exakt PR65 byggets spelbara ROM, verklig Gopher headless med source-guided controllerkommandon. Samtliga 15 vinster, coda och titel, original 172 checkpointvärden, 18 713 kompletta 262-linjers TV-observationer plus första partiell 20. Körning exit0, sammanställd från **rå stdout** av ett självständigt analysprogram som finns i paketet. Detta är ny emulator-exekvering, inte återtolkning av utvecklarens logg.

## Idle

Från naturligt nådd start av sista rummet testades 12 000 färska Stella callbacks utan vinnande FIRE-sekvens; mode/room förblev samma. Andra rum och PACHINKO:s 3 240 000-frame idle/1 000 000 aktiva stress finns inte som ny självständig täckning. Detta visar inte generellt att passiv vinst är omöjlig.

## Grafikstatus

Verkliga bilder i 160×228 1× native och hela video 640×456/60fps är autentiskt från emulatorkörningen. Upphovsversionens konst, dess fulla kontrastkrav och uttrycksgrad är mänskliga beslut, inte maskinbevis. Fysisk konsol `NOT_RUN`.