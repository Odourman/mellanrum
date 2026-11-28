# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

## Ny emulatorevidens, inte en omräkning av gamla testlistor

Från fyra fräscha processer med exakt `final_campaign_stock.mask`, vardera 18 714 callback-frames, stock Stella/libretro. Fulla 160×228 framebuffer SHA-256 per frame; all A/A-kontroll av PR65 inklusive 128-byte RAM, inputcallback, ljudbatch-hash är identisk.

| A vs B | Skilda framebufferframes |
|---|---:|
| PR62 vs PR64 | 985 |
| PR62 vs PR65 | 737 |
| PR64 vs PR65 | 248 |
| PR65 vs nytt PR65 | 0 |

Varje frame som skiljer PR65 från PR62 ingår i de avsiktliga 737 split-flygbilderna; varje PR64-vs-PR65-frame är en icke önskad PR64-skuggläsavvikelse. `f11727/11728` och `f18448/18449` har nyfångade 1× PNG. Tabellerna jämfördes byte för byte från **båda verkligt omassemblerade** PR62- och PR65-ROM-bank3. 33/33/32/32 giltiga read slots identiska, även legacy-tail/alias, noll page-cross inom domän. Respektive bas i PR65: FE00/FE18/FE30/FE48; PR62 FE50/FE68/FE80/FE98. **Detta ger inte ett globalt rasterdeadlinesbevis.**

Ugglans fyra lodräta positioner och tolv U3-riktning/vingbitmapmasker stöds av original/source och en fungerande ny emulatorkampanj. En jämförbar, ny, **naturlig tolv-vittnen-gallerikampanj** har dock inte självständigt genomförts: `INCONCLUSIVE` som full grafisk acceptans. Fyra markörer, akt III-mörker, pil, symboler, sten och barrträd finns i kampanjens autentiska bilder; separata fulla 4-former-same-scene samt digital kontrast/CRT/mänsklig bedömning `NOT_RUN`. **NYTT självständigt ROM-bytebevis:** de första 3 840 score-databyten i var och en av bank0, 1 och 2 är byteidentiska mellan exakt PR58, PR62 och PR65. Summa **11 520/11 520 original-scorebyte PASS**. Rå SHA per 3 840-byte-segment finns i `ANALYSIS/score_11520_direct_rom_bytes.json`.