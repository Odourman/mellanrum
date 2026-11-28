# MELLANRUM: SKOGEN SOM LYSSNAR — PR65, FINAL POLISH III-B

**Roll:** Oberoende VERIFICATION | **Datum:** 2026-11-28 | **Slutstatus:** `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS`.

**Exakt testobjekt:** PR65 HEAD `06f705d98a8411178816fa2c9c80e8d23a7cff64`, 16 384 byte NTSC F6, ROM SHA-256 `59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498`. Referenser: PR62 `4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, PR64 `2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7`, PR58 `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. Alla identiteter bibehålls separat. PR65 var Draft/open/unmerged vid intaget.

**Evidensregel:** Bara nya verkligt utförda kommandon/loggar räknas som nya oberoende prov. Utvecklarens egna körningar är historisk referens och inte automatiskt PASS. Test-only apparater och emulatorer ändrar inte produkten. Diagnostik utan naturlig controller märks separat. Alla bilder här är autentiska emulatorkällor och inga renderade konceptbilder. Fysisk konsol, RetroN77 och mänsklig bedömning NOT_RUN.

## Vad har körts självständigt?

Två separata rena DASM-byggen och kontroll av original/CI. Fyra nya fulla stock Stella-kampanjprocesser (PR62, PR64, PR65 samt upprepad PR65). Nya fullständiga 15/15 Gopher CPU-exekveringar på exakt PR65, med 18 713 fullständiga 262-linjesobservationer. Nya Stella rå-WAV för PR62/65 × fyra FRI-faser samt separat fas2 PR58, upprepade per-frame Stella C-profiler för fas2/fas3. Nya Gopher TRACE STRICT CPU/TIA-ljudspår i FRI-start på PR62/64/65 samt kontroller med/utan FIRE 33–34. Autentisk 640×456 video, 18 713 kodade bildrutor med giltigt AAC-ljud från rå TIA, från en separat äkta 18 714-callback Stella genomspelning. En ny 12 000-callback sammanhängande idle efter naturlig rumsstart. Exakt maskfil och originalkommandon finns i arkivet.

### Delstatus

| Område | Resultat | Var finns beviset? |
|---|---|---|
| Exakt byggning, 2× native, CI/Drive/GitHub | PASS | BUILD, PROVENANCE |
| 248 oavsiktliga PR64-bildregressioner återställda | PASS_BOUNDED | ANALYSIS/MACHINE_RESULTS.json, EVIDENCE/STELLA_CAMPAIGN |
| 737 avsiktliga flygbildskillnader kvar | PASS_BOUNDED | samma hela 18 714-frame-inputprofil |
| Fyra FRI-långprofiler, strikt PCM mot PR62 | **FAIL fas3**, PASS_BOUNDED fas0–2 | EVIDENCE/FRI_AUDIO_WAV och EVIDENCE/TIA_AUDIO_BUS |
| FRI 7 × -15 colorclock på naturlig FIRE | FAIL för ovillkorlig timingparitet | EVIDENCE/TIA_AUDIO_BUS |
| Effekt vid FIRE borttagen f33/f34 | 550/550 equal, PASS_BOUNDED | EVIDENCE/NEGATIVE_CONTROL |
| Ärvd äldre PR58-FRI-diff förklarad | INCONCLUSIVE | FRI audio, fas2 stock visar differens |
| Kampanjens PCM mot PR62: 3 320 batchhash-diff | INCONCLUSIVE, ej bildskillnad | EVIDENCE/STELLA_CAMPAIGN |
| PR65 15 rum Stella och Gopher | PASS_BOUNDED | EVIDENCE/STELLA_CAMPAIGN, EVIDENCE/GOPHER_FULL |
| 12 000 room15 idle / inga gratisvinster | PASS_BOUNDED | EVIDENCE/IDLE |
| Skyddade original, 130 skuggläsningar | PASS_BOUNDED | ANALYSIS/shadow_130_original_rom_bytes.json |
| 11 520 original-scorebyte mot PR58/PR62 | PASS | ANALYSIS/score_11520_direct_rom_bytes.json |
| Totala RAM-livslängder / stack/F6 / all-path TIA | INCONCLUSIVE | 06/07 rapport |
| PACHINKO 3,24M idle + 1M stress | NOT_RUN – annan specialists mandat | 11 handoff |
| Mänsklig coldplay, Atari2600/RetroN77, ljudlyssning | NOT_RUN | 12 grindmatris |

### De två prioriterade regressionerna

**Grafik:** PR64:s 248 icke-split-relaterade bildskillnader är borta. ROM:s 130 giltiga läspositioner vid ShadowCrownOr (33), ShadowCrownAnd (33), ShadowStemOr (32), ShadowStemAnd (32) har identiska byte med PR62 på respektive versionens effektiva ROM-adress och ingen går över sidgräns inom definierad indexdomän. Skuggdata avsiktligt överlappar: 130 är observerbara läspositioner, **inte** 130 olika byte. Full native TIA/beam-witness för varje rumsvariation NOT_RUN.

**FRI ljud:** den fasta utvecklar-Fast-capture-genomgången rapporterar identisk PR65/PR62 under fyra profiler, men den nya oinstrumenterade stock capturepipen mot samma SHA ger f3 skillnad. Den nya råa WAV-filen har exakt lika total längd och sample-rate, så detta är inte bara ändrade WAV-metadata. PR65/PR62 samma-ROM-repeats ger identiska f3 framehashar i C-harness. Gopher-bus-tidsskillnaden på f34 under det naturliga FIRE-prefixet finns på PR65 och PR64, inte PR62; sju registervärden lika men fem CPU tidigare, och forceras inte av RAM POKE. Om FIRE vid f33/34 utelämnas försvinner samtliga 7 skillnader i det avgränsade 85-frame-spåret. Det isolerar FIRE-vägen som nödvändig utlösare, **inte** fullständig sourceline-orienterad rotorsaksbevisning eller subjektiv hörbarhet. Se 05.

### Kampanjens PCM

Ny C `native_replay` har exakt 3 320 olika PCM-batchhashar i PR65 vs PR62 och också 3 320 i PR64 vs PR62; PR65 vs PR64 har **noll** sådana skillnader i denna kampanjinput. Ny PR65-A/A2 byteidentisk. Dessa är inte samma mätpipeline som utvecklarens tidigare 1 965 diffar och inte automatiskt samma orsak som FRI:s FIRE-registrering. Ej konverterade till jämförbart rått kampanj-PCM-förlopp eller kausalt isolerade: `INCONCLUSIVE`.

### Inputkvalificering

Den tidigare PR62-studien fann byte-/callback-determinismproblem i stock Stella/libretro; TEST TOOL LAB:s explicita frame-latched FAST/TRACE är därför inte generell hårdvaruauktoritet. Här kvalificerades nya stock-profiler genom separat PR65-A/A2, naturlig source-guided controller, riktig ljudcallback och samma-ROM f3 repeat samt Gopher-TRACE när ljudmismatch upptäcktes. Den kvalificeringen gäller **de körda profilerna**, inte att all Stella-/Gopher-inputsampling överallt är deterministisk.

### Vad betyder resultatet?

Ett verkligt återställt grafiskt problem kan samexistera med en verkligt uppmätt kvarvarande ljudtimingändring. Därför väljs övergripande `PR65_INDEPENDENT_VERIFICATION_PARTIAL_WITH_OPEN_BLOCKERS` i stället för generell PASS eller allmän ROM-FAIL. Den **specifika strikta ljudparitetsgrinden** faller i den ursprungliga profilerade stock-miljön. Release, fysisk konsol och mänskliga godkännanden är helt separata grindar.