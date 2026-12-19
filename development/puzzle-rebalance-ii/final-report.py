"""Generate human/independent handoffs only from verified reduction."""
from pathlib import Path
import json,sys
w,p=map(Path,sys.argv[1:]);s=Path(__file__).parent
n=json.loads((w/'evidence/final-index.json').read_text());m=json.loads((s/'fixtures/selected.json').read_text())
rev=(w/'SOURCE_COMMIT.txt').read_text().strip();sha=n['rom_sha256'];C=n['coda_pixel_comparison']
assert n['long_idle']['all']==5400000 and n['periodic_stress']['actual_patterns']==340
rows='\n'.join(f"| {i+1:02} | {r['budget']} | {n['native_glides'][i]} |" for i,r in enumerate(m))
(p/'BANKAR.sha256').write_text(''.join(f'{sha}  F6_BANK_{i}.bin\n' for i,sha in enumerate(n['banks'])))
(p/'SLUTRAPPORT.md').write_text(f'''# MELLANRUM: SKOGEN SOM LYSSNAR • Puzzle Rebalance II
**BUILD_PASS / DEVELOPER_EMULATOR_PASS i redovisad provdomän / HUMAN_PLAYTEST_PENDING / RELEASE_HOLD.**
 
- Exakt källcommit: `{rev}` (utvecklingsgren `romdev-xiii/puzzle-rebalance-ii`).
- ROM: `MELLANRUM_PUZZLE_REBALANCE_II_NTSC_F6.bin`, standard NTSC F6, exakt 16 384 byte. SHA-256 `{sha}`. Fyra 4 KiB-hashar i `BANKAR.sha256` (dela BIN sekventiellt i fyra delar om 4096 byte från offset 0). Tidigare kandidater och design-grenen orörda.
- Exakt fryst I återbyggd. Designpaketet identifierat med SHA-256, CRC och 124/124 manifestfiler. Toolchain SMOKE_PASS med originalskript, godkänd DASM och separat kvalificerad Stella-observatör. Två rena, byteidentiska DASM-byggen. 177 avsiktligt ändrade byte, 90 i bank 1 och 87 i bank 3; 1005 symboladresser identiska; övriga banker identiska. 15 kartor och 14 koder avlästa ur BIN.
- Ny kampanj: 15/15 fullständigt via verklig joystick i både Stella och Gopher2600. De exakta modellvägarna debiterar lika många glid i ROM:en. Alternativa lösningar och två kritiska motprov per rum. 9 907 fullständiga 262-radersbilder per emulator plus en partiell kallstart. Coda 1 200 bilder och titel igen. 14 lösenord inmatade kallt i båda emulatorerna.
- Samtliga 15 rum: korrekt omstart i samma rum och full budget efter 48 kollapsbilder, även med naturliga vinnande eller dödliga sista glid. Vanlig död bevarade kvarvarande budget. 4 glidvarningar (32/16/8/2) med varaktighet 32 synliga bildrutor vardera i de riktade proven. Samtliga 8 P2-event med verklig input. P2 + tom budget: 7 naturliga vittnen och 1 separat märkt diagnostisk RAM-injektion för rum 12; modell med 69 glid har inget controller-vittne som gör första exponeringen exakt på sista glidet i detta rum. Diagnostik påverkar inte romfilerna. Samtidigt tom budget prioriterar omedelbar kollaps framför olåst kort P2 i rum 06/08/10. I rum 11–15 syns hela den låsta P2-fasen före kollapsen; båda fallen följer den oförändrade prioriteringen.
- Idle: 15 obrutna native prov à 360 000 från kall verklig start, 5 400 000 neutrala bildrutor på denna ROM-SHA. 262 rader och de angivna RAM-invarianterna matchade; inga automatiska vinster. Separata PACHINKO-inspirerade **utvecklarprov**: 340 periodiska ord fördelade över 15 rum, {n['periodic_stress']['hardware']['frames']:,} verkliga Gopher-bilder, och {n['chaotic_stress']['actual_frames']:,} varierade Stella-bilder över 15 inputband (inkl. motsatta riktningar, återkommande död, temporärt håll och långa neutrala intervall). Periodiska prov är ändliga och inte en ny analys av alla upprepningar i alla rum. `wins_by_room` i råindexet visar de faktiska vinster som observerades i dessa avgränsade controllerfönster.
- F6: {n['gopher_campaign_hardware']['instructions']:,} instrumenterade instruktionsgränser i genomspelningen, samtliga observerade bankövergångar via rätt BIT-hotspot. Högsta observerade stack {n['gopher_campaign_hardware']['maximum_stack_bytes']} byte i kampanj och {n['periodic_stress']['hardware']['maximum_stack_bytes']} byte i periodisk stress. 128 byte oförändrad RAM-layout. Stack var inte instrumenterad i idle-fångsten; den gamla Stella-observatörens sentinel används inte som stackmätning.
- FRI SKOG: 4/4 miljöer och 3 138 faktiska jämförbara bilder, exakt PCM och 12 matchande bussfönster mot fryst I. Titel och bana 01: 196 jämförbara bilder, exakt PCM och 5 bussfönster. FIRE: 8 384 äkta nollade stereopar per jämförelseinteriör i tre riktade hållprover; skyddade fält och pixlar matchar. 7 Gopher RESET-prov (tre kampanj, fyra FRI). Fyra Gopher-prov med samtidigt hållen FIRE, SELECT och höger genom budgetkollaps, utan oavsiktlig progression eller utebliven återladdning.
- Katalogen använder riktiga emulatorbilder. Longplay: 9 908 bilder, 2:45, med autentiskt TIA-stereoljud. Separat facit; läs inte före ett blindtest.
 
## Godkänd svårighetstabell
 
| Rum | Glidbudget | Kortaste säkra modellväg, reproducerad i native |
|---:|---:|---:|
{rows}
 
Den tidigare analysens 14 policy/testuppsättningar och råresultat ligger i evidensen. Kandidatens validerade exakta kartor gör analysen användbar, men agentandelar är inte mänskliga vinstsannolikheter. Övergången rum 01→02 är en avsiktlig skärpning (3→13 kortaste glid). Följ även 04→05, återhämtningen rum 08, rum 11–12 och slutparet 14–15 i ett blindtest. Samma-rum-omstart tar bort backtrackingstraffet, inte själva pusselkravet. Ingen efterhandsbalansering har införts.
 
## Kvarstående risker
 
- **Coda:** oförändrad program- och grafikdata. Första 400 bildrutornas visuella utgångsläge är sista faktiskt spelade rumstillståndet; P1:s slutposition skiljer baseline ({C['old_initial_P1']}) och den nya körningen ({C['new_initial_P1']}). Senare avsnitt använder befintlig absolut vingfas; med en extra neutral titelframe matchar {C['phase_control'][1]}/800 senare bilder, med en ensam skillnad på övergångsbilden. Inga nya konstnärliga ingrepp för att tvinga byteidentisk coda.
- **Hårdvara och extrema tillstånd:** 262 i körda domäner är mätt, inte uttömmande bevis för varenda RIOT-cykel, alla fysiska enheter eller alla joysticksekvenser. Ingen ny stack/RAM-kartläggning kan utläsas från icke instrumenterade idle-spår. RetroN 77 och riktig NTSC-konsol är NOT_RUN.
- **Balans:** 15/15 native lösningar och modellanalys ersätter inte ägarens blinda speltest. Den första riktiga svårighetsökningen och tillgänglig tid för experiment kan upplevas annorlunda.
- **Status:** MAIN_REVIEWED, INDEPENDENT_VERIFICATION_PASS, PACHINKO_PASS, PHYSICAL_HARDWARE_PASS och mänskligt balansbeslut är NOT_RUN i denna leverans. Ingen oberoende specialistfas har startats. Ingen merge, release eller produktpromotion.
 
## Reproducerbarhet
 
`source/build.sh` kör det godkända DASM-binärprogrammet med absolut sökväg (Debian 2.20.14.1-2, SHA kontrolleras) i två rena kataloger. Native Stella-observatören SHA-256 82a500026eb13e0c8e5df989b7aaf4b3d252a9b0ccb1bb4b587aa597488d9f9c. Gopher2600 upstream 1b07252776ad92011bfcc3cb7a3fae524f5e1133; bygg `qualify-gopher.go` i modulroten med Go 1.26. Den medföljande C++-observatören för idle byggs med `c++ -O3 fast_native.cpp -ldl -o fast-native`. De råa controllerbanden använder formatet och knapparna i respektive medföljande test. Läs `evidence/final-index.json` för mål, automation, SHA-gränser, input- och mätresultat. Native-filer innehåller speldata och ska inte läsas i ett blindtest.
'''.replace('\n \n','\n\n'),encoding='utf-8')
(p/'SPELINSTRUKTIONER.md').write_text('''# Spela MELLANRUM
 
Välj vänster svårighetsreglage **B** för kampanj eller **A** för FRI SKOG innan du trycker FIRE på titeln. I kampanjmenyn: välj nytt spel eller ange det fyrsiffriga lösenordet. Joysticken anger glidriktning. Släpp riktningen mellan avsiktliga försök. Hållen FIRE tystar musiken och ljudet under spelet. Lär dig läsa Första Närvarons rörelse; den är inte den dödliga Bristningen. När glidbudgeten tar slut börjar du om i samma rum med full budget. Vanlig död förbrukar glidet och förnyar inte hela budgeten. Spelets regler i övrigt är oförändrade.
 
Håll facit stängt för blindtest. Lösenorden finns i separat `LOSENORD_SPOILERS.md`; anteckna den kod spelet visar om du vill fortsätta senare. Fysisk kompatibilitet på RetroN 77 är avsedd, inte verifierad i utvecklingsproven.
'''.replace('\n \n','\n\n'),encoding='utf-8')
(p/'LOSENORD_SPOILERS.md').write_text('# Lösenord för rum 02–15\n\n'+'\n'.join(f"- {i+1:02}: `{r['password']}`" for i,r in enumerate(m) if i)+'\n')
(p/'HANDOFF_VERIFICATION.md').write_text(f'''# Framtida oberoende VERIFICATION (NOT_RUN)
Verifiera en nedladdad BIN mot {sha} och bygg om exakt {rev}. Jämför igenkänning av alla 14 lösenord, 15 fria lösningsvägar och korrekt gliddebitering. Håll budget-, døds-, P2-, FIRE-, RESET-, titel-, FRI- och coda-prov separata och rapportera i Issue #87. Spela även kända visualiseringsvittnen för donorsten/ruptur/raster i rum 02–04. Godkänn inte utifrån utvecklarens assertioner ensam; kontrollera rådata oberoende. Fysisk provning och mänsklig acceptans ska märkas separat.
'''.replace('døds','döds'))
(p/'HANDOFF_PACHINKO.md').write_text(f'''# Framtida oberoende PACHINKO (NOT_RUN)
Lås test till SHA {sha}; kontrollera rumsomstarter, avsiktliga nåbara felkedjor och om byte av input vid fasgräns kan ge en modellavvikelse. Använd separata seeds och tapeloggar, kör längre än utvecklarens mönsterprov, och kontrollera ramar, TIAtiming, RIOT, bankval och stack. Verifiera särskilt rum 02, 10–12, 14–15, avsiktlig FIRE-silence och kombinationer med tom budget. Rapportera observationer och begränsningar; tidigare PACHINKO och denna utvecklingsrapport ger ingen oberoende PASS för kandidatens SHA.
''')
