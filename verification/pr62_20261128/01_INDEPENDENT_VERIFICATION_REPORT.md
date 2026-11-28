# MELLANRUM PR62 – oberoende verifiering, 2026-11-28

**Roll:** oberoende VERIFICATION. **Status:** `INDEPENDENT_VERIFICATION_INCONCLUSIVE`, med flera `PASS_BOUNDED`, två rena `BUILD_PASS` och inga bekräftade nya PR62-specifika releaseblockerande ROM-fel inom utfört scope. Inte en releaseattest.

Exakt PR62 Draft-HEAD: `c983df385fef2181b5bde09e92e34090b97bf520`, ROM `SHA256 4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, 16384 B NTSC F6, Git blob `333661a74384397cc9442a299fccc45b56ba21d6`. PR61 commit `cc549ee106be4fe1ec801eedeb00c677ec5c37e1`, ROM `ef23e846b6b5ed9ba120ffbced01670d1bd29cf7b8cb2d0dcce841820bb81bf8`. PR58 commit `c4ca55d6a2ed8e6dc6f7790b0e5ced998011e28a`, ROM `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. PR62 open/draft/unmerged vid LIVE-kontroll. Inga produktändringar.

## Sammanfattning

Två **egna rena DASM-rebuilds** `BUILD_C` och `BUILD_D` gav byteidentisk PR62-ROM mot Git/Drive/CI-referens. `BUILD_A/B` visar däremot ett bevarat *testharnessfel*: utvecklararkivets `SOURCE/POLISH` visade sig vara PR61-källan; dessa två första byggningar gav korrekt PR61-SHA och får INTE räknas som PR62-reproduktion.

**Huvudfrågan är inte löst till 6507-bussnivå:** 20 separata kalla Stella/libretro-processer med samma PR62 och identiska 1337-frame controllerinput gav 15/20 olika RAM-förlopp (första RAM-differens f179–530; 10/20 olika framebuffers). Allt som frontendens `input_state`-callback returnerade var samma värden under alla 20 körningar. Tio PR61-processer varierade också, vilket utesluter påståendet att symptomfamiljen föddes i PR62. Det bevisar **inte** att CPU:n verkligen läste samma SWCHA/INPT4-värden. Två native Gopher-processer med samma indata gav byteidentiska CPU-/RAM-samplingsloggar (28 kontrollerade TV-punkter, boot-partial 20 linjer ej felskattad). Ett separat Gopher-fönster med 14275 CPU-gränser på tre kompletta frames såg en `ReadInput` och en `ReadMovement` per frame. En återgiven Stella-fas 364 gav `moveWait` 2→0 respektive 2→1 trots identiska callbackvärden, vilket är förenligt med input- eller emuleringsfasförskjutning men **grundorsak ej slutligt bevisad**; observerad Stella-bussread vid första avvikelsen saknas.

**Spelbarhet och grafik:** en NY native Stella/libretro PR62-kampanj 18 714 callbacks, controllerstyrd från titel, 15/15 vunna rum, coda och tillbaka till titel, utan POKE. Egen full kampanj i Gopher `NOT_COMPLETED` efter timeout; INTE godkänd 15/15. En NY identisk full-bildsmetod på PR61/PR62 18714 frames vardera gav **509→4** stora (>10000 ändrade crop-RGB-pixlar) samma-rum-bakgrundspulser (PR61 I235/II272/III2; PR62 I0/II0/III4). Digital metric, inte CRT eller mänsklig konstacceptans.

**FRI:** 60 fristående kalla 240-frame-run (PR62, PR61, PR58; fyra startfaser×fem repetitioner per ROM). PR62 var inom varje fas deterministisk i de valda status-, pixel- och PCM-oraklen, PR61 hade en RAM/bild/PCM-undantagskörning i fas2. Fyra kontrollerade faspar PR62/PR61 hade strikt bitidentisk PCM och lika spelstatus/bild. Samma faspar PR62/PR58 avvek i PCM **22, 33334, 28390, 52128** av **250472 int16 per fas**, PRECIS samma skillnader fanns i PR61/PR58. Korta kontroller visar alltså att denna FRI-PCM-skillnad är **ärvd från PR61** snarare än nytillkommen i PR62. Den tidigare utvecklarens långfönster PR62/PR58 **11 681 972 eller 12 155 154 av 50 299 808 int16 FAIL** är dock inte upphävd. Fem nya kalla 12000-frame fas1 körningar per ROM är arkiverade; andra långfaser/omförsök drabbades av timeout, full lång-FRI-PCM-kausal attribution `INCONCLUSIVE`.

**CPU/raster/RAM/F6:** egen omkörning av en versionslåst kontextkänslig CFG från PR62 DASM-listning ger 2833 källtillstånd, 37 JSR-platser, max fyra samtidigt aktiva JSR/8 stackbytes **PASS_CONDITIONAL**. 118 spelvariabelbyte `$80..$F5`, avsedd stack `$F8..$FF`, reserv `$F6/$F7`. Den giltiga Stem13-normalvägen räknas till 75/76 CPU-cykler inklusive nästa WSYNC, **1 cykel marginal, PASS_CONDITIONAL**, inget allpath-bevis. Ny Gopher-diagnostik med **explicit POKE mode1/act2** såg FF90→FF93→FF96→FF99 en gång i verklig CPU-exekvering, en komplett 262-scanline frame och oförändrade reservbyte; detta är **FORCED_RAM_DIAGNOSTIC, inte naturlig bank1-verifiering**. PR62:s 11520 ursprungliga score-data-bytes i bank0–2 överensstämmer byte för byte med PR61 och PR58. Inga nya oberoende native fulla bank-/stackbusskampanjer har genomförts. Kontrollerad tidsökning i nya palette-/score-vägar, all-path deadline, faktiska inputbusreads på avvikande Stella-frame, mänsklig cold-play/lyssning och fysisk Atari: **INCONCLUSIVE/NOT_RUN**.

## Tekniska kontrakt och negativa kontroller

- Bytejämförd ROM och Git-blob, alla fyra PR62-bankhashar i `PROVENANCE/identities.json`.
- Två PR62 DASM-byggen PASS. Två fel källval PR61 `FAIL_HARNESS_CORRECTED` med loggar och hash, inte produktfel.
- Samma-ROM-kontroll 20 kalla Stella och 2 Gopher, även 8 utan ny input, 8 upprepad paced input.
- Gopher-klockfönster 3 fulla NTSC frames, 14275 CPU-positionsobservationer, inga synliga WSYNC-hopp i detta fönster.
- FRI korta faspar A/A och A/B + 12000-frames selektiva längre faser och dokumenterade avbrott.
- Fullständig Stella-kampanj, ingen påstådd ny fullständig Gopher-kampanj.
- Digital pulsprov PR61 vs PR62, inget estetiskt godkännande.

## Svar på MAIN V:s 20 frågor

1. **ROM-identitet:** JA, dubbel byteidentisk native PR62 DASM-rebuild; Drive- och Git-blob stämmer.
2. **I01 avvikelser reproducerade:** JA, samma typ av kallprocessorsknutna skillnader. Exakta utvecklar-f356/f797 är inte isolerade som en enda deterministisk felorsak; nya första f179–530.
3. **Första nya verkliga RAM-avvikelse:** f179 (i 20-run-setet); separat paced-run f364 `moveWait` 2→0 kontra 2→1.
4. **Samma CPU-input?** Frontend-callbackvärden identiska, den faktisk CPU-bussläsningen i divergerande Stella är **INCONCLUSIVE**.
5. **Rotorsak?** Stark input-/libretro-framefas-hypotes; inte slutligt bevisad. Ingen berättigad ROM-fixorder från detta ensamt.
6. **PR61?** JA, samma symptomfamilj i egna 10 kalla försök.
7. **PR62 deterministisk?** **NEJ inom testat Stella/libretro-controller-orakel**; däremot 2/2 Gopher-samplingsloggar identiska.
8. **FRI samma-ROM?** Fyra korta PR62-faser 5/5 vardera stabila; lång variation och annan fas kvarstår; exakt orsak INCONCLUSIVE.
9. **PCM mot PR58?** Kort A/B-diff identisk för PR61 och PR62; lång strict FAIL kvarstår, attribution av all lång avvikelse INCONCLUSIVE.
10. **Ny score/palette timingrisk?** Tidigare verkliga +15/18 CPU-cykler, källväg och minskade pulser bekräftade; global deadline INCONCLUSIVE.
11. **Stack/RAM/F6?** PASS_CONDITIONAL source-valid stack4, bankdiagnostik PASS_BOUNDED forced-only; full all-path INCONCLUSIVE.
12. **15 rum?** Stella 15/15 PASS_BOUNDED; ny Gopher 15/15 NOT_COMPLETED, utvecklarens historiska Gopher 15/15 separat.
13. **Grafik?** 509→4 digital pulsreduktion reproducerad. Alla naturliga markörer och U3 ej omtestade uttömmande i denna körning.
14. **Nya bekräftade produktfel?** Inga attribuerade PR62-specifika; ett faktiskt reproducerbarhetsproblem finns i mätkedjan.
15. **Misstankar avskrivna?** Inte tillåtet avskriva ROM-bugg definitivt; däremot symptom är ej exklusivt PR62 och PR62→PR61 kort FRI PCM saknar skillnad.
16. **ROM DEVELOPMENT-åtgärd?** Ingen produktpatch utan isolerat fel. Rekommenderad vidare testinstrumentering av input-cykelfas före kodändring.
17. **PACHINKO?** Prov på verklig SWCHA/INPT4 vid f179–530, random/pace, bank/cycle-window, naturlig markör and Presence/feedback, long FRI same-ROM.
18. **PFREPAIR?** NOT_RUN oberoende; endast utvecklarens separata experiment. Ingen integration rekommenderad.
19. **Återstår:** native Gopher full game independent, Stella actual CPU bus in divergence, all-path TIA/RIOT timing, lång fas-bunden PCM attribution, fysisk/human test, samtliga grafiska original och före/efter verkliga artefakter i viktiga rum.
20. **PR62 som fortsatt utvecklingsbas?** Rimlig **kandidat för jämförande manuell testning**, tekniskt inte kvalificerad som verifierad release/final baseline. Beslut hos MAIN V/användaren efter input-RCA-riskbeslut.

## Slutdisposition

**`INDEPENDENT_VERIFICATION_INCONCLUSIVE`** för helhetsfrågan eftersom I-01/FRI inputreproducerbarhet och CPU-read-rotorsak är olösta; **`BUILD_PASS`**, **`CAMPAIGN_STELLA_PASS_BOUNDED`**, **`PALETTE_PULSE_PASS_BOUNDED`**, **`STACK_AND_STEM_PASS_CONDITIONAL`**. Ingen ny PR62-specifik releaseblockerare verifierad, ingen produktpatch. Rekommendera att MAIN V väljer riskstyrd, tidsbegränsad input-CPU-buss-attribution som nästa enda tekniska gate före nya gameplayändringar eller större verifieringskampanjer. De tidigare RC1/LAB-resultaten hör till andra SHA:er och kan inte kopieras in som PR62-PASS. Inga merge, tagg, ROM-fixar eller release.