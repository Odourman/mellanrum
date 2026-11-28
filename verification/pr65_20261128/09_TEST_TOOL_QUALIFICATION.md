# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

## Mätmetoder och orakel

**DASM:** Pinnad 2.20.14.1 med exakt exe-SHA; två oberoende rena outputkataloger samt två verkligt nedladdade CI-builds och Drive-byte. **Stella-libretro 8.0_pre:** exakt core-SHA `2130ed1153cef66ef3f34bf9063f675f1f3342bc18320eb9ae5101743e3042df`. Egen ny C `native_replay` från original `TOOLS/lab/src/native_replay.c` byggd separat med cc/ldl/crypto. Testad genom kall PR65-A/A2 18 714 callbacks, identiska alla 128-byte RAM, full framehash och ljudbatchhash, inga boundary_errors. För profil3: egen kall PR65/P65-repeat och PR62/PR62-repeat, identiska ljudbatchhashar per ROM; positiv 12k/12k metadata/rate; negativ FIRE(f33/f34)=0 i Gopher visar oraklets känslighet för just orsaksförmodan.

**Gopher2600:** Pinnad native ELF SHA `7b12dff57fcb73154122d2477f35d9c8ae8b344649bc0faa8ff6f5663c70470b`. Separat verklig headless CPU full 15/15 och riktad verklig `TRACE STRICT` på TIA AUD-registret, mot kontrollversion PR62, diagnostisk PR64 och negativ inputändring. Riktiga bus writes, inte bara CPU-PC-begynnelse.

**FAST vs stock:** TEST TOOL LAB:s binärinstrumenterade FAST/frame-latched verktyg är kvalificerat för sin tidigare exakta PR62-pinne, **inte** automatiskt PR65 eller stock-opatchad input. Den utvecklarens 0-PCM-profil är en annan capture-konfiguration och same-ROM-resultaten är inte numeriskt överförbara utan separat verktygskvalificering. Tidigare jämförelse av WAV från två olika fångstkontrakt märktes `INVALID_HARNESS` och förkastades.

**Båda testvägarna har begränsningar:** Stock libretro har historik av frame-/inputdivergens i andra PR62-controllerprofiler; kall A/A kontroll här begränsar risk just för genomförda profiler. Gopher-index/PC behöver bankkontext och verifierat inneboende TV-frame-protokoll. Räkna inte alla frontendcallbacks som individuell debugger-scanline-mätning.