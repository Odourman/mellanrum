# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

## G0: två nya rena native byggen, byte för byte

Källa: faktisk PR65 `CANDIDATE/rom` från utvecklararkivet, matchad mot live GitHub source blobs `main.asm`/`data.inc`. Byggkommando från källmapp i separata rena kataloger med den originalpinnade binären först i PATH:

```bash
PATH="$DASM_DIR:$PATH" python3 rom/f6/build_f6.py --out /abs/clean1
PATH="$DASM_DIR:$PATH" python3 rom/f6/build_f6.py --out /abs/clean2
cmp clean1/MELLANRUM_16K_NTSC_F6.bin clean2/MELLANRUM_16K_NTSC_F6.bin
sha256sum clean1/MELLANRUM_16K_NTSC_F6.bin
```

Båda gav ROM SHA som identiskt matchar full Drive-kandidat, Git binary blob och **båda ROM-objekten i faktiskt nedladdad CI ZIP**. Behåll `BUILD/clean1` och `clean2` med `.lst`, `.sym`, bankbinärer, byggmetadata och SHA-manifest. Full original stdout/stderr i `BUILD/logs`. DASM executable SHA `cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291`, version 2.20.14.1.

Banker SHA256, i F6-bankordning:

- 0: `66508703602210e4f7d71bf5a6ac7011528dd26b4ac66c312dd901d191c3ac83`
- 1: `364904c4e8664c56eca9431d2a93cc828b381b503451cd8bd9b783672d411be1`
- 2: `847e91e39d514896488d803ba224a1dce2fa94daa6c3851aa690cf26a6d4940c`
- 3: `793412d62788c945fd5976329057c3cab637d60756a060fa0aa5d751f0deba2f`

Resetvektorer i banker0–2 pekar på FF9A och bank3-vektorn på F000. Gemensam F6-banktrampolin bekräftad statiskt. Ny 18 714-frame Gopher-exekvering med 15/15 rum ger bounded bank- och CPU-stabilitet, men explicit full hotspot/returstack BUS-trace för samtliga banker var **NOT_RUN**.