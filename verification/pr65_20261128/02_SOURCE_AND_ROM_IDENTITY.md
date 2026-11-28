# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

## Verifierade identiteter

| Objekt | SHA / belägg |
|---|---|
| PR65 HEAD | `06f705d98a8411178816fa2c9c80e8d23a7cff64` |
| ROM / 16 384 B | `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498` |
| Git blob ROM | `55da1993ac9498a8d3b516f9b7baf4bfa3d156ae` |
| main.asm Git blob | `08b1a38c8a59cb35ec91e0f4b9a094565e5d0345` |
| data.inc Git blob | `97752601ccee7b49bd9fee9627919f5e801296c5` |
| PR62 ROM | `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace` |
| PR64 ROM | `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7` |
| PR58 ROM | `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5` |
| CI native run/job/artifact | 46189076859 / 141115518146 / 15280832851 |
| CI archive SHA (fetched) | `2890f8310040433ce3a2a9897da6d935ec9fad18f6128cc57190d628e59c8fe3` |
| Developer full Drive ZIP | 71 538 135 B, SHA `25b5b8c04a68abfb3730aa914ddd12d8bd0adafcfa46bcc4abf562f8a2bb6b3c` |

Developer ZIP rekonstruerat från separat 40MB + 31 538 135B, utan byteändring: ZIP CRC PASS, 684/684 root manifest, tre explicita ytterligare SHA-manifest. Verktygspinnar i PROVENANCE/TOOLS.json. PR65 bank-SHA finns i PROVENANCE/identities.json. Källträdet i arkivet är **bevis**, ingen ny implementeringsbranch.

Live PR-status kontrollerad vid intake: PR65/64/62/58 öppna Draft/unmerged. Slutlig kontroll görs efter eventuell separat verifieringspublicering. De äldre main-statusfilerna från 2026-11-22 motsäger inte senare faktiska versionsbundna källor.