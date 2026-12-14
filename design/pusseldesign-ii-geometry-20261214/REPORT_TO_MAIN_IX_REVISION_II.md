# MAIN IX – PUSSELDESIGN II / GEOMETRY & DIFFICULTY OPTIMIZATION

2026-12-14 | MELLANRUM: SKOGEN SOM LYSSNAR | DESIGN_READY_FOR_HUMAN_REVIEW / SOURCE_ONLY

## 1. Slutsats och gräns

Rekommenderar den fullständiga kampanjen i geometry_maps.json: åtta kartgeometrier ändras mot Revision I, sju behålls. 01 och 15B exakt lika i alla tre varianter. Inga sten- eller Bristningsflyttar antas. Inga nya regler, maskmallar, kod, bankväxlingar eller RAM. A1C FIRE används i alla tre jämförelser; optional FIRE-removal separat beslut. Inte godkänd canon, inte native build, inte mänsklig acceptans. Ingen ROM genererad eller modifierad, inget emulatorförsök, ingen merge/release.

## 2. Versionslås och auktoritet

Bindande order: https://github.com/Odourman/mellanrum/blob/ccee51d573c226a5f70c420f7a8d672d7e6701bd/docs/MAIN_IX_PUSSELDESIGN_II_GEOMETRY_DIFFICULTY_ORDER_2026-12-14.md ; Issue87 https://github.com/Odourman/mellanrum/issues/87#issuecomment-7712426531 ; slutförandeorder https://github.com/Odourman/mellanrum/issues/87#issuecomment-7712760673 . Live AGENTS, DECISIONS, CURRENT_PROJECT_STATE, SOURCE_REGISTRY och tekniska källor kontrollerade i föregående intag; ny order, PR och ROM-identifiering kontrollerade inför final. PR82 draft/unmerged exakt 2a4807612b193496eb534669199ce20634f63d70. A1C source 37d611642f0f6aff39724f3028f91d7220c7ca31, 16384B NTSC F6, ROM SHA256 74a2f4a2cfee616debcfbe57ecb72aea5944d0a249cf9c3e26c0d89885de7390, Git blob 3230d085ecc6e3ae233132d20be43e02dd7d1b3e. Drive https://drive.google.com/file/d/1yMkU4To9xSckcR5GMcc8S3WzCqxfyVxB/view ; GitHub candidate source https://github.com/Odourman/mellanrum/tree/37d611642f0f6aff39724f3028f91d7220c7ca31/experiments/health_xiv_a_seam01_20261214/candidate . Revision I frozen commit 5535bb53e33de4d79126528b6a844bce28932931; Drive https://drive.google.com/file/d/1Pp7uwARBshUL4vymyIP-6-FvlhHIiZbX/view ; ZIP SHA256 a5855b5af899c7355997d5c7859e4c1a2630fdff5e89f8455871964888904ad2. Reproducerad ZIP CRC och identisk baseline/proposal/presence/first_metrics, 94220 exakt lika grafkanter (inkl prefix, distans, ray, händelsefält). XV-B https://github.com/Odourman/mellanrum/blob/0dc138c6466cdc7e9dd95ef2d1abb2d1b49d0bc9/reports/health_xv_b_bank2_20261214/RESOURCE_LEDGER.json . Källhierarki: användarorder/approved source över statusregister.

## 3. Begränsad sökning och metod

422 distinkta kartgeometrier i 13 icke-skyddade rum, 1338 giltiga startfall, 47 ogiltiga startfall; deterministiska seed 20261214+i, index 1..13, enkel toggle, begränsade 6 eller16 tvåcellsflyttar, 3 vardera stone/hazard för diagnostik och korrelerade starter. 562 dead-state avslag, 414 längd, 81 återhämtning, 37 öppning, 5 event; 214 klarade quick screen, 25 ytterligare diagnostiska icke-kompatibilitetsval; full analys av max16 per rum, 7 P1-borttagningsavslag, 173 kvalificerade shortlistposter. Diagnostiska stone/hazard-flyttar är inte kvalificerade för native; inga ingår. Sökning avgränsar bort första/sista rad, stone/hazard-rad och skyddad alternate-skillnad. 08: separat startscreen över 8 redan screenade geometrier, 2651 poser, 0 klarade kombinationskravet tre säkra öppningar, L8–10, min 2 stopp och 1 avledning utan fatal öppning. Ingen global optimering; inga estetiska eller mänskliga svårighetsbevis från heuristik.

Sökfilter: framåt BFS från exakt start, omvänd BFS från alla vinster över enbart safe kanter. Terminal när ugglan LANDAR på sten. Blockerad/idle är no-op. Bristning träffas vid första inträde, även passage, före patrull. P1 kan skärma den, går exakt ett steg efter säker glidning med clockwise fallback och ugglan som blockerare. Deflektion jämför patrull med och utan ugglan. All-path min med 0/1 Dijkstra, före-vinst deflection exkluderar slutdrag. Optimala ruttantal räknas dynamiskt över avtagande distans; representativt tie-break ESWN. Pendelretur betyder återgång till owl-position två drag tidigare utan deflektion, inte nödvändigtvis samma P1-pose eller meningslöst drag. Även eventgraf (pose,counter,latch) med fatal reset och frivillig FIRE för framåtnåbarhet men uteslutna i reverse recovery. Alla tillstånd har ändlig säker lösning; eventtrösklar oförändrade. Inga väntesteg används för logisk vinst.

## 4. Kampanjjämförelse

| Mått | A1C | Revision I | Revision II |
|---|---:|---:|---:|
| Kortaste kampanj | 133 | 133 | 135 |
| Säkra poser inkl terminal | 11786 | 11769 | 11748 |
| Eventtillstånd | 13044 | 13035 | 12624 |
| Säkra öppningar | 35 | 45 | 44 |
| Fatala öppningar | 3 | 2 | 2 |
| Pendelreturer | 11 | 3 | 3 |
| Min konstruktiva stopp | 18 | 20 | 21 |
| Min avledningar | 11 | 12 | 12 |
| Flera säkra val på referensväg | 121 | 126 | 128 |
| Endast ett optimalt val på referensväg | 108 | 113 | 107 |
| Värsta återhämtning | 27 | 27 | 27 |
| Genomsnitt av rumens medelåterhämtning | 10.37 | 10.35 | 9.74 |
| Säkra återvändsgränder | 0 | 0 | 0 |
| Event bypass | 0 | 0 | 0 |
| Lösbara utan P1 | 0 | 0 | 0 |

Varje akt: A1C/I 18/45/70; II 18/46/71. Förbättring är inte monotont fler öppningar eller längre väg. Geometri II har 44 mot 45 öppningar, färre entydigt optimala beslut (107 mot113) och fler ickeoptimala/optimala rutter. 02 har fortfarande max24 och 15B max27, så nybörjarrisken kvarstår. 13:s medel ökar något och Bristningens shortest-path penalty minskar 8→4. Detta är medvetna avvägningar, inte objektivt överlägsna alla mått.

| Rum | L A1C/I/II | Medel I→II | Max I→II | Optimala vägar I→II | Val |
|---|---|---|---|---|---|
|01|1/1/1|0.50→0.50|1→1|1→1|behåll|
|02|2/2/2|15.63→12.97|26→24|1→1|ändra|
|03|4/4/4|7.58→7.58|14→14|4→4|behåll|
|04|5/5/5|11.23→10.22|24→23|1→1|ändra|
|05|6/6/6|9.95→8.99|22→18|1→1|ändra|
|06|7/7/7|14.29→13.73|23→22|1→1|ändra|
|07B|8/8/8|8.22→8.22|17→17|2→2|behåll|
|08|9/9/9|5.57→5.57|13→13|21→21|behåll|
|09|10/10/10|12.72→9.75|24→16|2→6|ändra|
|10B|11/11/12|11.89→11.53|23→19|2→28|ändra|
|11B|12/12/12|9.55→9.55|17→17|8→8|behåll|
|12|13/13/13|9.15→9.15|19→19|3→3|behåll|
|13|14/14/15|11.62→11.93|24→24|12→54|ändra|
|14B|15/15/15|12.40→11.52|25→25|28→32|ändra|
|15B|16/16/16|14.89→14.89|27→27|3→3|behåll|

## 5. Rumsbeslut och artistisk variation

Rumskort, exakt kartdata och representativa bortval finns i ROOM_SHEETS.md, search_results.json och geometry_maps.json. Barrträd flyttas/tas bort/läggs till endast där logiskt motiverat; trädsilhuett, uggla, sten, Närvaro, mörker och händelseschema skyddas. Akt I introducerar, akt II kräver indirekt kausalitet, akt III ger längre rumsliga beroenden och flera jämförbara lösningar; inget nytt konstmotiv.

**01:** Skyddad introduktion. En enda avsiktlig säker glidning; ingen geometrisökning.

**02:** Flytta träd 25→30; behåll tvådragsintroduktion. Kortare långsvans vid felval; P1-stopp fortfarande nödvändigt. Kandidat 0 gav L3 och två stopp men sämre medelåterhämtning 13,85; väljer tillgänglighet.

**03:** Behåll fyra likvärdiga optimala vägar och tre öppningar. Kandidat 0 minskar medel 7,58→7,01 men ingen tydlig strukturell vinst; skydda redan bra undervisningsrum.

**04:** Ta bort träd 18; behåll två obligatoriska P1-stopp. Kandidat 1 hade något bättre medel men endast ett nödvändigt stopp. Öppnar en återhämtningskorridor utan att förenkla huvudvägen.

**05:** Ta bort träd 39; sänker värsta återhämtning 22→18, fyra säkra öppningar och samma sexstegskedja. Mer tolerant kantväg.

**06:** Lägg träd 21; höjer all-path-min P1-stopp 1→2, två avledningar kvar. Alla fyra öppningar leder till vinst på 7–13 drag, i stället för långa sidovägar. Alternativ med ett stopp förkastas.

**07B:** Behåll. Kandidat 0 ökar L8→10 och medel 8,22→9,24 utan bättre minsta kausala krav. Befintliga två optimala vägar räcker.

**08:** Behåll Revision I. 21 optimala lösningar, max13, två nödvändiga stopp och en avledning. Kandidat 1 öppnar fyra riktningar men förlorar krav på avledning och ett stopp. Riktad refine08: 8 redan screenade geometrier, 2651 poser, 0 uppfyllde kombinationsfiltret. Två säkra öppningar är inte i sig ett fel.

**09:** Flytta träd 30→8; största förbättring av återhämtning, max24→16, 2→6 optimala rutter, fyra öppningar varav två optimala. Samma L10. Detta ger alternativ utan tom extra rörelse.

**10B:** Lägg träd 23 och ändra start. L11→12, 2→28 optimala rutter, max23→19, noll pendelreturer på referensvägen. Två i stället för tre öppningar är en medveten kompromiss. Kandidat 0 behöll L11 men hade sämre medel än vald.

**11B:** Behåll. Kandidat 0 kortare medel 8,50 men bara ett obligatoriskt P1-stopp mot två i Revision I; skydda det mer kausala rummet.

**12:** Behåll. Kandidat 0 minskar medel 9,15→9,07, ingen tillräcklig strukturell förbättring; behåll fjärde-settle-event och terräng.

**13:** Lägg träd 14 och flytta P1/heading. 12→54 optimala rutter, alla fyra öppningar kostar 15–17 drag; två obligatoriska stopp och avledning kvar. Medel försämras 11,62→11,93, och Bristningens kortaste-väg-effekt 8→4; avvägning till förmån för fler verkliga alternativa vägar. Kandidat 1 gav L16 och bara två öppningar.

**14B:** Lägg träd 26; tre optimala öppningar, 28→32 optimala vägar, medel12,40→11,52, L15 kvar. Kandidat 0 L14/medel11,32; behåller stegring till finalen. Alternatmasken för träd 26 uppdateras samtidigt.

**15B:** Skyddad exakt final. Ingen sökning. Två pendelreturer kvar för bevarad avslutning.

## 6. Matematiska och negativa kontrollbevis

141212 riktade utfall (47144/47076/46992), 140248 icke-terminala frame-edge prov (46828/46760/46660), 38703 eventförstärkta tillstånd, 192310 eventkommandon inklusive FIRE (64825/64780/62705). 1 620 000 idleframes (36000 per rum/variant), 401 borttagna kritiska drag, 360 rumsvinster från samtliga suffixer, 42 lösenord, 315 kodvisningar, 45 codor, 12 FIRE/RESET-fall och 3 ogiltiga koder. Python/JS-logik jämförd för samtliga riktade utfall. Eventtest med riktad state injection och frametick, inte native spelkontroll. Full graf, återhämtningsprefix, distans, path, fatal contact, witness och recovery histogram finns i JSON/gzip. Node v22.16.0, Python 3.13.5.

| Negativt/kausalt bevis (riktade kanter) | A1C | I | II |
|---|---:|---:|---:|
| passage | 719 | 718 | 631 |
| landing | 345 | 349 | 320 |
| stone_pass | 1644 | 1641 | 1695 |
| shield | 18 | 18 | 15 |
| P1_stop | 2045 | 2051 | 2036 |
| deflect | 1218 | 1221 | 1226 |

Hazard-borttagning ger kortare lösning endast i 13 för I (14→6) och II (15→11), inte övriga rum. Det är inte ett bevis att faran är irrelevant: fatala utfall 951 i II, både landning och passage, samt 15 skärmningskanter; däremot är faran i de flesta rum en säkerhetsrestriktion och inte nödvändig för kortaste vägen. P1-borttagning gör alla 15 rum olösbara i alla varianter. Gamla händelser 06 deflect18/tail12; 08 tredje settle24/tail14; 10B deflect30/tail16; 11B deflect36 lock; 12 fjärde settle24 lock; 13/14B/15B deflect42/48/36 lock. Death36, reveal30 och coda1200 kvar i modellen. Eventgrafer kollapsar ändliga presentationstider; inga påståenden om native timing.

## 7. Exakt terräng- och resurskompatibilitet

Vald design låser MapStone/HazardCell, stone/hazard-rader, första/sista rad och alla befintliga specialfragment. Read-only kontroll av A1C bytes och tabeller från logic.inc, terrain_g.inc, locked_maps.json, art_g.json, bank3.inc, rupture.inc, prep.inc, main.asm, r3.sym enligt tidigare intag. 8×6 celler, 4 par per rad: normal/reverse/normal/reverse. 16 maskmallar om 30B + 2B padding i F300/F400 (bank3); 512B totalt, ingen ändring. Normal tree-first+stone-second saknar generell mall; normal F3E0 är fragment, inte kombinationsmask. Reverse F4E0 stöder tree-first+stone-second; OR-test för befintliga kombinationer. Kandidat som ändrar sten, farorad eller kräver ny specialmask avvisas från rekommendation; diagnostisk modelltest är inte samma som maskkvalificering.

360 normalpar/720 celler jämförda på exakta masknibbles, 720 occupancy-celler, 72 unseen-alternate par (13,14B,15B); skyddad skillnad kvar exakt, två ändringar i alternate tabell för 13/14B matchar motsvarande normalpar. 180 rupture phase/position checks (15×[8 active+4 protected]), 16 maskmallar och 27 page-bound checks; inga ROM- eller rendererinstruktioner ändras. HazardX =20+16×x och HazardRows=y oförändrat, selector 0/1/2 samt stone-kernel/address/gray mode kvar. Visual_oracle.json anger exakta maskbytes, normal/alternate low address, rupture-motion, selector och border mask för alla rum. protected_tables.json kompletterar oförändrade värden och fysiska adresser. Specialfragment bibehålls, native RGB/compositing/animation timing återstår.

| Tabell | Bank | Start | Längd gammal/ny |
|---|---:|---|---:|
|PFLeft1Lo|3|F500|114/114|
|PFLeft2Lo|3|F572|114/114|
|PFRight1Lo|3|F600|114/114|
|PFRight2Lo|3|F672|114/114|
|MapOwl|1|F546|15/15|
|MapShade|1|F555|15/15|
|MapDir|1|F564|15/15|
|MapStone|1|F573|15/15|
|MapOcc|1|F582|15/15|
|Occ|1|F591|90/90|
|HazardCell|1|F4E8|15/15|

36 befintliga bytes ändras jämfört med A1C: bank1 24 (15 startvärden + 9 occupancybytes), bank3 12 (10 normal/2 alternate). Exakt allowlist i byte_allowlist.csv, varje gammalt värde och fysisk adress verifierat mot fryst ROM; tabellernas diff matchar allowlist exakt. Ingen patchfil eller modifierad ROM skapad.

| Bank | Kvalificerad reserv | Planerad ny kostnad | Kvar |
|---|---:|---:|---:|
|0|331 skyddad|0|331|
|1|339 (max256, håll83)|0|339|
|2|13 disjunkt +815 FC64–FF92 (max751, håll64)|0|828|
|3|4 hold|0|4|

16 384B oförändrad föreslagen ROM-storlek. 1502B reserv inte utbytbar. Bank2 595B om page aligned FD00, 533 music padding exkluderad. Ny permanent RAM0, nya bankväxlingar/gateways0, nya VBLANK/top/visible/overscan-instruktioner0, ny alignment0. Dataändringar kan ändra vilken befintlig väg som exekveras, och därmed faktisk timing; ingen uppmätt ny cykeldifferens. Post-INTIM baseline 16/34/29, framtida mål >=16/34/21, overscan +8 max som planeringsgräns. Ingen allokering.

## 8. HTML och verkliga modelltester

Tre kampanjer, samma A1C FIRE i alla, 15 rum, 14 lösenord, keyboard/touch, titel/kod/coda, debug spoiler opt-in. Exakt levererad HTML SHA256 7867b54851eba85e7a868e309eac9b564598e3d1f0b6a6a43de8afe4d22483f4. Chromium 144.0.7559.96; switch/keyboard/pointer/lösenord 9271/reveal1908/aktiv FIRE-återställning efter ett faktiskt drag/debug i alla tre, noll externa requests, noll JS-fel. file:// blockerades av miljöpolicy; identisk HTML testad via set_content. Ingen autentisk TIA-musik, modell av presentation/coda, schematisk grafik, ingen separat FRI-mode i HTML (native FRI ej ändrat). Spela offline genom att öppna nedladdad fil, inte via GitHub textförhandsvisning. Ingen mänsklig blindtest.

## 9. Granskningsprotokoll och senare separat native grind

Blindtest utan debug, variera kampanjordning (inlärningseffekt), logga första lösning, antal säkra drag/omstarter/fatal, återhämtning, förståelse av P1, hur många avledningar spelaren avsiktligt åstadkommer och upplevd repetition. Jämför särskilt 02,08,09,10B,13,14B. Ägaren väljer kartor och eventuell FIRE-ändring separat. Vid uttrycklig senare ROM-order: native DASM med aktuell godkänd gemensam toolchain, faktisk SMOKE_PASS, 16384-byte exakt och byteallowlist; ny map-derived PF/occupancy/alt/hazard pixel-oracle mot alla normal-/reverse-/special-/rupture phases, skydda A1C SEAM01/02/03, Bristning C, UP-Ccompact, DYAD11 960 tuples, title/FRI/coda och audio. Testa verkliga 15/15 rum och 14 koder, alla nya startvägar och kritiska motprov, 15 långa idle, alla händelser, fatal/landing/pass/shield, 262/76, stack/RAM/bank, worst-case INTIM. Matcha samma semantiska pose, musikfas, event och bildrutor, inte gammal video okritiskt. Ny separat PUSSEL LOGIK, Verification och Pachinko får inte startas automatiskt. Native/human/physical NOT_RUN; historiska 69/1184 NOT_RUN; full Stella all-TIA/exhaustive dummy bus INCONCLUSIVE.

## 10. Evidens och stopp

Samtliga rågrafer, sökverktyg, kandidatdata, modelltester, browserloggar, karta, prototyp och resursunderlag finns i ZIP; manifest sha256 kontrolleras. Ingen ytterligare forskningskampanj. SOURCE_ONLY / DESIGN_READY_FOR_HUMAN_REVIEW, rekommendation ej owner acceptance.

