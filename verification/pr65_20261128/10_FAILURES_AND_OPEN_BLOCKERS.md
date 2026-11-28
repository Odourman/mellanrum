# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

## Nya negativa resultat och avbrutna försök

1. **CONFIRMED BOUNDED FAIL – FRI fas3 strikt raw-PCM**: 1 667 094/12 574 952 int16 skillnader PR65↔PR62 i äkta stock-Stella PCM, 2 527 olika per-frame PCM-hashar; upprepade samma ROM-fas3 är reproducerbara. Inte endast WAV-header.
2. **CONFIRMED BOUNDED FAIL – FRI FIRE-start TIA timing**: 7 av 551 verkliga `AUDC0/AUDC1/AUDF0/AUDF1/AUDV0/AUDV1` busskrivningar i Gopher frame34 är −15 färgklockor i PR65 och PR64 vs PR62, samma registervärde. Negativ FIRE-utelämning 0 av 550 tidsskillnader. Ingen subjektiv hörbarhet bevisad.
3. **TEST_ENVIRONMENT TIMEOUT:** icke-avslutad första parallella FRI-batch. Flera delprocesser avslutades, andra nådde tidsgräns. Den ofullständiga batchen klassades NOT_COMPLETED; samtliga fyra par kördes sedan sekventiellt med normal exit0. De partiella loggarna finns i den separata foldern och får inte räknas som 12k-framgång.
4. **INVALID COMPARATOR:** en pilot försökte jämföra ett utvecklararkiverat FAST/instrumenterat WAV direkt med ny stock-WAV. Eftersom input-/capturekontrakt skiljer sig var det inte giltigt för att tillskriva PR65 regressionen; den stora rådiffen kastades som bevis. Reproduktion sker enbart stock↔stock och Gopher↔Gopher.
5. **GLOBAL TIMING/LIVENESS INCONCLUSIVE:** full RAM read-before-write i alla split-/terminal-/banklägen, alla 76-cykel/TIA-registerdeadline, samt all-path x9 återstår.
6. **HUMAN/PHYSICAL NOT_RUN:** ingen användar- eller annan människas blindtest/ljudlyssning eller original Atari/RetroN77-test genomförd.

Ingen produkt-ROM har ändrats eller reparerats i verifieringsrollen.