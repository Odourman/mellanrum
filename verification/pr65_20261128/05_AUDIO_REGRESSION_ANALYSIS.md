# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

## FRI SKOG: strikt falsifiering av ovillkorlig ljudparitet

**Ny oberoende standard-Stella/libretro-fångst**, originalpinnad `.so` SHA `2130ed1153cef66ef3f34bf9063f675f1f3342bc18320eb9ae5101743e3042df`, inga binärpatchade frame-latches. Fyra separata naturliga profiler ×12 000 callbacks för PR62 och PR65. WAV från samma 31 440Hz, 2-kanaliga PCM-output före resampling; varje WAV 6 287 476 **stereo sampleframes**, 12 574 952 **int16-värden**.

| FRI-profil | PR65↔PR62 rå int16 diff | PCM-framehash diff | FB-hash diff |
|---|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 3 | **1 667 094 / 12 574 952** | **2 527 /12 000** | 0 |

Första olika int16 i fas3: index 44 118, ungefär 0,70 s (samma samplesize och antal). Fas3 upprepad i separata processer för båda ROM:arna med **0 olika PCM-framehashar inom varje ROM**, alltså inte en slumpmässig enstaka dålig fångst i detta omprov. Motsvarande C-framecallback/resultat har samma antal samples per frame. Rå 128-byte RAM är *inte* direkt jämförbar över dessa källversioner på grund av ändrad PF-buffer/scratch och stackreturbyte; framebuffers är identiska.

**Ny Gopher2600 maskinBUS**, `TRACE STRICT` på sex TIA AUD-adresser. FRI fas3 startas med Difficulty B, FIRE vid callbacks33–34; 85 emulerade frames, 551 faktiska AUD-writes per ROM PR62, PR64, PR65. Vid frame34 skiljer **7 skrivtider** för PR65 vs PR62, alla **−15 colorclocks / −5 CPU-cykler**, värden exakt lika; PR64 följer PR65:s tider i detta fönster. Exempel AUDF0: SL21 CL+103→CL+88, AUDC0: SL22 CL+10→CL−5. `CL` är relativ till synlig region; inom samma scanline är skillnad 15 colorclocks; absolut klockvärde = CL+68 om Gophers konvention. Direkt skrivtid är busstiming, inte början på STA. Ingen RAM-POKE. Från tidigare spår har de senare CPU-baserade registren samma timing igen; korta emissioner kan ändå påverka audio-oscillatorns fas.

**Negativ kontroll:** PR62/PR65 Gopher samma fas3-prefix men **ta bort just FIRE vid callbacks33 och34**. Båda körningarna får 550 AUD-writes med **0 skillnader i position, ordning och värde**. Med de ursprungliga FIRE-callbacksen finns 7 skillnader och 551 skriver/ROM. FIRE-utlöst sekvens är alltså en nödvändig trigger i det undersökta fönstret. Detta isolerar triggern men bevisar inte exakt 6507-subrutins första avvikande PC/JSR eller full mänsklig hörbarhet.

**Testmetodskonflikt, inte glömd:** Utvecklarens FAST/frame-latched profil visade 0/4 PCM-skillnader mellan PR65/PR62; den är en opt-in binärinstrumenterad teknik med annat input/render-kontrakt och får **inte** användas som orakel för stock asynkrona hårdvaruliknande sampling. En ursprunglig korsjämförelse mellan FAST-WAV och stock-WAV var metodiskt ogiltig, förkastad och noterad i `10_FAILURES...`. Någon ändrad produktbyte har inte gjorts.

**Äldre PR58:** ny egen stock phase2 PR58 vs PR62/PR65 har ~4,26 miljoner olika int16, men full fyra-fasers-RAW-PR58 och verklig teknisk rotorsak har inte nytestats. FRI-arvet från PR58 är fortfarande `FAIL` för strikt byteparitet och `INCONCLUSIVE` för orsak/konstnärlig betydelse. PR65:s kampanj ger 3 320 andra PCM-framehashar vs PR62, PR65 och PR64 däremot noll i samma callbackprofilsvariant: kausal RCA `INCONCLUSIVE`. Inga mänskliga lyssningsprov.

**Teknisk disposition:** `FAIL` för kravet "PR65=PR62 alltid samma raw PCM och TIA-skrivtid" i stock test; `INCONCLUSIVE` för om fas3-skillnaden hörs eller är ett spelmässigt/artnärligt hinder. Avstå från release/promotion. Varje framtida ändring kräver separat användarbeslut, egen ROM-utveckling och ny samma-SHA-verifiering.