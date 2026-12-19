# MELLANRUM: SKOGEN SOM LYSSNAR • Puzzle Rebalance II
**BUILD_PASS / DEVELOPER_EMULATOR_PASS i redovisad provdomän / HUMAN_PLAYTEST_PENDING / RELEASE_HOLD.**

- Exakt källcommit: `1e6fadc0a379f5c2f52b0c08e6b1d1b5d5ed9e81` (utvecklingsgren `romdev-xiii/puzzle-rebalance-ii`).
- ROM: `MELLANRUM_PUZZLE_REBALANCE_II_NTSC_F6.bin`, standard NTSC F6, exakt 16 384 byte. SHA-256 `d9f851101a209e43ee71cb5c898920d5eca860219b013eed75a95f787077c925`. Fyra 4 KiB-hashar i `BANKAR.sha256` (dela BIN sekventiellt i fyra delar om 4096 byte från offset 0). Tidigare kandidater och design-grenen orörda.
- Exakt fryst I återbyggd. Designpaketet identifierat med SHA-256, CRC och 124/124 manifestfiler. Toolchain SMOKE_PASS med originalskript, godkänd DASM och separat kvalificerad Stella-observatör. Två rena, byteidentiska DASM-byggen. 177 avsiktligt ändrade byte, 90 i bank 1 och 87 i bank 3; 1005 symboladresser identiska; övriga banker identiska. 15 kartor och 14 koder avlästa ur BIN.
- Ny kampanj: 15/15 fullständigt via verklig joystick i både Stella och Gopher2600. De exakta modellvägarna debiterar lika många glid i ROM:en. Alternativa lösningar och två kritiska motprov per rum. 9 907 fullständiga 262-radersbilder per emulator plus en partiell kallstart. Coda 1 200 bilder och titel igen. 14 lösenord inmatade kallt i båda emulatorerna.
- Samtliga 15 rum: korrekt omstart i samma rum och full budget efter 48 kollapsbilder, även med naturliga vinnande eller dödliga sista glid. Vanlig död bevarade kvarvarande budget. 4 glidvarningar (32/16/8/2) med varaktighet 32 synliga bildrutor vardera i de riktade proven. Samtliga 8 P2-event med verklig input. P2 + tom budget: 7 naturliga vittnen och 1 separat märkt diagnostisk RAM-injektion för rum 12; modell med 69 glid har inget controller-vittne som gör första exponeringen exakt på sista glidet i detta rum. Diagnostik påverkar inte romfilerna. Samtidigt tom budget prioriterar omedelbar kollaps framför olåst kort P2 i rum 06/08/10. I rum 11–15 syns hela den låsta P2-fasen före kollapsen; båda fallen följer den oförändrade prioriteringen.
- Idle: 15 obrutna native prov à 360 000 från kall verklig start, 5 400 000 neutrala bildrutor på denna ROM-SHA. 262 rader och de angivna RAM-invarianterna matchade; inga automatiska vinster. Separata PACHINKO-inspirerade **utvecklarprov**: 340 periodiska ord fördelade över 15 rum, 97,392 verkliga Gopher-bilder, och 89,507 varierade Stella-bilder över 15 inputband (inkl. motsatta riktningar, återkommande död, temporärt håll och långa neutrala intervall). Periodiska prov är ändliga och inte en ny analys av alla upprepningar i alla rum. `wins_by_room` i råindexet visar de faktiska vinster som observerades i dessa avgränsade controllerfönster.
- F6: 74,335,521 instrumenterade instruktionsgränser i genomspelningen, samtliga observerade bankövergångar via rätt BIT-hotspot. Högsta observerade stack 4 byte i kampanj och 4 byte i periodisk stress. 128 byte oförändrad RAM-layout. Stack var inte instrumenterad i idle-fångsten; den gamla Stella-observatörens sentinel används inte som stackmätning.
- FRI SKOG: 4/4 miljöer och 3 138 faktiska jämförbara bilder, exakt PCM och 12 matchande bussfönster mot fryst I. Titel och bana 01: 196 jämförbara bilder, exakt PCM och 5 bussfönster. FIRE: 8 384 äkta nollade stereopar per jämförelseinteriör i tre riktade hållprover; skyddade fält och pixlar matchar. 7 Gopher RESET-prov (tre kampanj, fyra FRI). Fyra Gopher-prov med samtidigt hållen FIRE, SELECT och höger genom budgetkollaps, utan oavsiktlig progression eller utebliven återladdning.
- Katalogen använder riktiga emulatorbilder. Longplay: 9 908 bilder, 2:45, med autentiskt TIA-stereoljud. Separat facit; läs inte före ett blindtest.

## Godkänd svårighetstabell

| Rum | Glidbudget | Kortaste säkra modellväg, reproducerad i native |
|---:|---:|---:|
| 01 | 40 | 3 |
| 02 | 54 | 13 |
| 03 | 54 | 14 |
| 04 | 57 | 15 |
| 05 | 54 | 14 |
| 06 | 50 | 14 |
| 07 | 44 | 16 |
| 08 | 40 | 15 |
| 09 | 65 | 15 |
| 10 | 50 | 16 |
| 11 | 54 | 21 |
| 12 | 69 | 17 |
| 13 | 57 | 21 |
| 14 | 62 | 22 |
| 15 | 82 | 24 |

Den tidigare analysens 14 policy/testuppsättningar och råresultat ligger i evidensen. Kandidatens validerade exakta kartor gör analysen användbar, men agentandelar är inte mänskliga vinstsannolikheter. Övergången rum 01→02 är en avsiktlig skärpning (3→13 kortaste glid). Följ även 04→05, återhämtningen rum 08, rum 11–12 och slutparet 14–15 i ett blindtest. Samma-rum-omstart tar bort backtrackingstraffet, inte själva pusselkravet. Ingen efterhandsbalansering har införts.

## Kvarstående risker

- **Coda:** oförändrad program- och grafikdata. Första 400 bildrutornas visuella utgångsläge är sista faktiskt spelade rumstillståndet; P1:s slutposition skiljer baseline (40) och den nya körningen (28). Senare avsnitt använder befintlig absolut vingfas; med en extra neutral titelframe matchar 799/800 senare bilder, med en ensam skillnad på övergångsbilden. Inga nya konstnärliga ingrepp för att tvinga byteidentisk coda.
- **Hårdvara och extrema tillstånd:** 262 i körda domäner är mätt, inte uttömmande bevis för varenda RIOT-cykel, alla fysiska enheter eller alla joysticksekvenser. Ingen ny stack/RAM-kartläggning kan utläsas från icke instrumenterade idle-spår. RetroN 77 och riktig NTSC-konsol är NOT_RUN.
- **Balans:** 15/15 native lösningar och modellanalys ersätter inte ägarens blinda speltest. Den första riktiga svårighetsökningen och tillgänglig tid för experiment kan upplevas annorlunda.
- **Status:** MAIN_REVIEWED, INDEPENDENT_VERIFICATION_PASS, PACHINKO_PASS, PHYSICAL_HARDWARE_PASS och mänskligt balansbeslut är NOT_RUN i denna leverans. Ingen oberoende specialistfas har startats. Ingen merge, release eller produktpromotion.

## Reproducerbarhet

`source/build.sh` kör det godkända DASM-binärprogrammet med absolut sökväg (Debian 2.20.14.1-2, SHA kontrolleras) i två rena kataloger. Native Stella-observatören SHA-256 82a500026eb13e0c8e5df989b7aaf4b3d252a9b0ccb1bb4b587aa597488d9f9c. Gopher2600 upstream 1b07252776ad92011bfcc3cb7a3fae524f5e1133; bygg `qualify-gopher.go` i modulroten med Go 1.26. Den medföljande C++-observatören för idle byggs med `c++ -O3 fast_native.cpp -ldl -o fast-native`. De råa controllerbanden använder formatet och knapparna i respektive medföljande test. Läs `evidence/final-index.json` för mål, automation, SHA-gränser, input- och mätresultat. Native-filer innehåller speldata och ska inte läsas i ett blindtest.
