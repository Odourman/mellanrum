# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

# Riskstyrd handoff till separat PACHINKO, INTE aktivering

**Specimen:** PR65 ROM SHA `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. PACHINKO har INTE startats av denna rapport.

Prioritera: FRI Difficulty B phase3 natural FIRE f33/34, TIA AUD bus 7 writes −15 colorclocks, stock raw PCM f3 first int16 sampleindex 44118; negativa uteslut-FIRE-kontroller och kalla samma-ROM-repeat. Utred 3 320 kampanj PCM-batchhashdiff mot PR62 och eventuella gemensamma PR64-vägar; mikroskopiskt kontrollera om 5 CPU går i PlayScore/BeatTick eller annan passage före nästa resync. Stressa naturtrogna inputkanter, x9 FIRE med låst fireX och Närvaro/pending, sida/CPU-budget i split-ugglans sista stamrad samt PF/scratch read-before-write. Bevara verkliga bussloggar och SHA-pin; testlab FAST och stock får inte sammanblandas. Långtidskampanj 15×216000 idle + mål minst 1M aktiva stressframes tillhör senare separat auktoriserad PACHINKO; detta dokument är en plan, inte ett genomfört test.