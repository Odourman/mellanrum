# MELLANRUM: SKOGEN SOM LYSSNAR — FINAL INDEPENDENT CROSSCHECK

**VERIFICATION → MAIN VIII | 2026-12-13 | SEPARATE_INDEPENDENT_VERIFICATION_PASS_BOUNDED**

## Beslut och avgränsning

Separat granskningskonversation, utan utvecklarroll i PR82. Rekommenderar MAIN VIII att stänga den separata tekniska VERIFICATION-grinden för exakt fryst ROM och därefter begära separat ägarauktorisation för PACHINKO. Detta är inte releasegodkännande. Ingen produktkod, ROM, skyddad kandidat, merge, cutover eller release ändrad eller aktiverad. Ingen produktbugg reproducerad i de kvalificerade körningarna. En ny Gopher GUI-bildkedja underkänns; dess resultat får inte förväxlas med produktfel eller godkänd full genomspelning. Se avvikelseavsnittet.

## 1. Källauktoritet och identitet

- Arbetsorder: https://github.com/Odourman/mellanrum/blob/c541e81263cf41983c4ef84b350adf535e793d52/docs/MAIN_VIII_SEPARATE_VERIFICATION_FINAL_CROSSCHECK_ORDER_2026-12-13.md
- MAIN intake: https://github.com/Odourman/mellanrum/blob/79b8ed4f77f51dd7a045fc93b5b0937a33a1eaba/docs/MAIN_VIII_RD_XII_TAKEOVER_AND_VERIFICATION_INTAKE_2026-12-13.md
- Live AGENTS, DECISIONS, CURRENT_PROJECT_STATE och SOURCE_REGISTRY lästa; senaste tillstånd: separat gate öppen före detta uppdrag. Ägarbeslut A: https://github.com/Odourman/mellanrum/blob/3ae732dcfde8ac6cf9686f15fc8593fb1a275a0f/docs/DECISIONS.md. Närvarons visuella sammansmältning med Bristningen accepterad; FRI SKOG ingen aktiv menyingång; ingen återinförd äldre design.
- PR82 https://github.com/Odourman/mellanrum/pull/82 — live HEAD `2a4807612b193496eb534669199ce20634f63d70`, draft/open/unmerged.
- ROM: `82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe`, 16384 byte, NTSC standard F6, Git blob `d6f5b554e4a181f9ddef8cb12cd65e621d1e7224`.
- CI: https://github.com/Odourman/mellanrum/actions/runs/49154281470 ; artifact 16692807219; source `601669c55f2293cfe6a2f33aba7720d787d0897b`; ZIP `423655c26b3a8779bea8982e65cd12b5c752bd1f1cc250fe94a8ac66363f1750`. Båda CI-jobben lyckades, build och statisk kontroll, inte native gameplay. Direkt nedladdad artefakt, CRC och dess båda ROM-byten verifierade. Git compare till fryst HEAD visar endast tillagd produktionsbinär och rapport. 12 aktiva och 9 referensfiler matchar live Git blobbar; CI source manifest jämfört.

| Direkt hämtad Drive-källa | SHA-256 | Ny kontroll |
|---|---|---|
| [Produktions-ROM](https://drive.google.com/file/d/1t-mgEV9QmhmrHn1mBQk6aPKW-4i7oa8_/view) | 82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe | SHA/bytes PASS |
| [Källkod](https://drive.google.com/file/d/1MpTZ7ArCHzakiFYQFRBdbN5F9LtljWbW/view) | a64feedd86f38c143c54c3ea0b33400e2b1e98defc183b0fb6da0b785436ae2f | SHA/CRC/25 manifest PASS |
| [RD XI evidens](https://drive.google.com/file/d/1EeGsO9nNUDIT-lycPrNiwv7oyXvN5IIs/view) | 261ba3b60857e6c889fb0416fdd554714e3ebcc7e5e85f64030aaab0711438b5 | SHA/CRC/522 manifest PASS |
| [Tidigare VERIFICATION](https://drive.google.com/file/d/1VzzuNdZ7RGwwY-KTTVzr3fsq43NWnrTD/view) | bd23f1eff9fafd936cdf5c6400261667f6648eaf21de0e55b99755c4b2029c74 | SHA/CRC/1831 manifest PASS |
| [10B34-orakel](https://drive.google.com/file/d/1bCYBaxUm_pcZWzod6-9Re3I-h6F_HY78/view) | 58d98ef91393e4475c6efafb329de735ef40afbdcec37852fd2eeffe79ac8002 | SHA/CRC/46 manifest PASS |

Tidigare rollbytesrapport: https://github.com/Odourman/mellanrum/blob/9313710013748bc5f1f55c3e1b94b8b3e999742b/verification/pr82-final-20261213/REPORT_TO_MAIN_VIII.md . Tidigare native evidens behålls; inte en ny separat mänsklig verifierare.

## 2. Verktyg och reproduktion

Godkänd gemensam toolchain hämtad och hashad på nytt: ZIP SHA `b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b`. Gemensam X11-helper SHA `9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37`, använd för verklig bootstrap, exit 0 och SMOKE_PASS i smoke.log. Ingen ersättning/installation av annan toolchain.

| Verktyg | Version | Exekverbar SHA-256 |
|---|---|---|
| DASM | 2.20.14.1 | cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291 |
| Stella native | 6.7.1 | e1f89b28a26528214f4288498811e1356459ad55498e1e0e00925e876515cee0 |
| Gopher native | 0.55.0 | 9ed97d256504cf0c0052444f8f37e49ffd357ff90532b03d90d98c56a4547da5 |
| Supplementär libretro Stella | 8.0_pre 8dd5600 build8005 | 2130ed1153cef66ef3f34bf9063f675f1f3342bc18320eb9ae5101743e3042df |

Två separata native DASM-byggen med `DASM=/absolute/path/to/kit/bin/dasm bash rom/build.sh "$PWD/build1"` och motsvarande build2. Båda exakt SHA, jämförda med fryst ROM, källarkivets binär och båda CI-binärerna. `build_compare.log`, `identity.json`, listing/sym i build1/2. F6: 4×4096; fyra reset/IRQ-vektorer FFE0 och gateway `2cf9ff4c00f0`; bank-SHA i identity.json. Alla fyra Gopher cold startup-banktester visar första partiella 36 scanlines och följande 262,262, SP=FF; titel. Det partiella uppstartsrastret räknas inte som full bildruta.

Kvalificering: faktisk positiv och medvetet felaktig kontaktförväntning i native Gopher (positiv PASS, negativ avvisad). Supplementär Stella public-libretro adapter kompilerad och korsjämförd med native Stella 6.7.1 för 158 kontroller; felaktig titel-mode gav exit4. Ny oberoende audit_fresh.py läser faktiska callbackspår och styrmasker, verifierar alla koder, pose, intrång och längder. Negativa kontroller på disponibla kopior av observationerna: fel TIA-värde i rå coda-logg avvisat av parser; fel observerad audio-reg avvisat av faktisk audiokomparator; korrupt observerad PNG avvisad av faktisk pixelkomparator (84 felande P0-bitar). Gopher GUI-komparatorn kvalificerar inte denna körning; ingen full-route claim där. Tester använder tidigare auditerbara instrument och nya urval, inte helt ny emulator eller helt ny bevisalgoritm.

## 3. Färsk native- och modellmatris

| Kontroll | Resultat | Faktisk ny evidens | Begränsning |
|---|---|---|---|
| Identitet, bygger | PASS | två byteidentiska, CI/Drive/källa | ej release |
| Bank/reset | PASS_BOUNDED | 4 startup banks; F6 gateway och vectoranalys | ej fysisk mapper |
| RAM/stack/register | PASS_BOUNDED | 2085 instruktioner, 2362 kontexter, 2648 edges; 7200 SP-observationer | sampled SP, inte kontinuerlig bus trace |
| Timing | PASS_BOUNDED | 30 synliga WSYNC/virtual bounds <=76; 32 riktade peakfall, 96 timerprover; 10947 fulla 262-rasterprov i riktade serier inkl idle/coda | legala tillstånd; ej alla hårdvarufaser |
| Logisk graf | PASS | 11786 nåbara settled states, 47144 edges, 1064 fatal/367 late; ingen dead-end settled state, 10B34 | modell, inte 47144 native körningar |
| Naturlig Stella | PASS | native6.7.1 15/15 från titel till coda/titel, 158/158 checkpoints; supplementär Stella 8047 callbacks, samma 158 checks | återspelad controllerlösning; inte mänsklig nybörjarbedömning |
| Gopher GUI | FAIL (instrument) | 158/158 rapporterade FRAMEINFO 262/stable; 156 JPEG-filer, 7/158 klarade tidigare fullbildskomparator, 2 saknas | 512x384 TV-mockupformat istället för native 320x232; recording innehåller bara power-off; underkänd som ny visuell/genomspelningsbeviskedja. Inte produktfel. |
| Alla bankoder | PASS_BOUNDED | 14/14 verklig kodinmatning i supplementär Stella; all kod RAM och rätt rum; rum01 via start | separata faktiska kod-entry i officiell Stella ej upprepad |
| Fatal | PASS_BOUNDED | 10 riktade native exekveringar, 6 unika; 3 distinkta 10B34-fall | dubletter räknas inte som extra täckning |
| Shield/uncover | PASS_BOUNDED | 5 unika riktade native-fall, rätt pose och win/death | tidigare fullmatris återanalyserad |
| Negative/death/recovery | PASS_BOUNDED | 01,06,10B,15B; 3 blocked witnesses, fyra återhämtningsprov; naturlig död 36 frames | avgränsat urval |
| Idle | PASS_BOUNDED | 15×1800=27000 Stella callbacks, controller-entered, inga auto-wins eller poseförändringar; Gopher 4×1800=7200 fulla 262 frames, SP endpoint FF | 15/15 äldre native idle är tidigare, ej ny 15×Gopher |
| RESET/FIRE | PASS_BOUNDED | 18 native checkpoints, 108 TIA-värden över kontakt, tail, lock; aktiv-låg input och RAM | ej alla samtidiga tillstånd |
| Sprite/Närvaro | PASS_BOUNDED | 14 riktade förlustfria native PNG, 5 atlas och 9 scenprov, 18 maskägarskapskontroller, alla förväntade synliga bits | 1/79 kontrast möjlig enligt A, inte mänsklig läsbarhetsgaranti |
| Åtta intrång | PASS | samtliga i naturlig trace, rätt flags och längder | ej bred konstnärlig bedömning |
| Audio priority | PASS_BOUNDED | 51 native checkpoints +18 reset, totalt69/414 regvärden; modell jämförd | ingen universell opcode/tillståndsmatris eller human listening |
| Coda | PASS | faktisk Gopher FR37..1236, 1200 complete 262 frames, 7200 TIA registervärden matchar ROM-RLE, sista100 båda AUDV=0; titel separat fyra writes; naturlig Stella mode2 1200 callbacks | inga löften om fysisk audioelektronik |
| FRI | OUT_OF_SCOPE | käll-/menygranskning ingen aktiv ingång | ingen implementation |
| Fysisk NTSC, PAL, human, PACHINKO | NOT_RUN | inga | separata grindar |

Naturspår: `official_stella/native/*.dump`, `official_stella/results.json`, `stella_test/natural/frames.tsv`, `stella_test/route.txt`. Native Stella debugger controller-pins; inga POKE eller state loads i naturliga körningar. Supplementär trace styrmaskar verifierade frame för frame, alla callbacks har video och input; callbacks är inte mätta TIA scanlines. Riktade Gopher/official Stella diagnostiker kan initialisera legal RAM, tydligt separerade från naturliga kontroller. Ny modell beräknad från ROM-tabeller, inte CPU-bevis. Koder och witness tuples i `crosscheck_summary.json`.

## 4. Återanalys av tidigare exekverad evidens

33 tidigare CI-artefakter kontrollerade med SHA och CRC, unika oracle keys och exact SHA. Ny läsning av 6384 observerade RAM-samples för 1064 fatal-fall inklusive 367 late; 1128 samples för 376 shield/uncover. Rätt kontakt, halvöppen gräns, countdown, lokal återstart och sluttillstånd verifierade. De tidigare 28 kompaktare vittnena har inte identisk 128-byte guard-täckning som de senare fulla dumpningarna. Tidigare full native fatal/idle/negative/timing/art/audio matrices är återanalyserad eller ärvd evidens, inte nya fulla kampanjer. `archive_review/audit_reused.py`, `raw_audit.py`, `raw_audit.json`, `production/reused_audit.json`. Ny körning av grafalgoritmen direkt på frozen ROM; samma grafantal och orakel. Långstresstester kvarstår PACHINKO.

## 5. VBLANK, RAM och F6

Reproducerad konservativ bound: 753 prep_game + 1010 game_continue + 17 gateway = 1780 till första fullständiga timeravläsningen påbörjas. Absolut `LDA INTIM` tar 4 CPU-cykler, därefter 1792−1784=8 kvar före konservativ timerunderflow. 12 före read och 8 efter; första nollfönstret ungefär 64 cykler, poll-period 7. Inte åtta cykler till första noll. Ingen rätt att spendera marginalen. Övriga bounds: text VBLANK 588/2752, coda 465/1792, spel overscan 1666/1728, text overscan 1666/2368, top prep 270/448. Fem statiska proof-skript reexecuterade på ny faktisk assemblerlisting. 117 indexerade ROM-ställen/105 tabeller, nio möjliga page crossings debiterade, 34 indexerade RAM-ställen och 67 indirekta. Max två nästlade JSR, stack FC..FF, SP>=FB; phase ABI D/SP live-ins, CLD/SEI, guards F6..FB skilda från stack. 645120 pointer-window-ROM-läsningar med oberoende förväntad rad, 14 masktabeller. 32 nya peakfall, 96 sample readings; min remnant ticks BlankWait572, TopPrepWait221, WaitTimer412 (inte global minima). 10947 nya fulla rasterprov i riktade serier inkl idle/coda; inga guardöverskrivningar. Beviset kräver LEGAL_INVARIANTS.md; inte formellt induktivt universellt theorem, all-state-hårdvara eller alla godtyckliga korrupta RAM-tillstånd. SP endpoint != kontinuerlig SP trace.

## 6. Konstnärliga och funktionella kontroller

Naturlig trace: 06 och 08 och 10B hint vardera 13 callbacks, tails 12/14/16; 11B/12/13/14B/15B locks 36/24/42/48/36. Död 36..1 i följd, local reset. Actual native Stella maskprojektion: P0-vingar 84/88/92 maskbitar; 18/18 ägarskapskontroller utan oväntade bortfall. Kontrast 1/79 i både rörlig och settled P1; A är accepterad effekt, inte automatiskt produktfel. Ingen ny designändring. Gopher GUI-bilderna kan inte användas som bevis för färsk native kontrast. Coda rålogg SHA `fd8ecbf42686039f970d2cddd2735b74f5646bdc02ff34a497e545ba801c2a8d`, samtliga sex AUD-reg per bildruta exakt jämförda med två faktiskt ROM-kodade RLE-tabeller (55/68 entries), exakt 1200 rader. Sista 100 både AUDV=0. Titelns fyra skriver separata. Inga ljudomdömen från en mänsklig lyssnare påstås.

## 7. Avvikelser och granskarens egna beslut

1. Gopher GUI: ny JPEG-beviskedja är INVALID. Förväntade 320x232-nativbilder, men 156 512x384-bilder med TV-inramning, två saknas (01_start,04_start). Tidigare bildkomparator endast 7/158, 0 godkända pose/kod-bilder; inga trösklar sänkta. Macro-loggen har 158 frameinfo men recording innehåller endast PanelPowerOff. Ingen ny full Gopher-route PASS, inga visual regressions claims utifrån denna källa. Råfiler sparade märkt INVALID, t.ex. native_route/r3_02_start_single.jpg. Ny riktig native Gopher DEBUG-evidens och full riktig native Stella-kampanj är separata. Orsak till GUI-avvikelsen ej fastställd. Prior Gopher full-route evidence rehashed, inte ny godkänd visual run. Arbetsordern kräver minst en färsk full naturlig kampanj, cross-engine high-risk cases; det är uppfyllt via godkänd Stella och Gopher DEBUG. Rekommenderar en separat ren Gopher GUI-fångstkvalificering vid behov innan användarens visuella acceptans, inte att blockera det tekniska spelet utan reproducerad produktbugg.
2. Initialt urval valde samma 10B-kontakt två gånger eftersom alla 33 fatal i 10B är N/4, half-open5. Extra två distinkta 10B-vittnen körda, samt upprepade aktkontroller; total 10 körningar/6 unika. Första extra urvalets antagande om annan riktning avvisades innan native körning. Det redovisas, inte göms.
3. En statisk visible_bounds-körning saknade pointer-input. Reproducerad pointer-audit tillförde data, ny körning PASS. Coda negative-control mutation behövde hantera nollutfyllda frame-ID:n; två misslyckade textmatchningar bevarade, sedan riktig negativ kontroll PASS (medvetet fel observerat värde avvisat). Inga produktändringar.
4. Tidigare instrument återanvänds där lämpligt; kontrollerade nya inputs och jämförelser. Ingen påstådd kontinuerlig CPU-bus/stack instrumentation från libretro. Supplementär libretro ej del av godkänd officiell toolchain, därför separat kvalificerad mot Stella6.7.1. Riktade legala RAM-initialiseringar ej naturliga inputvägar. Full mänsklig oberoende eller fysisk hårdvarukvalificering ej påstådd.

## 8. Grind och handoff

**PASS_BOUNDED — separat teknisk VERIFICATION-grind kan stängas för exakt SHA.** Beslutet bygger på kvalificerad färsk native Stella full kampanj, faktiska koder, Gopher DEBUG crosschecks, coda-busspår, färsk byteidentitet, nya matematiska/tekniska analyser och omgranskad tidigare evidens. Det underkända GUI-fångstresultatet räknas inte som PASS. Inget reproducerat produktfel att överlämna till ROM DEVELOPMENT XII. Rekommendation: PACHINKO_READY_FOR_SEPARATE_OWNER_AUTHORIZATION, adversarial timing/resets/lock/tail/contact, stress legal reachable states och physical NTSC; bevara A. Ingen aktivering utförd. Human art/music/playability och fysisk NTSC fortfarande NOT_RUN. Ingen release, merge, cutover eller ny implementation. MAIN VIII beslutar statusregister; denna rapport skriver inte om historiska PASS eller skyddad produkt.

Maskinläsbar `crosscheck_summary.json`, råloggar, reproduktionsskript, autentiska Stella PNG och utpekade ogiltiga Gopher-fångster ligger i separat evidensarkiv. Publiceringsintegritet redovisas genom ZIP SHA-256 och manifest samt separat GitHub-branchens commit och Drive readback.
