## MAIN XII – R3 full idle-grind stängd, kvarvarande kvalificering begränsad (2026-12-17)

[Bindande MAIN-mottagning och fortsättning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7816917096) av [HEALTH XVIII idle-rapport #7816863926](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7816863926). Exakt R3 ROM SHA25608416a4c062f251bf9d220c52cc8e8390ac1a7c2310af82ffab4c39cf26641dc förblir fryst. Full idle-grind 15×360000=5400000 bildrutor/243 segment, PASS_BOUNDED_FULL som segmenterat emulatorprov; MAIN kontrollerade bas- och deltaskhash, 601/601 manifest, alla 15 rumsjournaler och kontinuitet, ej nya egna native körningar/oberoende fysisk kvalificering. Ingen ny produktdefekt. Återstående specialfall, natural05 FIRE råvittne, villkorad RAM/stack/bus/WCET och slutledger inom befintligt HEALTH XVIII-mandat. Ingen R4/LockTick, senare utvecklingsfas, produktintegration eller release.

---

## MAIN XII – R3 oförändrad; kvalificering fortsätter, LockTick-optimering avstår (2026-12-16)

[MAIN mottagningsgranskning och fortsättning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7778886921) av [HEALTH XVIII #7778787702](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7778787702). R3 bibehålls exakt SHA25608416a4c062f251bf9d220c52cc8e8390ac1a7c2310af82ffab4c39cf26641dc. 205/205 riktade Gopher-kontrollpunkter mottagna bounded; 831000/5400000 idle, 49 segment, 15/15 partiella, 0/15 fullständiga. Villkorad WCET1744/1792,395/448,1710/1728; fyra ljudfaser bounded. Ingen konstaterad ny produktblockerare. LockTick förslag15B/6–18c förblir SOURCE_ONLY, ingen R4 eller spekulativ ändring. Slutför befintlig kvalificering, prioritera större säkra fortsättningsbatcher och slutförda rum, separat redovisning av modellantaganden/fysisk kvalificering. Ingen senare fas eller produktintegration.

---

## MAIN XII – R3 behålls; riktad raster- och resursreparation mottagen (2026-12-16)

[MAIN mottagningsgranskning och fortsättning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7774833984) av HEALTH XVIII [#7764957550](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7764957550). R3 SHA25608416a4c062f251bf9d220c52cc8e8390ac1a7c2310af82ffab4c39cf26641dc, source/evidence 2bd30f1fa5cd3d7c565cda1110c89bf33737b6b1. Riktad raster- och resursreparation accepterad inom testad domän: 0/5608 fel, 5562 tidigare korrekta pixelhashar oförändrade, bank1 +133B mot cap136B, slutgap89B, M2 byteidentisk. +43c top-prep innebär fortsatt kandidatspecifik timingkvalificering, inte ny resursallokering. R3 behålls oförändrad för återstående kvalificering; ny 37-punktskomplettering rapporterad men ännu ej publicerad/verifierad av MAIN. Ingen ytterligare fas, produktintegration eller designändring. Vid ny konkret blockerare rapport till MAIN.

---

## MAIN XII – M2 FIRE-mute mottagen; riktad FRY-raster- och resursreparation (2026-12-16)

[MAIN XII mottagningsgranskning och bindande fortsättning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7758717145) av HEALTH XVIII #7758547082 inom befintligt mandat #7757918231/#7757747638/#7753885555. M2 behålls inom testad omfattning, ingen global ljud-/WCET-kvalificering. Kombinerad riktig FRY har 46/5608 felaktiga fullframes (263 scanlines) med exakt samma felindex före/efter mute; palette-only diagnostik är inte konstnärlig ersättning. Reparera konkret renderingsfel och resursplacering i isolerat experiment; bank1 cap136B kvarstår, nu +183B, 47B överskridande, 39B fysiskt slutgap. Vid behov av materiell kompromiss åter till MAIN/ägare. Ingen ny designändring, produktintegration eller senare fas.

---

## MAIN XII – ägarvald FIRE-tystnad och pausad musikrutin (2026-12-16)

Ägaren väljer uttryckligen "Tysta ljudet och hoppa över musikrutinen medan FIRE hålls nere" och bekräftar "jag tycker att vi gör så, det var väldigt svaga nackdelar". [Bindande tillägg](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7757918231) till #7757747638/#7753885555. Båda TIA-kanaler inklusive P2 får vara tysta under faktiskt hållen FIRE i gameplay; musikförlopp pausas och återupptas vid normal ljuduppdatering efter släpp. Detta ersätter tidigare krav på oavbrutet ljud endast inom denna avgränsning. P2:s logiska/visuella faser, glidbudget, input, modal denial/rearm, övrig spelmekanik och skyddad titel/coda bevaras. HEALTH XVIII får implementera och mäta minimal lösning i isolerad kombinerad prototyp. Ingen påstådd besparing före mätning, ingen automatisk slutacceptans, ingen senare fas.

---

## MAIN XII – experimentell PCM-kompromiss godkänd; kombinerad bas låst (2026-12-16)

Ägarens "ja fortsätt" efter MAIN XII:s uttryckliga rekommendation godkänner att dokumenterad PCM-fasavvikelse tillfälligt kvarstår under isolerad kombinerad feasibility, inte slutlig ljudacceptans. [Bindande fortsättning och exakt baspin](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7757747638) inom tidigare #7753885555. Exakt funktionell VST-01, source/evidence 93ad8bd0d4f836c56a22fe1f69204db22d7db1ab, ROM SHA256 11afc15a3f377399e6e017225f31ed385f50cf8b07d20dd4ec9ff371c34982f0, 16384B F6. Exakt GWS5 och Explore75 + VISIBLE_DEBIT + LATEST_THRESHOLD_SUPERSEDES behålls. C teknisk referens, inte bas. HEALTH XVIII får fortsätta isolerad kombinerad native feasibility; resursplacering, RAM, timing, P2/FIRE-arbitrering och ljud återkvalificeras för faktisk kombination. Ingen produktintegration eller senare fas, inget godkännande av hörbar försämring. DF/red B3ELF/A/B/C/VST-01/GWS5/PR82/88 bevaras.

---

## MAIN XI – riktad ljudtimingundersökning avslutad; ägarbeslut kvarstår (2026-12-16)

[MAIN mottagningsgranskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7757596531) accepterar AUDIO_CAUSE_REPRODUCED och C:s exakta huvudvittne inom testdomänen, men bekräftar kvarstående blandad-input PCM-regression. Ingen generell ljudekvivalens eller subjektiv hörbarhetsbedömning. MAIN rekommenderar den mindre funktionella VST-01-ROM:en SHA25611afc15a3f377399e6e017225f31ed385f50cf8b07d20dd4ec9ff371c34982f0 som föreslagen isolerad kombinationsbas i stället för C:s ytterligare45B, endast efter uttryckligt ägarbeslut om att dokumenterade PCM-fasskillnader får kvarstå under teknisk försökskvalificering. Ingen slutlig ljud-/konstnärlig acceptans, ingen baspin eller ny arbetsorder ännu. C och alla tidigare experiment bevaras. HEALTH XVII:s avgränsade undersökning avslutad; HEALTH XVIII:s kombinerade arbete fortfarande HOLD. Ingen produktintegration eller senare fas.

---

## MAIN XI – VST-01 funktionellt korrigerad; ljudgrind kvarstår (2026-12-16)

[MAIN mottagningsgranskning och riktad fortsättning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7756946651) accepterar den funktionella VST-01-korrigeringen inom testdomänen på isolerad ROM SHA25611afc15a3f377399e6e017225f31ed385f50cf8b07d20dd4ec9ff371c34982f0. MAIN:s egna PCM-reduktioner visar kvarstående skillnader efter FIRE-release (93/112 fulla frames avviker); ingen subjektiv hörbarhetsbedömning. Ingen tystnad/paus i testad P2, men exakt ljudtiming/PCM FAIL. Kombinerad baspin hålls tillbaka. En avgränsad ljudtimingundersökning inom befintligt HEALTH XVII-mandat, minimal korrigering endast om konkret genomförbar utan skyddade ändringar; annars redovisa kompromiss för ägarbeslut. GWS5 och Explore75 frysta, HEALTH XVIII kombinerat arbete kvar i HOLD. Ingen produktintegration eller senare fas.

---

## MAIN XI – GWS5 villkorad timinggräns accepterad; isolerat komponentarbete avslutat (2026-12-16)

[MAIN mottagningsgranskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7756206386) accepterar den tillståndsvillkorade SOURCE_ONLY-gränsen1711/1728 (+17 cykler) för exakt GWS5. Ingen påvisad nåbar timingdefekt; ingen ny ROM eller fortsatt spekulativ komponentoptimering. Exakt Explore75 och tidigare varningskontrakt behålls. Full induktiv legal-state/liveness, buss, stack, PCM och kombinerad timing/placering förblir öppna. HEALTH XVIII:s isolerade del avslutad avgränsat; kombinerat arbete enligt tidigare mandat förblir blockerat tills MAIN granskat separat VST-01-korrigering och uttryckligen bundit exakt källa/ROM-SHA. Ingen produktintegration eller senare fas.

---

## MAIN XI – GWS5 komponentkandidat fryst; riktad timingkontroll kvarstår (2026-12-16)

[MAIN mottagningsgranskning och avgränsad fortsättning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7755474167) accepterar GWS5 inom isolerad komponentdomän. Exakt Explore75 och tidigare varningskontrakt behålls. Bank1-tail141B uppfyller preliminärt156B mål, netto tail+gap minskar endast5B; hypotetisk kombinationsplacering har12B underskott. Fullbudgetrutter30/30, P2-överlappningar9/9, idle15×24000f samplat (inte15×360000). WCET1985/1728 INCONCLUSIVE. Frys exakt GWS5 och genomför endast avgränsad tillståndsmedveten timinganalys inom redan auktoriserat HEALTH XVIII; inga nya ROM-varianter utan konkret fel och MAIN-granskning. Kombinerad prototyp fortsatt blockerad av separat VST-01 och uttrycklig korrigerad baspin. Ingen produktintegration eller senare fas.

---

## MAIN XI – HEALTH XVIII komponentkontroll mottagen; riktad fortsättning (2026-12-16)

[MAIN mottagningsgranskning och fortsättning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7754817019) accepterar DF-komponentarbetet avgränsat. GWS3 har konkret starvation-FAIL i13/14B/15B; GWS4_SHARED delad diagnostisk presentation riktat PASS, ej konstnärlig eller full native-acceptans. Behåll exakt Explore75 och tidigare varningskontrakt. Inom redan auktoriserat HEALTH XVIII fortsätter isolerad resursoptimering och saknade komponentprov; preliminärt bank1-tailmål156B, ej permanent allokering. Kombinerad FRY-prototyp fortsatt blockerad tills MAIN uttryckligen bundit granskad VST-01-korrigerad bas. Ingen produktintegration eller senare fas.

---

## MAIN XI – HEALTH XVIII isolerad native-kvalificering auktoriserad (2026-12-16)

Ägarens "ok, fortsätt" auktoriserar [HEALTH XVIII](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7753885555) för exakt Explore75 och VISIBLE_DEBIT + LATEST_THRESHOLD_SUPERSEDES. Isolerad komponentkvalificering på fryst DF tillåten; B3ELF läses som teknisk referens. Kombinerad FRACTURE+FRY-prototyp får byggas först efter att MAIN mottagningsgranskat VST-01-korrigeringen och uttryckligen bundit godkänd startkälla/ROM-SHA. HEALTH XVII:s separata korrigeringsmandat kvarstår. Ingen ny pusselrevision, permanent RAM/ROM-allokering, produktintegration, RD XIII, Verification/Pachinko/VST, merge eller release. Godkänd gemensam toolchain och faktisk SMOKE_PASS krävs.

---

## MAIN XI – P2-01 oberoende modellgranskning avslutad (2026-12-16)

[MAIN mottagningsgranskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7753810952) accepterar P2-01-korrigeringen på avgränsad oberoende modellnivå. Behåll exakt Explore75 och VISIBLE_DEBIT + LATEST_THRESHOLD_SUPERSEDES enligt tidigare ägarval och fryst designcommit920f2cf97c1a3f6390310ffda77a40c311b10709. Ingen ny pusselrevision rekommenderas utan konkret fel. Native-arbitrering mellan budgetvarningar och skyddade äldre P2-effekter/musik är öppen; modellens 187 överlappande flaggor identiska före/efter. HEALTH XVIII föreslås efter separat ägarmandat och kontroll av VST-01-status. Ingen ny ROM, allokering, implementation eller senare fas auktoriserad. VST-01 separat.

---

## MAIN XI – P2-kandidat vald för riktad oberoende återkontroll (2026-12-16)

Ägarens "ok fortsätt" auktoriserar [oberoende SOURCE_ONLY-återkontroll](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7753186507) hos befintlig PUSSEL LOGIK. VISIBLE_DEBIT + LATEST_THRESHOLD_SUPERSEDES vald som designkandidat för granskning på exakt Explore75. Återstående exponering bevaras under fatal/death-maskering; senaste tröskel ersätter oavslutad varning. Vinst/RESET/utkastning har företräde. Tillfällig FIRE-spärr under återupptagen varning ingår; ingen köad aktivering. Ingen garanti om universellt 32 synliga frames, ingen slutlig native-/konstnärlig acceptans. Ingen HEALTH XVIII, RD XIII eller senare fas. VST-01 separat.

---

## MAIN XI – P2-korrigering mottagen; oberoende återkontroll föreslås (2026-12-16)

[MAIN mottagningsgranskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7753098245) accepterar korrigeringen inom SOURCE_ONLY och rekommenderar VISIBLE_DEBIT + LATEST_THRESHOLD_SUPERSEDES på exakt Explore75. Samma varning bevaras under fatal/death-maskering; ny tröskel ersätter oavslutad varning. Vinst/RESET/utkastning går först. MAIN reproducerade 8→64 aktiva modellframes vid 64 fatala drag och 2→32 efter 33 drag följt av idle. Ägarval av exakt arbitrering och separat oberoende återkontroll kvarstår. Ingen senare fas eller produktändring. VST-01 separat.

---

## MAIN XI – P2-01 riktad exponeringskorrigering auktoriserad (2026-12-15)

Ägarens "ok, fortsätt" efter MAIN:s rekommendation auktoriserar [avgränsad SOURCE_ONLY-fortsättning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7752525427) hos befintlig PUSSELDESIGN IV. Behåll exakt Explore75, alla15 kartor och spelregler. Utvärdera bevarad återstående exponering av samma P2-varning under fatal/death-maskering, med 32 synliga modellframes som mål när tillräckliga presentationsframes finns. Trösklar32/16/8/2,48f terminal kollaps; ingen ny rörelsespärr, fördröjd vinst/utkastning, budgetpåfyllning eller nya trösklar. Bunden merge/supersession och terminalprioritet ska dokumenteras. Ingen garanti om sammanhängande32f under alla inputförlopp. Ny oberoende granskning och senare tekniska faser kräver separat mandat. VST-01 separat oförändrad.

---

## MAIN XI – PUSSEL LOGIK mottagen; P2-01 varningsfunktion kräver avgränsat beslut (2026-12-15)

[MAIN mottagningsgranskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7752420755) accepterar oberoende graf- och modelltransitionsresultat inom SOURCE_ONLY och behåller exakt Explore75 som preliminär designbas. P2-01 konkret nåbart motexempel bekräftat av MAIN: rum01, fyra 32f varningar med endast 2 aktiva modellframes vardera under upprepade fatala glidningar. Rekommenderar avgränsad utvärdering av kvarvarande synlig exponering efter dödssekvens utan ny rörelsespärr eller fördröjd utkastning. Ägarbeslut om varningsarbitrering och separat fortsättningsmandat kvarstår; ingen ny designkod eller native-fas. VST-01 separat oförändrad.

---

## MAIN XI – Explore75 vald som preliminär designbas; oberoende PUSSEL LOGIK auktoriserad (2026-12-15)

Ägarens "ok, fortsätt utefter dina egna rekommendationer" efter MAIN:s rekommendation auktoriserar [oberoende SOURCE_ONLY-granskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7751778038) av exakt Explore75 (64,768,128,168,224,96,96,72,304,1176,144,128,280,208,2848; totalt6704). Explore90 och enbytesvarianten bevaras som jämförelser. Fri betänketid, osynlig glidbudget, bakåtflyttning, bevarad budget vid Bristning, sista glidning får vinna; P2-trösklar32/16/8/2,32f varning/48f kollaps som kandidat för granskning. Preliminärt designval, inte slutlig produktcanon eller native-acceptans. Ingen HEALTH XVIII, RD XIII, produktändring, ROM/build/emulator eller senare fas. VST-01 separat.

---

## MAIN XI – Osynlig glidbudget mottagen; exakt budgetval kvarstår (2026-12-15)

[MAIN mottagningsgranskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7751595718) rekommenderar glidbudget framför realtidstimer, Explore75 (6704 glidningar totalt) som preliminär jämförande speltestbas, Explore90 (9600) som mycket generös jämförelse och enbytesvarianten (2603) som resursalternativ. Ingen exakt tabell slutligt vald; mycket höga budgetar kan göra P2 nästan osynlig. Fyra föreslagna varningströsklar 32/16/8/2, 32f per intrång, 48f slutkollaps, bibehållen budget vid Bristning, sista glidning får vinna, bakåtflyttning vid förbrukad budget. Ägarbeslut och separat oberoende granskning kvarstår. Ingen senare fas, native/build eller produktändring. VST-01 separat.

---

## MAIN XI – PUSSELDESIGN IV riktad fortsättning: generös osynlig glidbudget (2026-12-15)

Ägarens "bra, fortsätt" auktoriserar [riktad SOURCE_ONLY-fortsättning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7750506275) i befintlig PUSSELDESIGN IV. Fri betänketid, generös osynlig glidbudget som huvudalternativ för utvärdering, P2 som enda varning och bakåtflyttning som föredragen konsekvens. Jämför tidigare IV-tidsmodell och otidsbegränsad III; undersök enbytesbudget inom 255 glidningar utan att offra generositet. Exakta antal, varningar och regler ej slutligt valda. Ingen ny native/build, PUSSEL LOGIK, HEALTH XVIII, RD XIII eller produktintegration. VST-01 separat.

---

## MAIN XI – Fri betänketid och generös osynlig glidbudget (2026-12-15)

Ägaren: "Det är ok att spelaren står stilla och tänker tycker jag... Det kan vara ett väldigt generöst antal drag man har på sig." [Ägarpreferens och MAIN-bedömning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7750435301). Generös osynlig glidbudget är nu föredragen för jämförande designutvärdering; exakt antal och slutlig regel ej valda. P2 enda varning, föregående rum som föredragen konsekvens, bevarad budget vid Bristningens död föreslås. Tidigare IV-tidsmodell bevaras som jämförelse. Ingen ny fas eller implementation auktoriserad; VST-01 separat.

---

## MAIN XI – PUSSELDESIGN IV mottagen; exakt designval kvarstår (2026-12-15)

[MAIN mottagningsgranskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7749681276) rekommenderar bakåtflyttning vid tidsutgång, bevarad budget vid Bristningens död och prov av huvudförslaget 75 % med 100 % som generösare jämförelse. Fem 24f P2-varningar och 48f slutkollaps är förslag; perceptuell tillräcklighet återstår. Ingen synlig timer är fortsatt bindande. Ägaren har ännu inte valt exakta tider och regler efter leverans. Ingen ny PUSSEL LOGIK, HEALTH XVIII, native/build, produktintegration eller senare fas. VST-01 korrigering separat.

---

## MAIN XI – PUSSELDESIGN IV auktoriserad: INVISIBLE DEADLINE (2026-12-15)

Ägarens "Ok, fortsätt" efter MAIN:s rekommendation auktoriserar [avgränsad SOURCE_ONLY-design](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7748650664) parallellt med befintlig HEALTH XVII VST-01-korrigering. Bindande osynlig timer och P2 som enda tidsvarning, generösa individuella tider, korta sällsynta sena FRACTURE + FRY-intrång. Föregående rum vid tidsutgång är förstahandsalternativ för utvärdering, inte slutlig runtime-regel. Exakt Revision III-geometri, P1/Bristning, kontroll, lösenord och skyddade original bevaras. Exakta tider, tidsutgångsordning, rum01 och omstarts-/lösenordsstrategier ska modelleras; ägaren väljer efter leverans. Ingen native/build, PUSSEL LOGIK, HEALTH XVIII, RD XIII, merge/release eller produktändring genom detta beslut.

---

## MAIN XI – Ingen synlig timer; Andra Närvaron enda tidsvarningen (2026-12-15)

Ägaren: "Man ska inte se hur mycket tid man har kvar . Det är den andra närvaron som indikerar tidsbristen". [Bindande designkrav](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7748567299). Ingen synlig nedräkning, mätare, symbol eller separat tidsindikator; P2:s audiovisuella intrång signalerar tidsbrist. Generös individuell rumstid och bakåtflyttning som föredragen tidsutgång enligt #7748546411. Exakta tider och regler återstår; ingen ny implementation eller fas.

---

## MAIN XI – Generös rumstid och föregående rum som föredragen tidsutgång (2026-12-15)

Ägaren: "Bra! Men tiden ska ändå vara generös" efter förslag att undersöka återgång till föregående rum vid tidsutgång. [Ägarpreferens och MAIN-avgränsning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7748546411). Generösa individuella tidsbudgetar, korta sällsynta sena P2-intrång och bakåtflyttning som förstahandsalternativ för designutvärdering. Exakta tider, rum01, lösenord/RESET, tidsutgångens ordning och konsekvenser ej slutligt valda. Ingen ny fas eller timerimplementation auktoriserad. VST-01 korrigering oförändrad.

---

## MAIN XI – P2 mer sällan och kortare; tidsgräns återöppnad (2026-12-15)

Ägarens återkoppling efter native-video: stark FRACTURE + FRY ska uppträda mer sällan och kortare, kopplat till att rumstiden börjar ta slut. [Ägarfeedback och MAIN-bedömning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7748480253). Tidigare dödlig deadline valdes bort efter negativt modellutfall; exakta tider, tidsutgångens konsekvens och ny omstartsregel är ännu inte beslutade. Befintlig Revision III-regel gäller tills uttryckligen ersatt. Ingen ny design-/native-fas eller ändring av avgränsad VST-01-arbetsorder.

---

## MAIN XI – VST-01 blockerar B3ELF; befintlig HEALTH XVII-grind fortsätter (2026-12-15)

[MAIN mottagning och avgränsad fortsättning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7748362892) tillämpar tidigare ägarbeslut #7744636152. VST-01 visar att FIRE avbryter och fryser kosmetisk P2. Behåll B3ELF som fryst experimentbas, korrigera endast konflikten på isolerad derivat inom redan auktoriserat HEALTH XVII. Ingen ny konstnärlig acceptans, produktintegration eller senare fas. Tidigare skydd och B-first gäller; exakta input-/fasgrindar och release/repress måste kvalificeras. Inget slutgodkännande.

---


## MAIN XI – Villkorad FIRE-kodspärr under P2-kollaps (2026-12-15)

Ägaren tillåter att FRACTURE + FRY tillfälligt hindrar lösenordsvisningen om funktionerna krockar, enligt [kompletterande beslut](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7744636152). P2 prioriteras då framför öppning av kodvyn; normal kodfunktion återkommer efter effekten och ordinarie behörighetsvillkor. Ingen ny rörelsespärr, timer, avkortning av P2, omstart eller borttagning av koder. MAIN föreslår ignorerad knappbegäran utan köad öppning och ny knapptryckning efter återhämtning; exakt gate/rearm kvalificeras. Villkorad möjlighet, inte krav om funktionerna kan samexistera. Samma HEALTH XVII-mandat, inga senare faser.

---

## MAIN XI – Ägaren auktoriserar HEALTH XVII, B först (2026-12-15)

Ägarens "Ok fortsätt" efter MAIN XI:s rekommendation auktoriserar avgränsad native feasibility enligt [bindande arbetsorder](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7743436524). Föregående "Jättebra. Hoppas B fungerar." och "Om det inte går, så är frakture bra." styr prioritet: FRACTURE + FRY B, optimerad B med bevarat uttryck, R3 FRACTURE som konstnärligt accepterad reserv. A är teknisk referens/experimentreserv, inte automatiskt produktval. Exakt art, UX och kompromisser återkommer till ägaren. EARTH/top-down, faktisk vingcykel, FIRE kodmål, Revision III/P1/P2/Bristning, no-FIRE-omstart, musik, titel/coda skyddas; ingen ny styrspärr/timer/faktisk korruption. FRI uppskjuten. Endast isolerade labbbyggen och test; ingen produktintegration, RD XIII, Verification/Pachinko, merge/release eller permanent allokering.

---

## MAIN X – Ägaren väljer SAFE_RENDER_FRY som P2-inriktning (2026-12-15)

Ägaren godkänner FRY-inspirerad, kontrollerad och reversibel visuell/ljudmässig kollaps enligt [beslut](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7741629309) och [research](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7741564654). Inom befintligt R3 SOURCE_ONLY-mandat: simulera korruption med giltiga renderingsmasker/pekare, inte faktisk frying. Återgå till normal rendering av aktuellt levande speltillstånd, aldrig återladdning eller tillbakaspolning. Pusselregler, P1, Bristning, styrning, logiska positioner och timingkrav skyddas. Exakta maskval, exponering, risk med dold fara under accepterad input och native-fit återstår; ingen ny styrspärr, timer, allokering eller implementationsfas. EARTH/R2-landning oförändrade.

---

## MAIN X – Ägarens R2-bedömning: landning godkänd, P2 visuell kollaps (2026-12-15)

Ägaren: "Landningen är bra" men P2 upplevs som bakgrundsblink, brus/sprak och lite kantglitch. Ägaren vill att hela bilden visuellt bryts sönder och saker raderas trots att de fortfarande finns på rätt plats i verklig spellogik. [R3 arbetsorder och ägaråterkoppling](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7740494349). EARTH och visad top-down-sekvens (84/62/16/0 pixlar, 8/8/8/6 inom befintliga30f) godkända konstnärligt; 15B direkt coda skyddad. R2 P2 A/B uppfyller inte önskad visuell effekt; ingen vald P2-kandidat för native. P2 får i designmodeller tillfälligt dölja spelobjekt och stora delar av interiören, inte bara dekorativa kanter. Oförändrade faktiska positioner, logik, P1, Bristningens dödlighet, ingen ny styrspärr/timer/omstart. Exakt döljning av dödlig fara under accepterad input, återhämtning och fasförlopp är öppna risk-/designval, inte tyst godkända nya spelregler. Fortsätt avgränsad GRAPHICS/AUDIO IV SOURCE_ONLY R3. Ingen native, resursallokering eller HEALTH XVII/RD XIII/Verification/Pachinko ännu.

---

## MAIN X – Ägarbeslut: exakt EARTH och top-down, rättelse av vingcykeln (2026-12-15)

Ägaren föredrar EARTH ("Earth hålet är bäst ut") och avvisar hålets grafik framför ugglan. Ugglan ska försvinna uppifrån och ner som om den åker ner i hålet. [MAIN:s dokumentation av ägarbeslut och R2-granskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7740173432). Detta ersätter tidigare PF-ocklusion och förslaget om omdesign av hålets djup. Exakt B_EARTH från R1 bevaras; R2:s maskdata har jämförts identiskt. Befintlig 30f vinstperiod i rum01–14, ingen extra väntan, 15B direkt coda skyddad. Ägarens tidigare krav på samma flyganimation vid stillastående betyder den faktiska DF-cykeln 0,1,2,1 (4f per fas); tidigare MAIN/R1 beskrivning 0,0,0,1 var felaktig enligt faktisk assembler/ROM. Fyrastegssekvensen 8/8/8/6, P2 B MASK WAVES och neutral FIRE-hållning med paus är ännu rekommendationer för teknisk kvalificering, inte ytterligare ägarbeslut. Ingen HEALTH XVII, ny ROM, allokering, produktintegration eller senare fas godkänd.

---

## MAIN X – Ägarbeslut: hålet som mål, P2 och presentation (2026-12-15)

Ägaren godkänner MAIN:s rekommendation om starkare visuella/ljudmässiga P2-störningar utan faktisk förflyttning eller ändrad pussellogik, och fastställer: "Det ska vara ett hål ugglan åker in i för att komma till nästa bana. Som att den kommer till en ny skog genom ett hål." Ägaren godkänner att målgrafiken täcker ugglan vid landning. "Ok fortsätt" auktoriserar [GRAPHICS/AUDIO IV SOURCE_ONLY-uppdrag](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7723083028). Målets konstnärliga identitet ersätter vanlig sten; exakt befintlig logisk målcell/vinstregel bevaras, hålet skiljs från Bristningen. Bevara P1, Revision III, no-FIRE-omstart, original musik utanför P2, befintlig flyganimation även vid stillastående, lösenord på begäran i stället för HUD. Exakta pixelmasker, P2-intensitet/tid och FIRE-/paussemantik ska modelleras och bedömas; ingen ny runtime, resursallokering, HEALTH native, ROM DEVELOPMENT XIII eller senare fas godkänd. DF/PR88/PR82 frysta.

---

## MAIN X – Förtydligad spelteståterkoppling: FIRE-kod och befintlig vinganimation (2026-12-15)

Ägaren avstår från permanent lösenord i hörnet och frågar om knappen kan visa lösenordet i stället. Ugglan ska använda samma befintliga flyganimation även när den står still. Bakgrundens färgskiftningar märktes men kopplades inte till Andra Närvaron. Ägaren uppskattar att aktivt styra Första Närvaron till önskad position. [Förtydligande och källgranskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7722851042). Detta ersätter tidigare HUD- och ny vingsekvens-förslag. MAIN föreslår neutral FIRE-hållning i stabilt spelläge för aktuell kod, återgång vid släpp utan omstart, tillståndsförlust, oavsiktlig rörelse eller genväg; exakt UI-/paus-/ljudsemantik kräver teknisk kvalificering och separat mandat. Bevara befintliga P1-regler, hastighet och spelarstyrd avledning, inga autonomt tidsstyrda patrullsteg. P2 ska uppfattas genom tydligt sammanhängande ljud och befintlig visuell förändring; exakt intensitet/tid ej fastställd. Ingen ny timer, dödlig P2, styrspärr, glidbudget, geometri eller ny entitet. DF och PR88 frysta; ingen ny implementation eller resursallokering.

---

## MAIN X – Ägarens spelteståterkoppling: kod, P2 och ugglans vingar (2026-12-15)

Ägaren vill kunna se aktuell rums kod under spelet och att ugglan flaxar även när den står still. Ägaren upplevde Andra Närvaron endast som mycket svagt brus och en möjlig liten kantförändring. [Återkoppling och källgranskning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7722706130). Önskade presentationsmål dokumenterade; exakt HUD-position, första rummets visning, P2-styrka/tidsförlopp och vingsekvens är MAIN:s förslag, inte valda implementationsvärden. Tidigare beslut om tydligt avsiktlig längre P2 gäller, men ingen ny styrspärr, dödlig timer, glidbudget, geometri eller ny entitet. Bevara samtliga lösenord, pusselregler, original och DF. Ingen ny HEALTH/native/ROM Development/Verification/Pachinko-fas eller resursallokering utan separat mandat. Inte slutlig mänsklig acceptans.

---

## MAIN X – Ägarens mandat för ROM DEVELOPMENT XII, exakt DF (2026-12-15)

Ägaren: "ok, fortsätt" efter MAIN:s uttryckliga rekommendation att avsluta HEALTH XVI med avgränsad teknisk acceptans och auktorisera strikt DF-integration. [Bindande arbetsorder](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7720134104). HEALTH XVI:s begränsade bevisnivå accepteras som grund för integration, inte ovillkorlig HEALTH_PASS eller releaseacceptans. RD XII får integrera exakt DF-källkod på ny avgränsad gren från aktuell main och bygga/testa byteidentisk kandidat SHA256 a9ec383118fb2e178417de5a9e95f2ab68d9f4453f397c3f675f0e475e6b4284, 16384B F6. Exakt 41 byte mot A1C, inga nya runtimeändringar eller resursallokering. Skyddad canon, no-FIRE, Revision III, P1/P2/Bristningen, musik/grafik, coda och FRI-uppskjutning kvarstår. Ingen PR82-ändring, merge, release, senare fas eller automatisk oberoende Verification/Pachinko-aktivering. Avvikande binäridentitet eller konkret produktfel återförs till MAIN; ingen reparationsauktorisation. Kvarstående bevisgränser följer kandidaten.

---

## MAIN X – Ägarbeslut: FRI SKOG skjuts upp (2026-12-15)

Ägaren: "ja, vi skjuter upp tills kampanj är klar". [Bindande beslut](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7717795571) efter MAIN:s mottagningsgranskning #7717668099. Separat FRI SKOG är DEFERRED_BY_OWNER / OUT_OF_CURRENT_CAMPAIGN_SCOPE, inte godkänt eller permanent avskaffat. Bevara samtliga historiska FRI-original, MEL-037/040, A/B-referenser och testbevis; coda är inte FRI. Ingen FRI-implementation eller ny resursallokering. Endast separat FRI-kvalificering i tidigare HEALTH-order skjuts upp; alla övriga kampanjkrav kvarstår. Samma redan auktoriserade HEALTH XVI fortsätter på fryst DF. Ingen RD XII, merge, release eller produktändring genom detta beslut.

---

## MAIN X – HEALTH Revision III / No-FIRE native feasibility (2026-12-14)

Ägarens "ok, fortsätt" efter förslag om teknisk kvalificering auktoriserar avgränsad HEALTH-lab enligt [arbetsorder](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7716270442). Tillåt isolerade diagnostiska A1C-rebuild, D (38 exakta tabellbyten), F (endast borttagen frivillig FIRE-omstart), DF (kombinerat), bygge och emulatorprov. Bevara frysta original och all skyddad mekanik, P1/P2/Bristningen, neutral-/mixed-input-spärr, titel/meny/lösenord/RESET/progression, musik/FRI/coda. Ingen ny timer/glidbudget/soft-overlay, ny geometri, permanent RAM eller automatiskt disponerad reserv. Ingen produktintegration, RD XII, merge eller release. Resultat ska granskas av MAIN före separat nästa mandat.

---

## MAIN X – Ägarens uttryckliga FIRE-beslut (2026-12-14)

Ägaren: "Ja ingen fire knapp som startar om. Det har jag redan skrivit". FIRE får inte frivilligt starta om rummet under pusselspel, glidning eller händelselås. Tidigare väntande FIRE-beslut är avslutat; tidigare R2-snapshot och status är historiska i denna del. Bevara befintliga FIRE-funktioner utanför pusselspelet, fysisk RESET och befintlig riktnings-/neutralspärr; ingen ny mixed-input-semantik antagen. Bristningens dödliga kontakt förblir enda framtvingade rumsomstart. Exakt Revision III utan dödlig timer/glidbudget och befintlig icke-dödlig P2-linje kvarstår. [Ägarbeslut](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7716205160). Oberoende PUSSEL LOGIK-granskning accepterad på designmodell/statisk nivå med begränsningar enligt [MAIN-mottagning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7716159712). Ingen implementation, HEALTH native feasibility, RD XII, merge eller release auktoriserad genom detta beslut.

---

## MAIN X – Ägarval Revision III utan dödlig timer; oberoende PUSSEL LOGIK (2026-12-14)

Ägarens "Ok, fortsätt" efter MAIN X:s uttryckliga rekommendation att välja Revision III utan dödlig timer och gå vidare till oberoende PUSSEL LOGIK tolkas som godkännande av exakt III-kartval (f1b4f6d3fdac6d6219f49cdb77f9eb70084d0dc0), otidsbegränsade pussel, ingen dödlig P2-timer eller glidbudget. Bristningens kontakt är enda framtvingade rumsomstart; P1 konstruktiv, P2 befintlig icke-dödlig visuellt/ljudmässigt störande linje, ingen automatisk adoption av experimentell soft-overlay eller timerkod. FIRE frivillig omstart är separat olöst ägarval; ingen styrändring godkänd. Oberoende SOURCE_ONLY-granskning auktoriserad enligt [arbetsorder](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7715407697); ägaren överlämnar till separat PUSSEL LOGIK. Designvalet är inte verifierings-PASS eller mänsklig acceptans; konkret fel kan återöppna avgränsat beslut. A1C/I/II/III/PR82 frysta; ingen ny native/HEALTH, RD XII, merge eller release auktoriserad.

---

## MAIN X – Revision III begränsad mottagningsgranskning (2026-12-14)

[MAIN review](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7715292657). III SOURCE_ONLY mottagen, inte slutlig canon. MAIN reproducerade med separat koordinatgraf och Markovlösare A1C/I/II/III L133/133/135/138, hazard-aware E91696.56/91993.25/39504.80/94154.04; eventgraf 12965/12956/12541/12384 icke-terminala tillstånd, 0 säkra olösbara och 0 event bypass. 02 står för ~97.5% av II→III nettoökning; 02+15B ~86.1% av III total. Timer/glidbudget hjälper i vissa fall slumpagenten via reset; leverantörens tidmål FAIL5/15, glidmål FAIL1/15, teknik INCONCLUSIVE. MAIN rekommenderar III som ledande kandidat utan dödlig deadline eller glidbudget, befintlig icke-dödlig P2-linje; eventuell ytterligare soft-effekt och FIRE separat ägarval. Ingen mänsklig acceptans, full arkivkontroll, ny native eller oberoende rollverifikation genom denna granskning. Ägarbeslut och separat PUSSEL LOGIK kvarstår. Ingen ROM-implementation/merge/release.

---

## MAIN X – Anti-random och Andra Närvarons tidsgräns, designförsök (2026-12-14)

Ägaren accepterar upplevda återvändsgränder och svårtolkad Närvaro, vill maximera motstånd mot slumpmässigt spel, föreslår per-rum-timer där Andra Närvaron förstör rummet och förtydligar P1/P2/Bristningen som tre separata fenomen. Ägarens "Ok, låter bra. Vi försöker med det här?" tolkas som jämförande SOURCE_ONLY-försök, inte slutlig acceptans av tidsgräns eller FIRE-ändring. P1 konstruktiv; P2 osynlig glitch-/ljudnärvaro; Bristningen separat synlig dödlig kontakt. Alla säkra nåbara tillstånd ska fortsatt ha döds- och omstartsfri lösning i otidsbegränsad underliggande graf. Hård tidsgräns är uttrycklig experimentell avvikelse från tidigare kontakt-only krav, ej antagen canon. Jämför verklig tid, glidbudget och otidsbegränsad kontroll; ingen artificiell väntesvårighet. Skydda A1C, Revision I/II, PR82, rum01/15B, P1-regler, Bristningen C, P2-linje, musik, titel/FRI/coda. [Arbetsorder](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7713878506). Ägaren vidarebefordrar till PUSSELDESIGN III. Ingen native/build/product, PUSSEL LOGIK, senare fas, merge/release.

---

## MAIN IX – Revision II slutlig designmottagning (2026-12-14)

MAIN IX final Revision II SOURCE_ONLY intake, 2026-12-14. Immutable design commit b14ac800937733ee28e07aceeb28e3f953c49ecb; compare against Revision I confirms sibling branches (one commit each from exact A1C37d611642f0f6aff39724f3028f91d7220c7ca31), only three new design artifacts. Actual raw GitHub/Drive ZIP/HTML/report byte identical; ZIP1916971B SHA25655731edbc1b2df955040f6e2c61a709dc6435aeceff6c103f68d27f743ae8f1f, CRC PASS, 51/51 manifest; HTML33064B SHA2567867b54851eba85e7a868e309eac9b564598e3d1f0b6a6a43de8afe4d22483f4, report SHA256c0ead340312242510b18ab524e29ca6ad44a4dced4d1f8813c0e08f7f8b4cd01. MAIN actual local A1C SHA25674a2f4a2cfee616debcfbe57ecb72aea5944d0a249cf9c3e26c0d89885de7390 rechecked. Actual frozen Revision I archive baseline/proposal maps equal Revision II counterparts. MAIN separately implemented coordinate-based model and recomputed all settled and event-augmented graphs, exact archived edges/rays/deflection/stops/contact/distances, 47144/47076/46992 directed outcomes; 11786/11769/11748 poses; 13044/13035/12624 event states, all safe recoverable, zero event bypass in model, L133/133/135, mean room recovery10.36937/10.34714/9.74025, max27 each. Actual rerun supplier Node test_model and test_events PASS, 141212 edges, 140248 nonterminal frame edges, 192310 event commands, 1620000 idle,401 omissions,360 wins,42 passwords,45 codas,12 FIRE/reset cases. Not native. Actual 36 distinct old operands match locked ROM, table deltas exactly allowlist, bank1 24/bank3 12, no bank0/2 or new capacity. MAIN direct static occupancy and normal mask nibble equivalence720/720, 72 alternate mask pairs match ROM masks and preserve preexisting special differences, 35 protected table ranges match old ROM and disjoint from allowlist. Exact eight geometry changes vs I (02,04,05,06,09,10B,13,14B); 01/15B exact, stone/hazard locations/event fields/passwords all unchanged. No changed rule/FIRE, all 3 same A1C restart. Supplier 422 geometry search and 180 phase/27 bounds/16 template checks reported, search/browser/phase tests not independently rerun by MAIN. No ROM creation/build/emulator/human test. Static data proof not native timing/RGB. Recommendation: Revision II for final design selection, no further design campaign absent concrete defect. 02 recovery24 vs26,13 mean11.62→11.93 and hazard shortest path penalty8→4,54 vs12 optimal routes; worst27 unchanged; lower recovery and structural variety, not proof harder/funner. 1502B bounded reserve remains unallocated; actual existing path timing may differ. Owner choose/approve design and authorize separate PUSSEL LOGIK audit next (no later stage automatically); optional FIRE removal remains separate, recommend retaining A1C FIRE. Preserve A1C, Revision I, DYAD11 and PR82 draft/unmerged head2a4807612b193496eb534669199ce20634f63d70. Historical69/1184 NOT_RUN; full Stella all-TIA/exhaustive dummy bus INCONCLUSIVE. No new canon, ROM DEVELOPMENT XII, merge or release authorization.

[MAIN review](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7713177782).

---

## MAIN IX – PUSSELDESIGN II geometryrevision (2026-12-14)

Ägarens "ok" auktoriserar sista avgränsade SOURCE_ONLY geometri- och svårighetsrevisionen, inte slutlig kartacceptans. Jämför A1C, första revisionen och nytt förslag; 01 och15B oförändrade, befintlig spelmotor, musik, grafik, coda, event och lösenord skyddade. FIRE separat beslut. [Order](https://github.com/Odourman/mellanrum/blob/ccee51d573c226a5f70c420f7a8d672d7e6701bd/docs/MAIN_IX_PUSSELDESIGN_II_GEOMETRY_DIFFICULTY_ORDER_2026-12-14.md) · [Issue](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7712426531). Ingen ROM/build/emulator, senare fas, merge eller release.

---

## MAIN IX – Final puzzle revision avgränsad designmottagning (2026-12-14)

MAIN IX bounded SOURCE_ONLY intake, 2026-12-14. Design commit5535bb53e33de4d79126528b6a844bce28932931 exactly one commit ahead of A1C37d611642f0f6aff39724f3028f91d7220c7ca31, actual compare only3 design files. Actual GitHub and Drive raw ZIP/HTML/report byte identical (blobs c194dda13b4c53a9a38092faf5597b00cb4dd366 / 8ad0857b7fea0a00fe54e75a89bb5050f3bdb8df / 2c77da94e8686ec114a98e1e2374e46e2ece3f22). ZIP1090849B SHA256a5855b5af899c7355997d5c7859e4c1a2630fdff5e89f8455871964888904ad2 CRC PASS,32/32 manifest; HTML30628B SHA256b72505e29d9fca743fa164872fb6dfcb20d8ab5d8b129d7b8ff255cd65210bfe. MAIN verified actual A1C ROM16384B SHA25674a2f4a2cfee616debcfbe57ecb72aea5944d0a249cf9c3e26c0d89885de7390, all baseline maps/terrain occupancy/hazard/event fields/passwords decoded equal, all14+3 old byte operands match actual ROM and relevant symbols MapOwl F546 MapShade F555 MapDir F564 Restart F20D Tick F32E LockCount F28A. Exactly8 start tuples modified,7 rooms retained, no other map field changes. Separate MAIN coordinate-based graph implementation matched every archived settled edge incl ray/deflect/P1 stop/contact and reverse distance: baseline11786 states/47144 edges, proposed11769/47076, both L133, no dead states, initial safe35->45,fatal3->2. Separate event graph check13044/13035 states,0 dead/0 bypass under model latch/counter assumptions, not native timing proof. MAIN reran supplier JS model tests actual 94220 edges,93588 nonterminal frame-edge,1080000 idle,266 omissions,240 wins,28 passwords,30 codas. Supplier browser set_content tests reported PASS; MAIN has not rerun browser or human play, start-search/speed study not independently rerun. No new ROM/build/emulator work. Accept as candidate for owner playtest, NOT final design or implementation. Proposed improvements modest, same 133 minimum moves and worst recovery27; more opening choices not inherently harder; pendulum metric11->3 is proxy, 02 recovery26 and 15B two returns remain, no full geometry optimization. Recommend owner compares both HTML variants, if still too easy/repetitive authorize targeted geometry design before final selection; separate PUSSEL LOGIK independent audit after owner direction, no automatic implementation. Optional FIRE removal separate decision; no forced restart criterion does not by itself require removal of voluntary restart; evaluate busy/lock/input/sound timing separately, do not bundle. All reserves unallocated,14 map replacements +3 optional control operand replacements zero net new bytes planning only. A1C/DYAD11 and PR82 draft/unmerged head2a4807612b193496eb534669199ce20634f63d70 unchanged; prior historical69/1184 NOT_RUN and full bus/Stella trace INCONCLUSIVE. Owner human/design acceptance pending.

[MAIN review](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7712300351).

---

## MAIN IX – GAME DESIGN final puzzle revision (2026-12-14)

Användaren svarar "ok, fortsätt" på föreslagen designrevision efter XV-B. Auktoriserar SOURCE_ONLY design, modellanalys och offline HTML-prototyp av 15 fasta rum/tre akter, inte produktimplementation eller godkännande av nya kartor/regler. A1C låst som teknisk referens, DYAD11 fallback; 14 koder, skyddad grafik/musik/coda, ingen obligatorisk omstart utom faktisk dödlig kontakt; varje säkert nåbart tillstånd ska kunna lösas utan död/omstart. Bank1 mål256B/83 reserv, bank2 ny planeringskapacitet751B/64 reserv (595 om FD00-aligned), ingen ny permanent RAM/VBLANK/top/visible kostnad, +8 overscan mål. [Order](https://github.com/Odourman/mellanrum/blob/4e9d465ebf18d5e4dd2ef3e53657ea5eaa6c620b/docs/MAIN_IX_FINAL_PUZZLE_REVISION_ORDER_2026-12-14.md) · [Issue87](https://github.com/Odourman/mellanrum/issues/87). Ingen ROM-byggning, emulatorförsök, ROM DEVELOPMENT XII, merge eller release.

---

## MAIN IX – HEALTH XV-B återställd leverans och avgränsad resursmottagning (2026-12-14)

MAIN IX recovered HEALTH XV-B final evidence after supplier chat returned QUALIFICATION_INCOMPLETE / PUBLICATION_NOT_VERIFIED. Live actual Drive folder https://drive.google.com/drive/folders/1fhTG3VIwDpw7cYMjEH6jhUNXAXCCztEE contains supplier report/ledger/diagnostics and five archive parts. MAIN downloaded all five actual parts, exact provider SHA/size, reconstructed 81062042B ZIP SHA256 d851439bd9d21f608f5c73fb85b2a51dc3c78d0bcb97bd3a9204e20e71da772d, 16306 entries incl manifest, CRC PASS, 16305/16305 payload SHA exact, manifest SHA5425e90aa04795b63133307d7650718e29566bc67296eb93c1369d0ded908ef1. 94 embedded CI ZIP hashes/sizes and nested CRC exact to manifest SHAadd6c9aac37f1ddcc3552c8aa04ddf1957b8a5f6aac1118a759e47d80cd75bae; live CI49364571967 completed SUCCESS94/94, 94 artifacts listed. Actual archived A1C SHA74a2f4a2cfee616debcfbe57ecb72aea5944d0a249cf9c3e26c0d89885de7390 unchanged; actual canary A SHA b54536ce58c003c5055668235fa5c5d29e790262d2e666caf9943447cc79f44e, B04ada113c96278ce1d67f8aa111e13d356767e44d748bdd2e7a0f945e0d0b9aa each exactly815 bytes changed only physical2C64–2F92 bank2; negative a262f4d6c51d126ebbfbacd1fcdb4eaf1d3709b43dec09f345178303b4a4bd4a 816 changes incl2921. MAIN actual RGB archive comparison1414+1414 pairs exact, 0 delta; actual three raw range logs byte-identical, supplier parsed 14819 records/ROM, no bank2 candidate accesses; actual parsed negative vs baseline 64 candidate reads/64 PF1 values differ. Reviewed supplier static CFG/access summaries and legal index proof, not independently rerun all static analysis or native/audio/gameplay tests. Supplier G0 PASS/G1–4 PASS_BOUNDED, fresh smoke, 540 native suites, 48000 paired music frames/288000 writes per variant, 15/15 Stella routes both variants, Gopher route evidence with missing two B start JPGs and no new full video, crop metadata variation/retries disclosed. Original Drive report and ledger published by MAIN on GitHub (actual archived blob hashes match689409a53dfeaa477106ddbe40a6f3d6a9f901fd and415d9e506d7b033b3d7959a8943f921eccd98496; initially empty ledger transfer corrected and reread exact). MAIN evidence index https://github.com/Odourman/mellanrum/tree/0dc138c6466cdc7e9dd95ef2d1abb2d1b49d0bc9/reports/health_xv_b_bank2_20261214/EVIDENCE_INDEX_MAIN.json includes actual hashes/links. Publication recovery complete for report, ledger, index and archive access; no claim supplier's own publication completed before intervention. MAIN accepts 815 gross bytes FC64–FF92 as bounded qualified bank2 capacity for future planning only, 828 total bank2 incl13 disjoint, 1502 aggregate across banks; 64B advisory hold ->751 new planning budget or595 page-aligned from FD00. No allocated bytes, no new game functionality or gateways; bank1 reserve339, advised max256 with83 hold, no permanent RAM/extra visible/VBLANK/top cycles, +8 overscan advisory; 14 cycle crossbank roundtrip estimate exceeds target. Historical69/1184 NOT_RUN, full physical bus/dummy and full Stella all-TIA INCONCLUSIVE, independent/physical/human NOT_RUN. PR82 exact draft/unmerged head2a4807612b193496eb534669199ce20634f63d70, DYAD11/A1C immutable. No canary adoption. Recommend next separate GAME DESIGN source-only puzzle revision, constrained by real bank locality and current engine; await owner scope. No merge/release.

[MAIN review](https://github.com/Odourman/mellanrum/issues/86#issuecomment-7711250761).

---

## MAIN IX – HEALTH XV-B bank 2-kvalificering (2026-12-14)

Användaren begär nästa HEALTH-prompt. Avgränsad resurskvalificering av bank2 FC64–FF92 (815B), inklusive isolerade diagnostiska canary-ROM och native-prov enligt [arbetsordern](https://github.com/Odourman/mellanrum/blob/d76d712d83c206403782d4155da61ef574ecf928/docs/MAIN_IX_HEALTH_XV_B_BANK2_RESOURCE_RECOVERY_ORDER_2026-12-14.md) · [Issue](https://github.com/Odourman/mellanrum/issues/86#issuecomment-7709851627). A1C låst som laboratorieindata, inte produktadoption. Historisk kontroll69/1184 NOT_RUN kvarstår, inget undantag medges implicit. Ingen ny spelmekanik, gateway, SEAM02/03, musikändring, integration, merge eller release.

---

## MAIN IX – A1C slutlig avgränsad laboratoriemottagning (2026-12-14)

MAIN IX final intake 2026-12-14: A1C MAIN_REVIEWED / NATIVE_PASS_BOUNDED / HISTORICAL_CONTROL_NOT_RUN / OWNER_ADOPTION_AND_NEXT_SCOPE_PENDING. Exact source37d611642f0f6aff39724f3028f91d7220c7ca31, test3672f4d5e261fe3325fd48e007fc5669a362931c, evidence2615008fedcca85a5ba07df095b455186f77d007; ROM SHA25674a2f4a2cfee616debcfbe57ecb72aea5944d0a249cf9c3e26c0d89885de7390 16384B. MAIN actual Drive ROM SHA verified, prior GitHub byte diff0/0/0/110 confirmed as locked identity. Correct earlier MAIN error: actual FF82–FF8F ad8402d0fb85024c42f0ffffffff, WaitTimer10B, FF8C–FF8F 4B reserve (not5), 10B spent, supplier net23B. Report, PNG, video SHA match index; PNG GitHub/Drive actual identical. Video H264512x384 AAC174.563s, capture resampled; no subjective viewing/listening acceptance. MAIN recovered all3 Drive raw parts (part001 initial404, retry via returned canonical URL succeeded), part SHA/size exact, concatenated archive51383991B SHA2560536153be48c0055c32ce815ee7d674ae5d6319dd3a9fa9cab0f617f990bf465; CRC pass16128 entries incl manifest, manifest SHAad28f2ab85215da6978f42f0b91ee7c20d376f94180ee3fe228b7a506f2e1f39, 16127/16127 payload SHA exact and full coverage. All47 embedded CI ZIP hashes match audit and nested CRC pass, live CI47/47 success. MAIN separate archive recalculation: actual1331 lossless RGB pairs,8840 changed pixels,0 outside allowed doubled x8..15/x72..79 y203, per-case count matches. Not a fresh emulator run or independent ideal-oracle rederivation. MAIN parsed actual15 paired audio raw logs,48000 frames/ROM,288000 AUD writes per ROM exact frame/SL/CC/value/order, all score rows equal, bass1; archive native summaries/case keys recomputed270 suites,1064 fatal/367 equality,376 shields,15 negative,27000 idle,464 peak/1392 timer no underflow,116925 scoped262. Supplier G0 PASS/G1–4 PASS_BOUNDED, actual fresh smoke and build evidence supplied; no MAIN native run. Supplier 25 paired traces,40945 writes/ROM,96 timing shifts on allowed first border,24 PLAY preceding GRP zero,71 extra paired RGB544 intended/0 unexpected,12 protected modes exact; supplier natural routes both cores15/15,14 passwords, remaining technical evidence reported, not MAIN reproduced. Historical69/1184 original witness inaccessible404 raw NOT_RUN, full Stella all-TIA INCONCLUSIVE, exhaustive dummy-read coverage INCONCLUSIVE; independent Verification/Pachinko/physical/human NOT_RUN. New negative controls do not substitute for historical proof. Accept bounded lab delivery only, no unconditional all-gate closure or adoption. Recommend owner accept A1C as proposed future lab reference with explicit historical gap disposition (recover/reconstruct separately or recorded waiver of historical replay only, never mark PASS), then authorize separate bank2 FC64–FF92 815B resource qualification, not product integration. Keep DYAD11 fallback and PR82 draft/unmerged HEAD2a4807612b193496eb534669199ce20634f63d70 unchanged. No SEAM02/03, XIV-B, puzzles, merge/release authorized.

[MAIN review](https://github.com/Odourman/mellanrum/issues/86#issuecomment-7709531514) · [Supplier](https://github.com/Odourman/mellanrum/issues/86#issuecomment-7708939008).

---

## MAIN IX – HEALTH XIV-A avgränsat native-mandat (2026-12-14)

Ägaren svarar "Ja fortsätt" på föreslagen isolerad A1/SEAM-01 implementation. Exakt källbegärd PLAY-pixeldelta y203 x4..7 och x36..39 godkänd inom lab inkl guard/contact/death/won; övriga pixlar, non-PLAY, musik, C/UPC och gameplay skyddade. Lägre kostnad tillåten inom samma scope; max A1 beräknade net25 instruktionsbyte/10 sammanhängande tailbyte, ingen ny RAM/bankväxling/stackdjup. [Order](https://github.com/Odourman/mellanrum/blob/71a43531f1ca7497fd8d989a91af4a4d9be15c69/docs/MAIN_IX_HEALTH_XIV_A_NATIVE_SEAM_CLOSURE_ORDER_2026-12-14.md) · [Issue](https://github.com/Odourman/mellanrum/issues/86#issuecomment-7707373090). Ingen adoption, XIV-B, SEAM02/03, pussel, integration, merge eller release.

---

## MAIN IX – HEALTH XIV avgränsad analysmottagning (2026-12-14)

MAIN IX bounded SOURCE_ONLY intake, 2026-12-14. Actual GitHub and Drive analysis ZIP bytes compared equal, 161303B, SHA256 d07a0d34507135b520c1964e8a022491471d51b0c025012dd9820cc971d750e7, local CRC and 35/35 manifest PASS. Read report, A1 layout, resource audit, 30 trick rows, 128 RAM rows, border witness/defect inventory and annotated archived screenshots; actual DYAD11 16384B ROM read confirms bank2 FC64–FF92 815 consecutive FF bytes and bank3 FF82–FF8F 14 FF, F217–F218 FF and F223–F22F 13 zero align. Raw padding is not proof of safe reuse. A1 hand-calculated +25 instruction bytes net, 10 relocated WaitTimer bytes, 4B bank3 tail predicted, not assembled. Recommend separately authorized A1/SEAM01-only native lab, exact allowed y203 x4..7 and x36..39 geometry delta ONLY where approved mask requests it, including title=0 guarded/contact/death/won cases; require user assent before changed oracle. Particular risks: terminal pfindex increment removed in all affected modes, nonfinal row setup +2 cycles, late GRP clear requires actual legal state and latch proof, relocated WaitTimer/gateway targets/page timings; preserve all remaining RGB, audio and gameplay. Do not spend remaining reserve on unproven SEAM02 or alter protected SEAM03. 815B bank2 candidate separately assess after A1, not credited as bank1/3 capacity; 533B score padding locked. Puzzle design budget advisory max256B bank1, >=83B contingency, +8 worst overscan cycles, zero VBLANK/top/visible extra and zero new persistent RAM. Historical G ZIP inaccessible per supplier, full report retrieved; no MAIN replay of 1331 original images or full 9206-file prior archive, no new assembler/emulator execution. Source-only findings accepted bounded, not native pass or full art acceptance. DYAD11 and PR82 draft/unmerged unchanged. Stop pending owner decision on A1 lab; no other authorization.

[MAIN review](https://github.com/Odourman/mellanrum/issues/86#issuecomment-7706813486) · [Supplier](https://github.com/Odourman/mellanrum/issues/86#issuecomment-7706653722).

---

## MAIN IX – DYAD11 gemensam referens och HEALTH XIV analysmandat (2026-12-14)

Användaren avstår ytterligare ljudarbete tills vidare och bedömer speedplay som sannolik orsak till videons ljudintryck. "Ok, fortsätt" auktoriserar föreslaget SOURCE_ONLY seam-/resursuppdrag, inte native-implementation. DYAD11 fryses som gemensam teknisk referens; slutlig mänsklig/native ljudacceptans ej påstådd. [Order](https://github.com/Odourman/mellanrum/blob/44c66c8980592f16427432dd99b1e80d332d22f5/docs/MAIN_IX_HEALTH_XIV_SEAM_RESOURCE_ANALYSIS_ORDER_2026-12-14.md) · [Issue86](https://github.com/Odourman/mellanrum/issues/86). Exakt musik, C/UPC, grafikcanon, gameplay och tidigare resursåtervinning skyddas. Ingen byggning, emulatorprov, pusseländring, integration, merge eller release.

---

## MAIN IX – DYAD11 avgränsad teknisk mottagning (2026-12-14)

MAIN IX bounded intake 2026-12-14: actual M1 and DYAD11 GitHub 16384B ROM blobs compared, 1574 deltas bank0 only (operand offset1371 01→00 and score tables1792–3462), no outside delta. Direct binary decoding at pair tables1792/2048, room tables2304+64r, codebooks3264/3281/3298/3315/3352/3389/3426: 960/960 exact approved tuples. 16 candidate tree blobs compared, only music_original.inc and r3.bin changed; code prefix exact except SBC #0, BreathCode exact; publication blob same d7f59388039ba98fec245468097846ce3c66169b. Live Actions49318474100 head8c083d272826d90d9f2adb75e8d49baade4da030 completed CANCELLED, 46 success/1 cancelled audio(7) during restore, exact room08 local native substitute reported by HEALTH not MAIN-reproduced. Drive ROM/audio/video/index and four archive parts metadata match evidence index; no full archive reassembly or independent native rerun/listening by MAIN. Supplier 48000 score/bass frames, 1331 pixel pairs, 1052 sound priority, 72 changed overscan timestamps (not exact effect timing), positive previous bounds; reduced breath1194 vs2402 first-loop,826 second-loop; A/V approximate, full Stella trace INCONCLUSIVE. Accept bounded technical audition candidate only, not product or independent verification. Owner audition pending. M1 and PR82 draft/unmerged head2a4807612b193496eb534669199ce20634f63d70 remain frozen. No later scope.

[MAIN review](https://github.com/Odourman/mellanrum/issues/85#issuecomment-7704969799) · [Supplier report](https://github.com/Odourman/mellanrum/blob/858d694cd1c0592ab21305d817ea0857b32e9bf1/experiments/health_xiii_dyad11_20261214/REPORT_DYAD11.md).

---

## MAIN IX – godkänd tvåtonsmusik 1/1 och avgränsat native-lab (2026-12-14)

Ägaren accepterar den balanserade ljudmodellen ("Bra!") och auktoriserar föreslaget isolerat HEALTH XIII-lab ("Ok, Följ dina rekommendationer"). Samtliga 15 exakta rumsvariationer bevaras, bas/aktiv överstämma 1/1, basgolv1 under stark Närvaro; befintlig bruspolicy och cues bevaras, lägre brusförekomst en känd risk. [Order](https://github.com/Odourman/mellanrum/blob/c912bdb9eaf76e0bb75c96a29f8c65c7af172743/docs/MAIN_IX_HEALTH_XIII_BALANCED_DYAD_NATIVE_LAB_ORDER_2026-12-14.md) · [Issue85](https://github.com/Odourman/mellanrum/issues/85#issuecomment-7702729209). M1/V6/C/UPC och PR82 frysta; ingen produktionsintegration eller senare fas.

---

## MAIN IX – gles tvåtonsmusik med 15 individuella variationer (2026-12-14)

Användaren upplever M1 fortfarande som rörig och godkänner ett försök med långsamma tvåtonsvoicings, under förutsättning att rumsvariation kvarstår. [SOURCE_ONLY-order](https://github.com/Odourman/mellanrum/blob/3d334744f381920879045ccbb8e1120163c90d2a/docs/MAIN_IX_GRAPHICS_AUDIO_III_MINIMAL_DYAD_SCORE_ORDER_2026-12-14.md). Samma harmoniska grund, 72 BPM, ingen aktiv melodi, variation genom statiska ackordtoner, register, klang och pauser. M1 och tidigare frysta kandidater skyddas. Lyssningsprov före separat native-mandat. Ingen produktionsintegration.

---

## MAIN IX – M1 avgränsad teknisk mottagning (2026-12-14)

HEALTH XIII:s M1-leverans accepteras inom volymuppdragets scope. MAIN jämförde faktiskt båda GitHub-ROM:ernas 16384 byte och full music_original.inc: exakt 20 godkända 02→01 på offset3389,3390,3392–3409, paus oförändrad, övriga byte och ljudkälltext identiska. Live CI15/15 och Drive metadata kontrollerade. [Rapport](https://github.com/Odourman/mellanrum/blob/54834858e641bb2b7f9116cb025f0e7914010a9e/experiments/health_xiii_v6_m1_20261214/REPORT_M1.md) · [Issue85](https://github.com/Odourman/mellanrum/issues/85#issuecomment-7694299917). M1 skyddas som separat lyssningskandidat; ägarens konstnärliga godkännande och full V6/M1-intag kvarstår. Ingen senare fas, produktion eller release auktoriserad.

---

## MAIN IX – melodivolym 1 på B+ V6 (2026-12-14)

Användaren upplever melodistämman som för hög och godkänner MAIN:s förslag med "Ok, fortsätt". Endast ScoreV1:s 20 värden $02→$01; befintlig paus och $01 bevaras. Bas, brus, cues, tondata, grafik, regler, titel/coda oförändrade. Separat HEALTH XIII-lab V6-M1, inte ändring av fryst V6. [Order](https://github.com/Odourman/mellanrum/blob/7f4e506effde98910552c7225471f64ae4837ee7/docs/MAIN_IX_HEALTH_XIII_MELODY_VOLUME_CORRECTION_ORDER_2026-12-14.md) · [Issue85](https://github.com/Odourman/mellanrum/issues/85#issuecomment-7693561147). Aktiveras genom ägarens överlämning. Ingen senare fas eller produktionsintegration.

---

## MAIN IX – musik och uthållig andra Närvaro till HEALTH XIII (2026-12-14)

Användaren: "bra, fortsätt" efter MAIN IX:s mottagningsgranskning och preliminära val. Tolkas som avgränsat isolerat native-labmandat, inte slutlig mänsklig konstacceptans eller produktion. Fifteen Room Score, vågmodellen, B+ andningsbrus prioriterat och B jämförelse. Musiken fortsätter; brus underordnat. Bristningen C, UP-Ccompact, resursåtervinning, titel/coda, regler, gamla styrspärrar och P1-hastighet skyddas. [Arbetsorder](https://github.com/Odourman/mellanrum/blob/642f4ed67f6b7c519ed640cc55397d7495de7bf2/docs/MAIN_IX_HEALTH_XIII_SCORE_AND_SUSTAINED_PRESENCE_ORDER_2026-12-14.md), [Issue85](https://github.com/Odourman/mellanrum/issues/85); aktivering genom ägarens överlämning. B får inte automatiskt ersätta B+ som slutlig design. Ingen seam/pusselrevision, produktionsintegration, merge eller release.

---

## MAIN VIII – Andra Närvaron: längre, avsiktligt upplevd störning (2026-12-14)

Användaren: "Andra närvaron borde vara till och med ännu längre, annars tror man bara det är en bug." GRAPHICS/AUDIO III:s rollövertagande accepteras. [Tillägg till musikordern](https://github.com/Odourman/mellanrum/blob/1508b64e79167661440b6a7398a1fdb88a813f2a/docs/MAIN_VIII_GRAPHICS_AUDIO_III_SUSTAINED_PRESENCE_ADDENDUM_2026-12-14.md) öppnar SOURCE_ONLY-design av längre, tidigare och sammanhängande visuella/ljudmässiga intrång; MAIN:s 5–20s och sen uthållig närvaro är förslag, inte slutligt godkända tidsvärden. Ingen förlängd styrspärr eller tvångsväntan. De tidigare kvalificerade grafiska uttrycken, Bristningen C, resursåtervinning, regler och coda skyddas. Notbilder återfunna (8) och paketerade privat för användarens överlämning, ingen publik kopia. Ingen ROM-implementation.

---

## MAIN VIII – musikvariation per rum före seam-arbetet (2026-12-14)

Användaren vill granska musiken innan nästa grafikfas och beställer prompt till GRAPHICS/AUDIO. Bindande krav: F-dur/D-moll, 72 BPM, 4/4, Fadd9, Dm7, Bb6, Bb, Csus4, C samt enstaka F-moll. Användarens Twin Peaks-notbilder är analysreferens för 15 originalvariationer, inte mandat att kopiera melodier. [Designorder](https://github.com/Odourman/mellanrum/blob/0b6f3e839a6b62aa3d21d38a054da77bec5a8b30/docs/MAIN_VIII_GRAPHICS_AUDIO_ROOM_SCORE_VARIATIONS_ORDER_2026-12-14.md). SOURCE_ONLY, lyssningsprov före native-beslut. Befintlig avslutning, Bristningen C, UP-C kompakt, resursåtervinning och spelregler skyddas. Seam- och pusselarbete skjuts upp. Ingen ROM-ändring/integration/release.

---

## MAIN VIII – UP-C kompakt: avgränsad pixelkorrigering godkänd (2026-12-14)

Användaren: "ok, fortsätt" som svar på MAIN:s föreslagna korrigeringsmandat. HEALTH XII får slutföra avgränsad same-art native-korrigering av de rapporterade felen i 11B/14B och återstående regressioner. [Bindande order](https://github.com/Odourman/mellanrum/blob/1f7b92baa8dc09c25606ed89168b1ff53e724de5/docs/MAIN_VIII_HEALTH_XII_UP_CCOMPACT_PIXEL_CLOSURE_ORDER_2026-12-14.md). Bristningen C och UP-C kompakt samt resursåtervinningen skyddas; ingen sänkt pixeltröskel, automatisk reservdesign eller senare generell seam-/pusselrevision. Aktiveras genom användarens överlämning. Ingen produktionsintegration, merge eller release.

---

## MAIN VIII – UP-C kompakt till HEALTH (2026-12-14)

Användaren: "Ok, fortsätt" efter rekommendationen att kvalificera UP-C kompakt på exakt Bristningen C-bas. MAIN tolkar detta som val av design för avgränsat isolerat HEALTH-laboratorium, inte slutlig konstnärlig acceptans i native eller produktionsintegration. [Arbetsorder](https://github.com/Odourman/mellanrum/blob/82ee8b6e3cdfd97fafa2d3ffca6717ea8f3697f2/docs/MAIN_VIII_HEALTH_XII_UP_CCOMPACT_FEASIBILITY_ORDER_2026-12-14.md). Bristningen C och resursåtervinningen skyddas; inga automatiska reservvarianter. Befintliga åtta händelser, spelregler, P1, omstarter, musik och coda bevaras. PR82 och C-lab frysta. Ingen senare etapp, merge eller release auktoriserad.

---

## MAIN VIII – Bristningen C skyddas, andra Närvaron nästa (2026-12-14)

Användaren: "ok, fortsätt. Men kom ihåg C". MAIN tolkar fortsättningen som godkännande av nästa avgränsade konstnärliga designuppdrag, inte native- eller produktionsimplementation. Bristningen C och HEALTH XII:s resursoptimering ska bevaras i vidareutvecklingen och senare integration; exakt C-källcommit ef2e27cf407e1566a440d11a0685af1ab0eb6720, ROM SHA256543b459718c8c5f28ae13a8c073ecbfd416e1f44bde3218bee438439f1e14be1. Ingen återgång till äldre PR82 som utvecklingsbas. [Ny designorder](https://github.com/Odourman/mellanrum/blob/3ac449e4c81641a72706f6b707cf0ea21d89ee2c/docs/MAIN_VIII_UNSEEN_PRESENCE_DESIGN_ORDER_C_BASE_2026-12-14.md). PR82 och C-lab förblir frysta; ingen ny ROM, merge eller release.

---

## MAIN VIII – Bristningen C först (2026-12-13)

Användaren: "Ok, ändra så att c är förstahandsvalet." C är nu förstahandsval och ersätter tidigare D-först. D skjuts upp; ingen automatisk reservvariant. Kod- och resursrevisionen kvarstår. [Reviderad HEALTH-order](https://github.com/Odourman/mellanrum/blob/cc7e9d5147e46686f53cddad2548e72e56a8f2f3/docs/MAIN_VIII_HEALTH_RESOURCE_RECOVERY_AND_RUPTURE_C_ORDER_2026-12-13.md). Isolerat laboratorium endast efter användarens överlämning; ingen produktionsimplementation, merge eller release. PR82 fryst.

---

## MAIN VIII – Bristningen D först, C reserv (2026-12-13)

Användaren: "Jag tycker helst D, men C får duga om vi har lite plats." D är prioriterad konstnärlig riktning, C accepterad reserv om resurserna inte räcker. MAIN:s tidigare B/A-rekommendation är inte längre styrande; inget ägargodkännande av B/A som reserv. [Förberedd HEALTH-order](https://github.com/Odourman/mellanrum/blob/e905d6c3e9e029eae77c77e440cf7b69c5b3e919/docs/MAIN_VIII_HEALTH_RESOURCE_RECOVERY_AND_RUPTURE_D_C_ORDER_2026-12-13.md) kombinerar riktad kod/resursrevision med isolerad D/C-feasibility. Aktiveras genom att användaren överlämnar ordern; ingen produktionsimplementation, merge eller release. PR82 fryst.

---

## MAIN VIII – Närvarons hastighet bevaras, Bristningen prioriteras (2026-12-13)

Användaren: "Ok, låt närvaron vara lika snabb som den är nu. Prioritera hotet". P1:s befintliga patrullregel, animationshastighet och rörelsetiming bevaras. Tidigare snabbare alternativ är inte längre beställda. Bristningens visuella animation prioriteras före övrig designrevision. [Avgränsad source-only arbetsorder](https://github.com/Odourman/mellanrum/blob/63df844cd066a8af54121d56fbac455a844e466c/docs/MAIN_VIII_RUPTURE_PRIORITY_DESIGN_ORDER_2026-12-13.md). Fast logisk farocell och tidigare accepterad A bevaras; ingen literal eld, ingen ny oförutsägbar kollisionsregel. Övriga förbättringsmål kvarstår utan ny implementationsauktorisation. PR82 fryst; RD XII standby.

---

## MAIN VIII – samordnad designrevision, avgränsat godkännande (2026-12-13)

Efter diskussion om tydligare osynlig Närvaro, snabbare konstruktiv Närvaro, ryckigare abstrakt Bristning, horisontella grafikavbrott och svårare varierade pussel svarade användaren "Ok, låter bra. Fortsätt". MAIN tolkar detta som klartecken för source-only design och genomförbarhetsanalys, inte godkännande av specifika nya kartor/patrullregler eller ROM-implementation. Användarens krav: ingen nödvändig lokal omstart annat än faktisk farokontakt. Bevara avslutningens nuvarande synliga och musikaliska förlopp; användaren berömde slutet. [Avgränsad arbetsorder](https://github.com/Odourman/mellanrum/blob/1fb43f17b7c02442c41c6fb7d5d9842980f13fb5/docs/MAIN_VIII_PRESENCE_REVISION_DESIGN_FEASIBILITY_ORDER_2026-12-13.md). PR82 förblir fryst, RD XII standby. Ingen ny native-lab-, implementations-, merge- eller releaseauktorisation.

---

## MAIN VIII – användarbeslut om Närvarons sammansmältning (alternativ A) – 2026-12-13

Efter att ha sett faktiska POLISH/Stella-bilder, diskuterat alternativ A och fått förklarat att den synliga Närvaron fortfarande rör sig och påverkar pusslet enligt oförändrade regler, svarade användaren "ja" på MAIN:s rekommendation att behålla effekten. MAIN tolkar detta i sitt omedelbara samtalssammanhang som acceptans av alternativ A: den synliga Närvarons visuella sammansmältning med Bristningen bevaras som en avsiktlig surrealistisk egenskap. Det är en konstnärlig acceptans av en känd begränsning, inte ett påstående om universell maskkontrast eller människotestad läsbarhet. Uppmätt sämsta kontrast är 1/79 maskpixlar i dokumenterade överlapp; ingen faktisk avaktivering, rörelseändring eller ändrad kollisionsregel. Se [MAIN:s granskning](https://github.com/Odourman/mellanrum/blob/1a82075ecc0df7c35e3bc04930926439f21f4caa/docs/MAIN_VIII_HEALTH_XI_FINAL_INTAKE_AND_CONTRAST_DECISION_2026-12-13.md) och [HEALTH XI:s slutbevis](https://github.com/Odourman/mellanrum/issues/78#issuecomment-7678114787).

Ingen kontrastkorrigering eller ny renderer beställs. MAIN avslutar HEALTH:s öppna laboratorieutredning med accepterad avgränsad teknisk evidens och denna uttryckliga konstnärliga kompromiss. POLISH (SHA256 82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe) samt CONTROL, FAST PREP och CODA262 förblir frysta. Övrig konstnärlig och musikalisk slutacceptans, mänsklig spelbarhetsbedömning, separat ROM DEVELOPMENT-mandat, oberoende Verification/Pachinko, fysisk hårdvarukvalificering och releasebeslut återstår. Inget nytt implementationsmandat, ingen FRI-etapp, produktionsintegration, cutover, merge eller release följer av detta beslut.

---

## MAIN VIII – HEALTH XI, avgränsad slutbearbetning – 2026-12-13

Användarens "ok, fortsätt" direkt efter rekommendationen om HEALTH XI tolkas som mandat för en isolerad laboratorieimplementation och teknisk kvalificering enligt [bindande arbetsorder](https://github.com/Odourman/mellanrum/blob/4d1392e03c516a946b61562ab71837139a122d9e/docs/MAIN_VIII_HEALTH_XI_FINAL_ARTISTIC_POLISH_AND_TECHNICAL_CLOSURE_ORDER_2026-12-13.md). Palett A, exakt 11 kantmaskbyten och progressiv 36f upplösning prövas; två CH1-tonbyten och eventuell Fm-profil jämförs separat. Bristningens geometri och CODA262:s coda behålls i denna kandidat, inte automatiskt slutligt konstnärligt godkända. Ingen ny renderer, bred design, FRI-etapp, produktionsintegration, cutover, merge eller release. CONTROL/FAST PREP/CODA262 och skyddade PR-versioner förblir frysta.

---

## MAIN VIII – konstnärlig granskning – 2026-12-13

Användaren klargjorde att föregående bildbeställning gällde WRONG TRACK!, inte MELLANRUM, men valde att fortsätta den konstnärliga granskningen av MELLANRUM. Efterföljande "Ok, fortsätt" tolkas som mandat för avgränsad granskning och konstnärliga förslag enligt [arbetsordern](https://github.com/Odourman/mellanrum/blob/6fc39b0bc29dda789c2fb03651d4ed7287765720/docs/MAIN_VIII_ARTISTIC_FINAL_POLISH_REVIEW_ORDER_2026-12-13.md). Inte acceptans av geometrisk Bristning, inte nytt native-mandat. CODA262 förblir fryst, renderingskampanjen avslutad. Inga ändrade spelregler eller andra projektbeslut.

---

## MAIN VIII – riktad hybridrenderer, alternativ B – 2026-12-13

Användarens "ok, fortsätt" direkt efter MAIN:s rekommendation av alternativ B tolkas som godkännande av ett avgränsat isolerat native-laboratorieuppdrag för Bristningens renderer. [Bindande arbetsorder](https://github.com/Odourman/mellanrum/blob/79417de0333bb14eac51fb0fd18fc2863f3a8dd2/docs/MAIN_VIII_HEALTH_X_HYBRID_RUPTURE_RENDERER_ORDER_2026-12-13.md). CODA262, FAST PREP, CONTROL och skyddade PR-versioner förblir frysta. Ingen acceptans av befintlig geometrisk Bristning, ingen bred kampanjombyggnad, FRI-etapp, produktionsintegration, cutover, merge eller release. HEALTH X är arbetsorderns föreslagna namn, inte en automatiskt skapad chatt. Konstnärliga kompromisser och senare steg kräver separat ägarbeslut.

---

## MAIN VIII – 10B och GRAPHICS/AUDIO – 2026-12-12

Användarens "Ok, ge mig prompten åt graphics" som svar på MAIN:s föregående rekommendation tolkas som acceptans av cell34 i 10B (övriga14 behålls inför praktiskt prov) och nästa konstnärliga uppdrag. [Arbetsorder och explicit design-delta](https://github.com/Odourman/mellanrum/blob/432693b6347c1abf7071ecd7d5672f6b7c2056d9/docs/MAIN_VIII_GRAPHICS_AUDIO_RUPTURE_LIBERATION_ORDER_2026-12-12.md). Originalkontrakt och gamla modellresultat för cell29 bevaras; reviderat orakel och berörda vittnen måste kvalificeras före native-integration. Föreslagen kort perceptibel restsignal för icke-blockerande intrång prövas inom konstnärligt scope utan ny kontrollåsning. Kampanj först, FRI separat/valfritt. Ingen ROM-implementation, HEALTH-aktivering, cutover eller release.

---

## MAIN VIII – huvudkampanj prioriteras framför FRI SKOG – användarbeslut 2026-12-12

Användaren: "Vi kan offra upp fri skog om det behövs. Huvud spelet är viktigast. Sedan kan vi bestämma hur fri skog ska vara, eller om det ens ska vara."

Bindande prioritering: huvudkampanjens spelmässiga, konstnärliga och tekniska kvalitet har företräde. Den tidigare planeringsreserven för FRI SKOG (1248 B, inklusive 96 B i bank 3) är inte längre ett obligatoriskt resurskrav för kampanjens framtida kvalificering. Resurser får planeras för huvudkampanjen först; FRI SKOG kan förenklas, skjutas upp eller utgå efter separat ägarbeslut när den faktiska resursbilden är känd. Detta är inte ett definitivt borttagningsbeslut. Bevara frysta referenser och tidigare FRI-underlag; inga produktändringar, radering, ändrad hårdvarugräns, ny implementation, specialistaktivering, cutover eller release härmed. Övriga skyddade kampanjkrav och granskningsgrindar kvarstår.

---

## MAIN VII Bristningen, två Närvaror och befrielsen – designintag 2026-12-12

[MAIN review](https://github.com/Odourman/mellanrum/blob/50498e01d98bed74d5b242017a41ad067d333800/docs/MAIN_VII_RUPTURE_DESIGN_INTAKE_AND_INDEPENDENT_GATE_2026-12-12.md). Matematiskt underlag accepterat med avgränsning, exakta15 faropositioner/36f död/8 intrång/1200f coda/ny F-durkomposition rekommenderas som granskningsförslag, inte slutlig canon. Logiskt centruminträde måste göras visuellt begripligt; 162 P1-överlapp kräver läsbarhetsbevis. Ingen fysisk pixelkontakt- eller ljudacceptans. PUSSEL LOGIK nästa separat aktiverade uppdrag, GRAPHICS/AUDIO därefter, HEALTH separat. Ingen ROM, FRI, cutover eller release.

---

## MAIN VII musik och abstrakt fara – användarförtydligande 2026-12-12

Användaren anger F-dur som musikaliskt centrum med d-mollpassager, ca72 BPM/4/4, F/Dm/Bb/C och lånat Fm, Twin Peaks-inspirerad harmonik. Bokstavlig eld avvisas uttryckligen. [Bindande konstnärligt förtydligande och designaddendum](https://github.com/Odourman/mellanrum/blob/ce7b44507e665dbd818fb076d3d7df287f2b9b8a/docs/MAIN_VII_MUSICAL_DIRECTION_AND_ABSTRACT_HAZARD_CLARIFICATION_2026-12-12.md). Befintlig Music B D-F-Bb-C-basgång skyddad som referens; exakt nytt arrangemang ej beslutat. Faran är fortsatt kontaktletal även vid passage, men ska gestaltas abstrakt, inte som skogsbrand. "Bristningen" endast MAIN-förslag. Ingen ROM-ändring eller ny aktivering.

---

## MAIN VII nya konstnärliga inriktningen – 2026-12-12

Användaren föredrar Glöden som farlig punkt även vid passage, bekräftar att synlig och äldre osynlig Närvaro ska samexistera, och accepterar den föreslagna spektakulära avslutningens inriktning. [Samlat designunderlag](https://github.com/Odourman/mellanrum/blob/aef6295be2695fa879571cca19d787ec20592059/docs/MAIN_VII_EMBER_UNSEEN_PRESENCE_AND_CODA_DESIGN_GATE_2026-12-12.md). Exakta faropositioner, kontaktsemantik, intrång och codaoriginal återstår; ingen ny implementation eller slutligt artgodkännande. CONTROL fryst, äldre DAMAGE ej adopterad, FRI separat.

---

## MAIN VII slutlig native-skogjämförelse – intag 2026-12-12

[MAIN:s reproducerade granskning](https://github.com/Odourman/mellanrum/blob/a58309ff52d38f5b13096418becdf3d53cc23a31/docs/MAIN_VII_FINAL_NATIVE_FOREST_INTAKE_2026-12-12.md). Accepterar teknisk jämförelse avgränsat och behåller exakt CONTROL. B/C avråds, C2 diagnostisk reserv, inte ny slutgrafik. Sammanfogningar0/26/261/0 reproducerade från arkiverade Stella-bilder; ljudfiler exakt lika. Föreslår avsluta fyrabitars kosmetiska studier; konstnärlig slutacceptans och eventuell ny arkitektur kräver ägarbeslut. FRI SKOG nästa separata designfråga; äldre MEL-037/040 ska förenas med nuvarande kampanjmeny. DAMAGE fortsatt experiment. Ingen ny implementation eller release.

---

## MAIN VII skogsarkitektur – intag 2026-12-12

[MAIN:s faktiska modellgranskning och förberedd order](https://github.com/Odourman/mellanrum/blob/2425cd2127eaf778b94eead2ab5e54bbe94867c9/docs/MAIN_VII_FOREST_ARCHITECTURE_INTAKE_AND_NATIVE_GATE_2026-12-12.md). SOURCE_ONLY accepterad, P:s interna träd inte konstnärligt godkända (186/81 beräknade sammanfogade rasterradsförekomster). P perimeter-only och full P föreslås som avgränsade diagnostiska jämförelser mot fryst CONTROL. Q/R eller ändrad geometri kräver nytt beslut. Skademekanik REVISE, DAMAGE fryst, ingen WARNING-implementation. Separat aktivering krävs; ingen ROM, cutover eller release.

---

## MAIN VII oberoende skadegranskning – intag 2026-12-12

[MAIN:s reproduktion](https://github.com/Odourman/mellanrum/blob/83c14221fae46656e95ce179de7a028dc0eeb4ec/docs/MAIN_VII_INDEPENDENT_DAMAGE_AUDIT_INTAKE_2026-12-12.md). Accepterar PUSSEL LOGIK:s REVISE: matematisk modell godkänd, inte styrkt spelmässigt mervärde. CONTROL kvar som referens, DAMAGE fryst experiment. Omedelbar skada avråds. Ingen ny kartrevision; lokal feedback och praktisk jämförelse endast efter separat auktorisation. Ingen slutlig regeländring, ROM eller senare etapp.

---

## MAIN VII oberoende skadegranskning och renderingsstudie, 2026-12-11

Användaren accepterar fortsatt arbete ("ok, fortsätt"). [Förberedda parallella arbetsorder](https://github.com/Odourman/mellanrum/blob/c2248a0f1c74982226d85803f931418ade1f9314/docs/MAIN_VII_INDEPENDENT_DAMAGE_AND_FOREST_ARCHITECTURE_GATE_2026-12-11.md): PUSSEL LOGIK granskar exakt DAMAGE oberoende; GRAPHICS/AUDIO undersöker alternativa TIA-renderingsprinciper och lokal varningsfeedback utan ROM-ändring. CONTROL/DAMAGE frysta; ingen slutlig skaderegel eller konstnärlig kompromiss godkänd. HEALTH senare separat, FRI separat, ingen release.

---

## MAIN VII CONTROL/DAMAGE – intag 2026-12-11

[MAIN review](https://github.com/Odourman/mellanrum/blob/a6861a19c27b69382add998657e06f280a3950c6/docs/MAIN_VII_POLISH_CONTROL_DAMAGE_INTAKE_2026-12-11.md). CONTROL och DAMAGE accepteras endast som avgränsade frysta laboratoriekandidater; CONTROL arbetsreferens för harmoniskt ljud, DAMAGE experiment utan canonändring. Egen modell och faktiska ROM-data verifierade. Skog och glänta fortfarande otillräckliga; röd helskärmsvarning avråds, lokal ugglefeedback föreslås ej godkänd. Ägarens spel/ljudbedömning och separat oberoende skadegranskning rekommenderas före ytterligare arbete. Ingen senare aktivering, FRI, cutover eller release.

---

## MAIN VII konstnärlig och harmonisk slutpolering – förberett lab, 2026-12-11

Användaren frågar efter hot mot ugglan och ursprunglig tonart, och svarar "ok fortsätt" på föreslagen labbinriktning. [Avgränsad HEALTH-order](https://github.com/Odourman/mellanrum/blob/357435c10b61cbd0f05a9e12c5450ef278516ba7/docs/MAIN_VII_FINAL_ARTISTIC_HARMONIC_POLISH_LAB_2026-12-11.md). Musik B:s CH0 skyddas, CH1 harmoniska effekter prövas; skada vid två konsekutiva kontakter endast experiment, ingen ändring av godkänd grundregel eller slutlig canon. Bevara 15 kartor/14 koder, U3, grå sten och svart Närvaro. Fryst Integrated kvar. Ingen senare etapp, FRI eller release aktiverad.

---

## MAIN VII integrerad kampanj – mottagningsgranskning 2026-12-11

[MAIN:s faktiska granskning](https://github.com/Odourman/mellanrum/blob/e6df77eaccad3ae72e1e7f26a4fd8c0dbb9ed95b/docs/MAIN_VII_INTEGRATED_CAMPAIGN_INTAKE_2026-12-11.md). Accepterar tekniskt avgränsad laboratoriekandidat på exakt SHA 94788af5eded164d0844c70fbe6cad025d355633b6e2dbe5a9853dfd7b3aa696, fryses. HEALTH rapporterar uttrycklig aktivering av laboratorieordern. Ingen ny ägaracceptans av grafik, förändrad centergeometri eller slutprodukt antas. Mänskligt spelprov och FRI SKOG separat; ingen senare etapp aktiverad. Ingen produktionsövergång, merge eller release.

---

## MAIN VII fast kampanj – designintag, 2026-12-11

[MAIN:s granskning](https://github.com/Odourman/mellanrum/blob/99dbd824a4eed15943180663962295b604ebc3e1/docs/MAIN_VII_FIXED_CAMPAIGN_INTAKE_AND_COORDINATED_HEALTH_ORDER_2026-12-11.md). Exakt15 kartor och14 koder rekommenderas efter egna modellkontroller och PUSSEL LOGIK:s oberoende granskning. Ägarens tidigare övergripande inriktning kvarstår, men överlämnad beslutstext är uttryckligen ett förslag och inte utfärdad auktorisation. Samordnad HEALTH-order förberedd, kräver exakt ägargodkännande och separat aktivering. Ingen implementation, FRI SKOG eller release.

---

## MAIN VII svart Närvaro och skogsram – grafikintag, 2026-12-10

[MAIN:s faktiska modellgranskning](https://github.com/Odourman/mellanrum/blob/a0ea373c92dba8b120bc9137c6c00c93a516d947/docs/MAIN_VII_BLACK_PRESENCE_FOREST_FRAME_INTAKE_2026-12-10.md). Svart negativ P1 godtagbar konstnärlig arbetsriktning, F2 fyrsidig ram målbild men inte slutgodkänd eller native-kvalificerad. F1 för ofullständig. F2 har10702 dekorationspixlar i aktiva cellområden över23 modeller; 1111 avser redan upptagna hela cellfotavtryck. Enpixelmask/free RGB ej direkt PF. Bevara grå sten/U3/Music B/logisk geometri. Samordna med redan godkänd riktning fasta15 rum/fyrsiffriga koder/inga poäng, exakt banurval väntar. Ingen implementation aktiverad.

---

## Användarbeslut – fasta banor och fyrsiffriga bankoder, 2026-12-10

Efter diskussionen om fasta banor utan poäng och invändningen mot svårnedskrivna symbolkoder accepterar användaren fyrsiffriga numeriska bankoder ("Ja, låter bättre."). MAIN tolkar detta i sitt sammanhang som godkänd inriktning:15 fasta rum/3 akter, inga poäng/rekord/randomisering, fri lokal omstart, bankod för nästa rum. Exakt karturval, kodvärden och UI-kontrakt återstår. [Förberedd PUSSELDESIGN-order](https://github.com/Odourman/mellanrum/blob/c3a3c35dbd17fc62b610a97f67f61699b8333866/docs/MAIN_VII_FIXED_CAMPAIGN_PASSWORD_DESIGN_ORDER_2026-12-10.md). Tidigare R3/G1 frysta som historiska referenser; ingen implementation eller senare specialist aktiverad.

---

## Användarens visuella beslut och förslag om progression, 2026-12-10

Användaren accepterar svart negativ Närvaro och återinförd skogsram. Grå sten, U3, Music B och godkänd kartgeometri skyddade. Användaren föredrar antingen poäng med randomisering eller fasta banor med kod; MAIN rekommenderar 15 fasta rum med bankoder och utan poäng. Exakt banval och lösenordsmodell ännu inte uttryckligen godkända; befintlig R3-poäng/256-kodcanon ändras inte genom förslaget. [Förberedda arbetsorder och designförslag](https://github.com/Odourman/mellanrum/blob/a72d1cdedea8086e8e0a8008a8857b39d959633b/docs/MAIN_VII_BLACK_PRESENCE_FOREST_FRAME_AND_PROGRESSION_GATE_2026-12-10.md). Ingen implementation aktiverad.

---

## MAIN VII G1 native färgintag, 2026-12-10

[MAIN:s faktiska granskning](https://github.com/Odourman/mellanrum/blob/7bbdb4eebe315a89c837a55924c622162a91acb7/docs/MAIN_VII_G1_NATIVE_COLOR_INTAKE_2026-12-10.md). G1 SHA256 da784d0b1ced1f69493398c03a39433e881ce55bff0e0f26c6dbd36ee4ce81cf accepteras som fryst integrerad laboratoriekandidat. Grå sten och gröna barrträd samtidigt tekniskt godkänt i avgränsade statiska prov, inte slutlig grafikacceptans. MAIN reproducerade46 bildjämförelser/1413120 färgklockor,46 arkiverade COLUPF-spår/9936 skrivningar/123128 terrängfärgklockor utan avvikelse; bank0–2 och U3-masker exakt G. Två lokala trädtrimningar, ljus kontur-Närvaro och coda ej ägargodkända; gläntan fortfarande svag. Rekommendera ägarens faktiska video-/spelbedömning före separat aktivering av eventuell riktad polering eller dynamisk kvalificering. Ingen produktionsövergång eller senare specialistaktivering.

---

## MAIN VII Track B godkänd källrekonstruktion, 2026-12-10

[MAIN:s faktiska reproduktion](https://github.com/Odourman/mellanrum/blob/1fafb6d375f203d88cb7e36c32500e55b6bac79f/docs/MAIN_VII_TRACK_B_ACCEPTANCE_AND_G1_COLOR_GATE_2026-12-10.md). Rekonstruerad underhållbar Visual G-källa be54c503b259da5d7a7f42f185ee339379b4b055, publication6c46feee0427023582128da8877538b531771365, accepteras för nästa isolerade lab. MAIN två rena DASM-byggen exakt G SHA256 29f7e97d9c5ad1a510530d07a1abed835b529126c5c2c6bdf3212716e882a25d, faktisk SMOKE_PASS, generator/dataaudit PASS. Originalförfattarens symboler saknas fortfarande; funktionell rekonstruktion, inte originalåterfynd. Källgrinden stängd, G1 färglab redo för separat ägaraktivering enligt tidigare arbetsorder. Grå/icke-grön sten och gröna träd, U3/Music B/R3 skyddade. Ingen slutlig artacceptans, ny ROM, produktionsövergång eller senare specialistaktivering.

---

## MAIN VII grå sten – grafikintag, 2026-12-10

[MAIN:s faktiska granskning](https://github.com/Odourman/mellanrum/blob/a8e5ee26e87f848f693b33400cf2b38603f1ac70/docs/MAIN_VII_NEUTRAL_STONE_INTAKE_AND_COLOR_FEASIBILITY_GATE_2026-12-10.md). G1 uppfyller icke-grön sten i modellen och rekommenderas som arbetsoriginal, ej slutligt konstnärligt godkänd. G2 glöd frivillig och okvalificerad. 18/23 kartor,234/299 stenrader med färgkonflikt reproducerade från PF-data. Kräv separat native färgprov efter HEALTH:s underhållbara G-källrekonstruktion och uttrycklig aktivering. Ingen ändrad R3-mekanik, U3/Music B, ROM/HTML eller senare etapp.

---

## Användarbeslut – stenens färg, 2026-12-10

"Stenen ska inte vara grön... Det fungerar inte." Bindande färgkrav i alla akter och tillstånd. Sten i glänta och exakt landningsregel bevaras. Neutral grå sten är MAIN:s rekommendation, inte godkänd exakt färg. [A30-intag och förberedd rättningsgrind](https://github.com/Odourman/mellanrum/blob/d7d410d65029fcfcfa4a31430db6e609ddc43d94/docs/MAIN_VII_A30_INTAKE_NON_GREEN_STONE_GATE_2026-12-10.md). A30/A5 ej slutgodkända; delad COLUPF och native-kapacitet måste lösas. Ingen implementation auktoriserad.

---

## MAIN VII riktat grafikintag, 2026-12-09

[MAIN:s faktiska granskning](https://github.com/Odourman/mellanrum/blob/d2ccfaa541b6078b9adfbf462ecef470d71a8d28/docs/MAIN_VII_TARGETED_ART_INTAKE_AND_CORRECTION_GATE_2026-12-09.md). Grafikpaketets integritet och 69 statiska kartkontroller godkända i modell, A endast rekommenderad arbetsreferens. B/C har osynlig Närvaro i angivna akter; GitHub A-export har51/60 ogiltiga W-byte, ZIP korrekt. Ingen slutlig artacceptans. Begär avgränsad rättning efter separat aktivering, förbättra träd/sten/skugga; bevara godkänd sten-i-glänta-inriktning, U3/Music B/R3. HEALTH källrekonstruktion separat. Ingen HTML-/ROM-integration eller senare etapp aktiverad.

---

## Användarbeslut – stenen i gläntan / MAIN VII, 2026-12-09

"Jag accepterar korrigeringarna, särskilt att stenen ska bevaras som centralt motiv och placeras i en gläntlik målgestalt." Godkänd konstnärlig inriktning inom R3: stenen behåller exakt befintlig icke-blockerande målruta och landningsregel; gläntan är visuell gestaltning, ingen separat utgång eller ny mekanik. Slutlig sprite/palett/animation ännu ej vald. Ugglan och Music B/HF-Q01 samt alla23 kartor/15 rum/256 koder/poängregler skyddade. [Samordnad arbetsorder](https://github.com/Odourman/mellanrum/blob/c713cc85d5d3ffd5537b08e51bcbca4205797123/docs/MAIN_VII_TARGETED_VISUAL_DESIGN_REFINEMENT_2026-12-09.md): förbered GRAPHICS/AUDIO designalternativ parallellt med separat HEALTH symbolisk G-rekonstruktion, därefter separat integration av vald grafik i befintlig HTML, praktiska spelprov, sedan native efter källgrind. Ingen specialist aktiverad genom dokumentationen, ingen ROM-/HTML-ändring eller release.

---

## MAIN VII Visual G recovery intake, 2026-12-09

[Actual recovery review](https://github.com/Odourman/mellanrum/blob/9768049a18ec325beb69d2fe161075ec0f59a330/docs/MAIN_VII_VISUAL_G_RECOVERY_INTAKE_2026-12-09.md). Freeze recovered G exact ROM SHA256 29f7e97d9c5ad1a510530d07a1abed835b529126c5c2c6bdf3212716e882a25d as experimental candidate, not product or approved art. Prior symbolic AV parent retained. Recommend owner video review and separate maintainable source reconstruction before further native work; no invented source provenance, later specialist or release approval.

---

## Användarens AV-bedömning, 2026-12-09

"Videon är förfärlig ut, men ugglan är bra och ljudet är bättre." Visuell presentation underkänd; nuvarande uggla uppskattad och ska skyddas; ljudet förbättrat relativt tidigare, inte slutgodkänt. [Förberedd riktad HEALTH-fortsättning](https://github.com/Odourman/mellanrum/blob/8f85a3ab459e2339461f26092658fa72440a335c/docs/MAIN_VII_REPLAY_R3_VISUAL_QUALITY_GATE_2026-12-09.md). MAIN rekommenderar grafisk omarbetning och isolering av bildblandning före full slutkvalificering, bevara R3 och Music B/HF-Q01. Ingen ny specialist aktiverad.

---

# Beslutsregister – Mellanrum

## MAIN VII AV-restaureringsintag, 2026-12-09

[MAIN:s faktiska granskning](https://github.com/Odourman/mellanrum/blob/6b08d7cec89d8b0dd83af2da9068ca67d8e94d88/docs/MAIN_VII_REPLAY_R3_AV_RESTORATION_INTAKE_2026-12-09.md). Ny isolerad ROM SHA256 be56edc62745ad590fbd7998dc497bc5975c1e768b55cdaeeb7f05c8b31ddbc3 accepterad av MAIN som primär fryst teknisk AV-restaureringskandidat, inte konstnärligt slutgodkänd. Music B:s tonala grunddata och HF-Q01 opkodskontroll reproducerade; CH1 och vissa dynamikval anpassade, ej full S-ljudparitet. R3-regler/kartor skyddade; tidigare diagonalavvikelse korrigerad i opkodstest. Titeln innehåller ytterligare ord i strid med MEL-032, trädens silhuetter/Närvaron och videoövergångarnas bildblandning öppna. Ägarens tidigare godkännande av poäng och randomisering är inte automatiskt godkännande av ny titel/UI. Rekommendera ägarens lyssnings-/bildgranskning och riktad fortsatt HEALTH inom befintligt scope, efter separat aktivering. Full maskinkvalificering och human/independent/physical NOT_RUN/partiella. Inga nya designbeslut, produktionsändringar, merge/release eller senare specialistaktiveringar.

---

# Beslutsregister – Mellanrum

## MAIN VII R3 native lab-intag, 2026-12-09

[MAIN:s mottagningsgranskning och förberedd HEALTH-fortsättning](https://github.com/Odourman/mellanrum/blob/efdfdcb2a97d8b7823d2c1d2fa9f9214cd7f2e3a/docs/MAIN_VII_REPLAY_R3_NATIVE_INTAKE_AND_RESTORATION_CONTINUATION_2026-12-09.md). HEALTH:s isolerade experiment c13f42a96a09b1ad4f70d1e4aacfb4546a0d19fe, ROM SHA256 427c8f90d42713ec0798718d5575a8dae192ba8464dc6c8ad97f2592f7af7ab8, accepteras av MAIN enbart som teknisk checkpoint för native spellogik. Alla23 kartor/256 koder/poänglogik i avgränsade tester; MAIN har reproducerat opcode-test och granskat297 arkiverade bilder. Music B och slutpresentation saknas, AV_REJECTED_FOR_PRODUCT kvarstår. Konkret inputavvikelse: $50→$70 (diagonal, släpp ned) accepterar drag utan ny riktning. Frys checkpoint och äldre PR76/77/79/80. Fortsätt återstående HEALTH-scope efter användarens aktivering, musikåterställning först, därefter AV/HUD/input och full maskinkvalificering. Ingen ny designcanon, human/independent/physical PASS, produktionsändring, cutover, merge eller release.

---

# Beslutsregister – Mellanrum

## Användarens audiovisuella invändning / MAIN VII, 2026-12-09

Användaren underkänner PR80-videons ljud och visuella utseende: tidigare ackord/basgång saknas. [MAIN:s faktiska AV-granskning och återställningsgrind](https://github.com/Odourman/mellanrum/blob/e03b87bf89baeaaca29b859ea4c7bea3baa7d00d/docs/MAIN_VII_PR80_AUDIOVISUAL_REGRESSION_REVIEW_2026-12-09.md). Music B, THE HARMONIC FOREST, är tidigare valt i PR68, korrigerad fasreferens PR69 och bevarad i PR77/S. Ingen ny komposition eller försämring av skyddad art godkänd. PR80 har diagnostisk konstant ton/brus, ej Music B. 8511/8511 kodade videobildrutor analyserade maskinellt,291/291 halvsekundsintervall i råljudet dominant490Hz; äldre S varierar. AV_REJECTED_FOR_PRODUCT, tekniska avgränsade PR80-testresultat kvarstår. Skärp förberedda HEALTH-grinden: obligatorisk autentisk återställning av Music B, titel/tre aktpaletter, koniferer, läsbar Närvaro/sten/U3, mjuk rörelse, actual emulator AV evidence. Godkända R3-kartor/regler och tidigare PR76/77/79/80 frysta. Ingen ny produktimplementation/merge/release eller automatisk specialistaktivering.

---

# Beslutsregister – Mellanrum

## MAIN VII prototypintag – Replay R3, 2026-12-09

[MAIN granskningsrapport](https://github.com/Odourman/mellanrum/blob/96260b0bab275dff3c8bfad52e56410d07bcaed1/docs/MAIN_VII_REPLAY_R3_PLAYABLE_INTAKE_AND_HUMAN_PLAYTEST_GATE_2026-12-09.md). PUSSELDESIGN:s uttryckligen aktiverade HTML-uppdrag är levererat på separat designcommit f7dd99f0dc94d481d4f3af3b7026382286717340. MAIN accepterar exakta HTML-bytes som spelbar designprototyp för praktiska spelprov, inte slutlig produkt eller konstnärlig canon. Tidigare ägarbeslut om R3-regler, kartor och poängmodell kvarstår; inga nya kart-/regeländringar. Mänskligt spelprov och fysisk telefon NOT_RUN, native fit INCONCLUSIVE. FRI SKOG och slutlig grafik/ljud/presentation kvarstår. Ingen senare specialist aktiverad, ingen ROM-implementation, cutover, merge eller release.

---

# Beslutsregister – Mellanrum

## Användarbeslut och MAIN VII slutintag – Replay R3, 2026-12-09

[Oberoende slutgranskning](https://github.com/Odourman/mellanrum/issues/78#issuecomment-7545325289); [användarens godkännande](https://github.com/Odourman/mellanrum/issues/78#issuecomment-7546878767), "Jag godkänner också", dokumenterat av PUSSEL LOGIK. Godkänner exakt granskad Replay R3 som designkandidat: reviderade 14B/15B,23 kartkonfigurationer,15 rum/tre akter,256 kampanjkoder och tidigare godkänd effektivitetspoäng. MAIN accepterar oberoende modellbevis och avslutar bred teoretisk pusseldesign. [Slutintag och förberedd prototyporder](https://github.com/Odourman/mellanrum/blob/0c352aa406437cbc69c8f615a829a587a846deb5/docs/MAIN_VII_REPLAY_R3_DESIGN_CLOSURE_AND_PROTOTYPE_GATE_2026-12-09.md). Nästa separata auktorisation: PUSSELDESIGN komplett offline HTML med poäng/randomisering, inte native ROM. Mänskligt spelprov NOT_RUN, native fit INCONCLUSIVE. Exakt R3 originaldata och äldre R1/PR76/77/79/80 skyddas; ej slutlig konstnärlig acceptans, cutover, merge eller release. Föreslagen runtime-testkontrakt inte automatiskt godkänd UI-canon. Ingen ny specialist aktiverad.

---

# Beslutsregister – Mellanrum

## MAIN VII Replay R3 intake, 2026-12-09

[MAIN review and prepared final PUSSEL LOGIK gate](https://github.com/Odourman/mellanrum/blob/d0b0c028f29d3525d754b2792fdd9527909a1d1a/docs/MAIN_VII_REPLAY_R3_INTAKE_AND_FINAL_LOGIC_GATE_2026-12-09.md). Live Issue #78 specialist records and original R3 report attest owner direction: future Mellan skuggorna efficiency score, 500 base plus up to500 bonus, 25 per extra valid move over individual map L, floor500, blocked/waiting free, no refund on local FIRE, max15000, no timing bonus; 256-code architecture and targeted 14B/15B refinement. This records the reported later design scope, not retroactive changes to frozen no-score R1 or old ROMs. MAIN accepts R3 bounded model evidence, recommends both new final variants, preserves old variants and the other21 configurations. Exact R3 selection, runtime score/selection UI contract and scored/randomized prototype remain separately gated. Independent R3 review pending; no new specialist activation, product implementation, cutover, merge or release. Prior owner-approved controls remain unless explicitly superseded within scope.

---

# Beslutsregister – Mellanrum

## MAIN VII R1 campaign intake, 2026-12-09

[MAIN review and prepared PUSSEL LOGIK gate](https://github.com/Odourman/mellanrum/blob/633532e3f648fbce27c8d412f8032273b8164e92/docs/MAIN_VII_CAMPAIGN_R1_INTAKE_AND_PUSSEL_LOGIK_GATE_2026-12-09.md). Accept R1 bounded model evidence and controlled-browser reproduction as a frozen design candidate for further review, not owner final canon. Separate human pilot and PUSSEL LOGIK authorization required; early room02 recovery and room06 learning risk, art/title/FRI/coda/music remain open. No modifications to R1 or PR76/77/79/80, no native implementation, cutover, merge or release. No new specialist activated.

---

# Beslutsregister – Mellanrum

## MAIN VII R2-intag, 2026-12-08

[MAIN VII review and prepared order](https://github.com/Odourman/mellanrum/blob/a35b5f407672c95fe89561ac3845a0ab7f26add6/docs/MAIN_VII_R2_ART_INTAKE_AND_PUZZLE_DESIGN_GATE_2026-12-08.md). User's "Ok, fortsätt" authorizes the proposed MAIN R2 intake and preparation only. MAIN accepts R2 as reproducible bounded design evidence; recommends A as provisional working reference, B reserve, no final artistic acceptance. Readability risks trees/Presence, title proposal not owner-approved (MEL-032), smooth animation, real campaign row-fit and native music/timing remain open. No new canon, specialist activation, product implementation, cutover, merge or release. PUSSELDESIGN full campaign order prepared for separate user activation. PR80 preferred frozen technical base; PR79 reserve and F/S protected.

---

# Beslutsregister – Mellanrum

## MAIN VI technical intake 2026-12-08 — PR80

[MAIN intake](https://github.com/Odourman/mellanrum/blob/4f3b28ffe9daf4a6122371080b2d8a96cbbf8279/docs/MAIN_VI_PR80_HEALTH_CLOSURE_INTAKE_AND_ART_DESIGN_GATE_2026-12-08.md). Accept row-dictionary renderer feasibility within tested domain; PR80 frozen preferred technical development reference, PR79 working fallback, F/S protected. No full arbitrary map/music B fit or global WCET claim. 51 unique row-vector limit for existing group, enforce compiler gate on actual future maps; no art/map degradation solely for compression. Recommend GRAPHICS/AUDIO design-only as next separately authorized stage; actual authored campaign and later exact-SHA technical proof needed. No new canon, automatic implementation, merge or release.

---

# Beslutsregister – Mellanrum

## MAIN VI technical intake 2026-12-08 — PR79

[MAIN intake](https://github.com/Odourman/mellanrum/blob/b23a794581364ea25a39075420bcac5c0d311678/docs/MAIN_VI_PR79_HEALTH_I_INTAKE_AND_TARGETED_CLOSURE_2026-12-08.md). Accept new-mechanic core feasibility within actual tested scope. PR79 frozen technical reserve, not final product/canon cutover. Recommend targeted completion of existing HEALTH feasibility: scalable rendering/memory/audio budget for full game, actual timing and machine safety; not additional design research or later-stage product integration. Owner's scope of 7 exact prototype maps, direct glide, constructive Presence, local restart unchanged. F/S protected. Separate GRAPHICS/AUDIO/campaign/production authority required. No merge/release.

---

# Beslutsregister – Mellanrum

## Användarbeslut 2026-12-08 — Mellan skuggorna

Användaren: "Ja, fortsätt", som svar på MAIN VI:s förslag att godkänna Mellan skuggorna som ny utvecklingsinriktning utan slutligt byte av tidigare mekanik, och låta HEALTH kvalificera separat native Atari-prototyp. Godkänt scope: direkt glidriktning, konstruktiv rörlig Närvaro, exakt SPELPROV-baseline med 7 kartor och 5 rum per provomgång, fyra förhandskontrollerade kampanjkombinationer, lokal FIRE-omstart, ingen tidspress/poäng/sparfunktion. 15 rum/3 akter för framtida full produkt, inte auktoriserad i detta labb. Befintliga F/S och övriga ROM-versioner skyddas; tidigare beslut gäller de äldre mekanikerna. Inte slutlig canon/cutover eller release. [HEALTH-arbetsorder](https://github.com/Odourman/mellanrum/blob/21e1b98dc51bffb9dcc43db064329391687763fb/docs/MAIN_VI_TO_HEALTH_MELLAN_SKUGGORNA_NATIVE_FEASIBILITY_2026-12-08.md).

---

# Beslutsregister – Mellanrum

## MAIN VI researchintag 2026-12-07

[MAIN intake and X addendum](https://github.com/Odourman/mellanrum/blob/363a83032d46ff6acf4b27a9565bf4deb6293f29/docs/MAIN_VI_GLOBAL_BALANCED_RESEARCH_INTAKE_AND_X_ADDENDUM_2026-12-07.md). Research accepted as actionable advisory evidence, not production/canon acceptance. D, T2, B and F must be compared in actual 1x; no automatic D adoption. First qualify old code reuse and joint budget, then isolate palett/marker/affordance deltas and integrate only safe improvements. Existing X gates preserved incl 216000×15 idle (research's lower count does not replace them). Red/blue compass decision unchanged. PR76 remains frozen primary; no new product change or automatic activation, no release.

---

# Beslutsregister – Mellanrum

## Användarbeslut 2026-12-07 — kompassfärg

Användaren önskade först trädens färg för Wordless-kompassens pilar, men återkallade det uttryckligen: "Nej låt dem vara. Blåa och röda". Senaste beslut gäller. Bevara PR76:s röda/blå kompassfärg och fasformer. Tidigare färgorder bedfcfb59aee45c04189744b03c553491df5f899 är superseded i detta avseende. [Korrigerad slutpoleringsorder](https://github.com/Odourman/mellanrum/blob/4b02d7861dbc35e966bff38c8248bdeb93b9a640/docs/MAIN_VI_TO_ROM_DEVELOPMENT_X_FINAL_ARTISTIC_POLISH_AND_TECHNICAL_CLOSURE_2026-12-07.md). Ingen produktändring genom MAIN, ingen merge/release.

---

# Beslutsregister – Mellanrum

## MAIN VI aktuell avgränsning, 2026-12-07 — Wordless F

[MAIN-intag](https://github.com/Odourman/mellanrum/blob/6a8cd3370b2e881df6230976c7d60f3e68175929/docs/MAIN_VI_PR76_WORDLESS_F_INTAKE_2026-12-07.md). MAIN accepterar WORDLESS_RULE_LEARNING_DEVELOPER_PASS_BOUNDED, PR76 primär fryst kandidat, PR75/C4/C2/G reserver. SELECT frivillig återställning, aldrig ett krav för lagligt pussel; ingen auktoriserad borttagning. Ord­lös kompass visar regler, inte lösning, men mänsklig begriplighet och sten/spegelträdens affordance är ännu öppna. Inga nya kartor, flygregler eller artcanon beslutade. Ingen produktändring av MAIN; separat mandat för ytterligare implementation, oberoende slutgrindar och release.

---

# HISTORISKT REGISTER — bevarat

# Beslutsregister – Mellanrum

## MAIN VI aktuell avgränsning, 2026-12-06 — PR75 fullkampanjintag

[MAIN:s intag](https://github.com/Odourman/mellanrum/blob/4b82ccbf78eb6370fcd09c19717012ca6222e9b4/docs/MAIN_VI_PR75_FULL_CAMPAIGN_RECOVERY_INTAKE_2026-12-06.md). MAIN accepterar `FULL_CAMPAIGN_CHECKPOINT_WITH_LIMITATIONS` som bevis för en avgränsat utvecklartestad fullkampanj. PR75 fryst primärt fullkampanjobjekt; C4/C2/G reserv. Inte ny designcanon, inte fullständig art/teknisk acceptans eller release. Användarens IX-mandat har använts; rekommendera riktad slutpolering med särskild konifergeometri och läsbar markör, tekniska risker avgränsade. Ingen ny bred arkitektur/HEALTH-kampanj. Bevara PURE, U3, två distinkta symboler, musik B, 16KiB F6. Ägaren beslutar om konstnärliga kompromisser; ingen ny produktimplementation av MAIN. Ny exakt final-SHA måste senare genomgå oberoende VERIFICATION/PACHINKO, mänsklig/fysisk acceptans, separat merge/release.

---

# HISTORISKT REGISTER — bevarat

# Beslutsregister – Mellanrum

## MAIN VI aktuell avgränsning, 2026-12-06 — oberoende C4 GO

[Granskningsunderlag](https://github.com/Odourman/mellanrum/blob/a54b0200a8c70099d47c025d122b935cc7f90fae/docs/MAIN_VI_C4_INDEPENDENT_QUALIFICATION_INTAKE_2026-12-06.md). MAIN accepterar `C4_ARCHITECTURE_QUALIFIED_FOR_CAMPAIGN_DEVELOPMENT_BOUNDED` inom verifierad domän. C4 blir föredragen fryst utvecklingsbas; C2/G skyddade reserver. Detta är inte ett nytt designägarbeslut, ny canon, slutlig teknisk acceptans eller implementationstillstånd. Rekommendera separat användarauktorisation av ROM DEVELOPMENT IX för full kampanj och godkänd konstnärlig återställning. Varje nytillkommet rum, ändrad path och resursåteranvändning måste kvalificeras. Inga påståenden om certifierade fria 336B eller universell 62-cycle slack. Ingen merge/tagg/release, ingen generell ny HEALTH-kampanj. Slutliga oberoende och mänskliga/fysiska grindar består.

---

# HISTORISKT REGISTER — bevarat

# Beslutsregister – Mellanrum

## MAIN VI aktuell avgränsning, 2026-12-06 — C4 arkitekturintag

[MAIN:s granskningsrapport](https://github.com/Odourman/mellanrum/blob/3f43378e435d132283155e34c3fcca0e4cc9a7f2/docs/MAIN_VI_C4_ARCHITECTURE_INTAKE_2026-12-06.md). Detta är tekniskt mottagningsbeslut, inte ett nytt användarbeslut eller ändrad designcanon. C4:s verkliga dataarkitektur accepteras inom visad domän; C4 primärt kvalificeringsobjekt, C2/G frysta reserver. Full kampanj, full fit, global WCET, bankreachability och global liveness inte godkända. Rekommendera avgränsad oberoende C4-verifiering före separat ägarauktorisation av Full Campaign & Artistic Restoration. Ingen produktändring, merge eller release godkänns här.

---

# HISTORISKT REGISTER — bevarat

# Beslutsregister – Mellanrum

## MAIN VI aktuell avgränsning, 2026-12-06 — C2 oberoende verifiering

[MAIN:s intag](https://github.com/Odourman/mellanrum/blob/e4f649a7cb19274b33cc48fc56fd42b2d297d30c/docs/MAIN_VI_C2_INDEPENDENT_QUALIFICATION_INTAKE_2026-12-06.md). Detta är tekniskt mottagningsbeslut och rekommendation, inte ny canon eller användarauktorisation.

- C2:s ändrade decoderintegration accepteras inom verifierad domän. Global bank1-reachability, WCET, RAM-liveness och 15-rumsfit är inte godkända. C2 och G frysta; ingen release eller merge.
- Rekommendera avgränsat architecture/resource readiness-uppdrag till ROM DEVELOPMENT VIII först efter separat användarauktorisation. Stäng konkreta säkerhets-/kapacitetsrisker; ändra inte spelregler eller godkända original. Full Campaign & Artistic Restoration får inte aktiveras genom detta dokument.
- Ingen ny oberoende fullmotor-PASS, fysisk eller konstnärlig acceptans. Kvarvarande final-SHA-grindar består. Äldre status nedan är historik, bevarad ordagrant.

---

# HISTORISKT REGISTER — bevarat

# Beslutsregister – Mellanrum

## MAIN VI aktuell avgränsning, 2026-12-06 — C2 mottagningsgranskning

[Granskningsunderlag](https://github.com/Odourman/mellanrum/blob/beac227090bf183a43d87188368182d34ab0ea0f/docs/MAIN_VI_C2_INTAKE_AND_NEXT_GATE_2026-12-06.md) / [Drive](https://docs.google.com/document/d/1qq-kt8R_H1IFxQd75MgvHtQzWqCaXHAdKLYRk6fIeGM/edit). Detta är inte ett nytt designägarbeslut eller ändrad canon.
- HEALTH VIII:s specifika laboratorielösning har mottagits och tekniskt accepterats med reservationer för den avgränsade bank1-integration som användaren därefter auktoriserade. ROM DEVELOPMENT VII har levererat C2; `DECODER_INTEGRATION_INCONCLUSIVE` kvarstår. Tidigare 5-december S0-blockering är historik.
- MAIN rekommenderar fryst C2 som nästa kvalificeringsobjekt, med G som fortsatt skyddad fallback. Inga produktändringar, merge/release eller full 15-rumsintegration auktoriseras här.
- Nästa riktade tekniska kvalificering och eventuella korrigeringar ska ha uttryckligt avgränsat mandat. Full Campaign & Artistic Restoration kräver separat senare auktorisation. Tidigare oberoende tester gäller sina exakta SHA; C2:s oberoende tester återstår.

---

# HISTORISKT REGISTER — bevarat

# Beslutsregister – Mellanrum

## MAIN VI aktuell avgränsning, 2026-12-05 — statusreconciliation, inte ny canon

Användaren bad MAIN att granska och uppdatera Google Drive och GitHub samt ange nästa steg. Detta är dokumentations-/samordningsmandat, inte produktimplementation. Se [aktuell status](CURRENT_PROJECT_STATE.md), [samlad intagsrapport](MAIN_VI_CURRENT_STATE_AND_NEXT_GATE_2026-12-05.md) och [Drive-kopia](https://docs.google.com/document/d/149_IHrH1Om4TJ-lzoohj0PO2W8LLIjqmQcCQPcLCqYc/edit). Registrera inte en ny MEL-canonregel för en specialistrekommendation.

- Historiskt MEL-056 gav ett tidigare avgränsat implementationsmandat. Användarens efterföljande "Avbryt" 2026-11-23 stoppade fortsatt utveckling. Senare uttryckliga arbetsorder har varit scopebundna undantag, inte generell återaktivering av MEL-056.
- Skydda PR67/68/69/70/72. G, PR72, är MAIN:s primära frysta fyrarumsutvecklingskandidat, inte godkänd release eller slutlig canon. PURE:s 15-rumsdesign har endast genomförbarhetsimplementation 03/08/11/15. Musik B och HF-Q01-fasen skyddas.
- MAIN:s tekniska dispositionsintag (inte nya användarbeslut): RESEARCH_ACTIONABLE_WITH_LIMITATIONS; PACHINKO_PASS_WITH_LIMITATIONS och ROOT_CAUSE_CONFIRMED_BOUNDED för reproducerade fall; AUDIO_VERIFICATION_PASS_WITH_LIMITATIONS för exekverat ljudscope. Ingen universell fullmotor-PASS. Direct cross-instance restore fortsatt FAIL som exakt replayinstrument.
- Nästa befintliga scoped uppdrag: HEALTH VIII isolerad liveness/bank1/legacy-resource-diagnostik, inte produktkod. Slutleverans ännu ej påträffad. ROM DEVELOPMENT VII bank1 integration, full campaign/art restoration, merge/tagg/release kräver separata uttryckliga användarbeslut. GitHub-dokumentation startar ingen specialistchatt.
- Inga ändringar av tidigare godkända spelregler, original, art eller produktkällor i denna statusuppdatering. Tidigare beslut nedan återges oförändrade; läs dem i tids-/scopeordning.

---

# HISTORISKT BESLUTSREGISTER — bevarat original

# Beslutsregister – Mellanrum

Endast uttryckliga designägarbeslut ändrar canon. Registrera varje ändring med datum, källa, omfattning, status och `supersedes`. Tekniskt förslag är inte godkänd regel.

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-001 | 2026-11-22 | Spelets namn är "Mellanrum" | APPROVED | Användarens projektstart |
| MEL-002 | 2026-11-22 | Nytt fristående Atari 2600-projekt | APPROVED | Användarens projektstart och projektkontext |
| MEL-003 | 2026-11-22 | GitHub `Odourman/mellanrum` är projektets repository | APPROVED | Användarens URL |
| MEL-004 | 2026-11-22 | Skapa en projektmapp i Google Drive | APPROVED | Användarens begäran |
| MEL-005 | 2026-11-22 | Använd GitHub Actions i arbetsflödet | APPROVED | Användarens begäran; CI-resultat är inte självständig ROM-verifiering |
| MEL-006 | 2026-11-22 | MAIN ansvarar för samordning, status och uppdrag | APPROVED_FOR_PROJECT_SETUP | Användarens uttryckliga fråga om MAIN-roll |
| MEL-007 | 2026-11-22 | V5 med skog/barrträd, uggla och sten som senast diskuterat designförslag | PROPOSED_SOURCE_INTAKE | Kräv faktisk V5-källfil och versionsgranskning före fastställd canon |
| MEL-008 | 2026-11-22 | Oidentifierbar hotfull närvaro som nytt speldesignlager | OPEN | Användaren bad om konstnärlig värdering; inte automatiskt implementerad |
| MEL-009 | 2026-11-22 | 16 KiB F6/NTSC som första tekniska profil | WORKING_ASSUMPTION | Kandidat från design/research, måste godkännas mot spelspecifikation |
| MEL-010 | 2026-11-22 | Auktorisation att börja gameplay-ROM | NOT_AUTHORIZED | Kräver särskilt uppdrag efter designintag |

**Ingen av MEL-007 till MEL-010 får beskrivas som slutligt godkänd bara för att de står i registret.**

Vid ett nytt beslut: skriv `MEL-011` osv. Ändra inte historiska rader i tysthet; ange datum, källhänvisning och exakt ersatt regel.

## Nya granskningstransaktioner: 2026-11-22 (V5.1)

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-011 | 2026-11-22 | V5.1 ersätter V5 som **föreslagen designbas för granskning** | PROPOSED_SUPERSESSION | Användarens V5.1-handoff; V5.1-paketets ZIP och `LAS_MIG_FORST.md` ännu ej åtkomliga |
| MEL-012 | 2026-11-22 | Närvaron i III-03 till III-05: varning, två aktiva tick, FIRE-kapning och en autonom stenvändning | PROPOSED_IN_V5_1 | V5.1-kritisk avhandling, §10 och inledande revision; MEL-008 kvarstår historiskt OPEN tills accept |
| MEL-013 | 2026-11-22 | Materialalfabetet exakt barrträd, uggla, sten; ingen fjärde kroppslig fiende | PROPOSED_IN_V5_1 | V5.1 kap. 1–3, 15A |
| MEL-014 | 2026-11-22 | Tre akter, 15 rum, spegling/eko/fas och ljud som konstnärlig mekanik utan musikspel | PROPOSED_IN_V5_1 | V5.1 kap. 5, 10–21, 62–65 |
| MEL-015 | 2026-11-22 | MAIN:s V5.1-granskning är preliminärt **positiv men INTE accept** | REVIEWED_WITH_OPEN_GAPS | `docs/MAIN_V5_1_REVIEW_2026-11-22.md`, ofullständigt källa/ZIP-intag |
| MEL-016 | 2026-11-22 | ROM-implementation förblir spärrad i detta uppdrag | NOT_AUTHORIZED | Uttrycklig användarinstruktion; MEL-010 oförändrat |

**Viktigt:** V5.1 kan vara bättre än V5 och ändå sakna formell projektacceptans. Det gamla versionsförslaget är inte automatiskt raderat; besluten gäller endast det nämnda granskningsskedet. Själva grafiken, Python-källorna, testerna, manifestet och händelseordningen kan inte slutgranskas före det faktiska ZIP-intaget.

## Produktionsinriktning efter GRAPHICS-överlämning, 2026-11-22

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-017 | 2026-11-22 | Efter att MAIN mottagit och granskat GRAPHICS-underlaget ska MAIN utfärda **en sammanhållen fullspelsorder** till ROM DEVELOPMENT, i stället för många separata implementeringsauktorisationer | USER_DIRECTED / FUTURE_CONDITIONAL | Användarens uttryckliga uppdrag 2026-11-22. Ingen sådan order skickad ännu |
| MEL-018 | 2026-11-22 | ROM DEVELOPMENT ska få stort handlingsutrymme att improvisera kreativa och tekniska lösningar, utan att stanna för varje icke-kritisk osäkerhet | USER_DIRECTED / FOR_FUTURE_ORDER | Gäller inom målet att göra ett färdigt spel; bevara uttryckliga grundkrav och redovisa avvikelser |
| MEL-019 | 2026-11-22 | Ett enda produktionsmandat innebär inte falska PASS eller att utvecklaren blir sin egen oberoende verifierare | PROCESS_BOUNDARY | ROM DEVELOPMENT ska själv testa och dokumentera; separat VERIFICATION bedömer dess resultat |

**Tolkning av tidigare MEL-010/MEL-016:** de historiska raderna gällde avsaknad av dåtidens ROM-startorder. Användaren har nu beslutat om en *framtida*, villkorad **fullproduktionsorder** efter GRAPHICS-intag. Ingen implementation har påbörjats i detta MAIN-steg och ingen faktisk ROM-order har ännu skickats. I den framtida prompten är däremot hela spelet i scope, utan behov av MAIN-mikrotillstånd mellan interna arbetsfaser.

## GRAPHICS-handoff och fullspelsorder, 2026-11-22

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-020 | 2026-11-22 | GRAPHICS V5.1 huvudriktning `GITTERSKOG / BILDMELLANRUM` mottagen och accepterad som visuellt produktionsmål | VISUAL_DIRECTION_ACCEPTED_FOR_IMPLEMENTATION | Användarens GRAPHICS-handoff, MAIN:s granskning av 34-sidig avhandling; ZIP-data ännu inte egen bytevalidering |
| MEL-021 | 2026-11-22 | 25 masker, 15 rum, 48 HUD-kombinationer, 20/20 tester och 15/15 rumslösningar är ännu endast rapporterade av GRAPHICS | GRAPHICS_REPORTED / MAIN_NOT_REPRODUCED | `docs/MAIN_GRAPHICS_V5_1_INTAKE_2026-11-22.md`; avhandlingens avsnitt M nämner även 23 genererade masker |
| MEL-022 | 2026-11-22 | Användarens uttryckliga kommande enda fullproduktionsuppdrag är nu formulerat och publicerat till ROM DEVELOPMENT | FULL_GAME_ORDER_READY_FOR_HANDOFF | `docs/ROM_DEVELOPMENT_FULL_GAME_ORDER_2026-11-22.md`. Ingen kodexekvering eller ROM-produktion startad av MAIN |
| MEL-023 | 2026-11-22 | Independent Verification förblir separat från ROM DEVELOPMENT:s utvecklartester | PROCESS_BOUNDARY_CONFIRMED | Användarens instruktion och GRAPHICS V5.1-handoff |

**Tolkning:** Ett publicerat uppdragsdokument ger ROM DEVELOPMENT ett användarauktoriserat sammanhållet mandat **när uppdraget överlämnas**, utan efterföljande mikrogates. Det innebär inte att MAIN har utfört utveckling eller att källa/grafikpaket är bytevaliderade.

## ROM DEVELOPMENT PR #4 handoff / independent verification gate, 2026-11-22

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-024 | 2026-11-22 | Full-game candidate accepted **for independent verification only**: Draft PR #4, exact head `8bdecde79a6bc1ecb804484d5d257f4f1a99b052` | CANDIDATE_REVIEWED / NOT_MERGED | User's ROM DEVELOPMENT handoff; MAIN inspected PR and CI logs |
| MEL-025 | 2026-11-22 | Real native DASM builds 4,096 B standard NTSC 4K ROM; SHA-256 `ec791333da37613ec99ea70b2a983ecc1666b4e576211ece41a8e40bd14cbaed` independently matched against downloaded current-head CI artifact | BUILD_PASS / MAIN_HASH_MATCH | CI run `45064977045`; no independent gameplay implied |
| MEL-026 | 2026-11-22 | Stella boot smoke at exact PR head has four nonblank captured PNGs of title/gameplay; full 15-room real emulator run not established | STELLA_BOOT_SMOKE_PASS / GAMEPLAY_NOT_RUN | CI run `45064977006`, artifact `14769984347`, MAIN directly inspected images |
| MEL-027 | 2026-11-22 | Independent Verification required before merge or release; scope documented in Issue #5 and Verification handoff | VERIFICATION_PENDING / RELEASE_BLOCKED | `docs/MAIN_TO_VERIFICATION_PR4_2026-11-22.md`; no independent PASS yet |
| MEL-028 | 2026-11-22 | Simplified mirrored title and coda, omitted optional PF Presence seam/M1 mark and reduced animation explicitly require artistic conformance review | OPEN_ART_CONFORMANCE | Developer report; these deviations not necessarily full-graphics-accept |

Historical ROM_NOT_AUTHORIZED entries referred to work **before** the later full-game order. That later user authorization was actually exercised by ROM DEVELOPMENT; the current gate concerns independent validation and release, **not a need for another implementation micro-authorization**.

## ROM-kandidat, Pachinko och verifikationsgräns – 2026-11-22

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-024 | 2026-11-22 | ROM DEVELOPMENT har överlämnat 4K NTSC-kandidat, PR #4 head `8bdecde`, SHA `ec791333da37613ec99ea70b2a983ecc1666b4e576211ece41a8e40bd14cbaed` | DEVELOPER_BUILD_PASS / DRAFT_PR | Verifierat i GitHub Actions run 45064977045, ej release eller merge |
| MEL-025 | 2026-11-22 | Stella boot/screenshot smoke för samma head, fyra bilder, är godkänt endast som uppstartsevidens | STELLA_BOOT_SMOKE_PASS / FULL_GAMEPLAY_NOT_RUN | Run 45064977006 och fyra arkiverade PNG; ingen 15-rums manual replay |
| MEL-026 | 2026-11-22 | MAIN utfärdar separat Pachinko-diagnostiskt stresstestuppdrag för oförändrad PR #4-kandidat | HANDOFF_READY / NOT_RUN | `docs/MAIN_TO_PACHINKO_STRESS_TEST_2026-11-22.md`, Issue #6; user begär 'be nu Pachinko chatten' |
| MEL-027 | 2026-11-22 | Pachinko genomför bred flödes-/edge-case-stress, men fattar inga independent Verification- eller releasebeslut | SEPARATE_DIAGNOSTIC_ROLE | Användarens inriktning, Issue #6; independent Verification Issue #5 |

**Historisk korrigering:** de första FAIL-körningarna (t.ex. `bb700a8`, run 45064295977, bytejämförelse vid byte 2911) är äldre än nuvarande lyckade `8bdecde`-CI. De får inte felaktigt förvandlas till nuvarande FAIL eller döljas ur historiken.

## PACHINKO rapport mottagen – 2026-11-22

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-029 | 2026-11-22 | PACHINKO har avslutat en omfattande diagnostisk delkampanj mot oförändrad PR #4 SHA `8bdecde...`: rapporterade 2 400 modellexekveringar / 69 747 tick / noll ROM–modell-avvikelser / 152 adversariella fall | PACHINKO_DIAGNOSTIC_PARTIAL_WITH_EVIDENCE | [Pachinko report](PACHINKO_STRESS_TEST_REPORT_2026-11-22.md); fulla 150-posters bevis-ZIP finns inte hos MAIN, därför inte MAIN_REPRODUCED |
| MEL-030 | 2026-11-22 | GitHub diagnostic Stella-körning 45069826844 på diagnostik-HEAD `e6e8f304...` SUCCESS; diff mot produkt bara en workflow, MAIN verifierade 13 PNG, 52 taps, SHA och manifest för faktiska artifact 14772668727 | STELLA_DIAGNOSTIC_OBSERVED / NOT_FULL_GAMEPLAY | [MAIN Pachinko intake](MAIN_PACHINKO_INTAKE_2026-11-22.md), ROM hash `ec791333da37613ec99ea70b2a983ecc1666b4e576211ece41a8e40bd14cbaed` |
| MEL-031 | 2026-11-22 | PACHINKO:s 0 nya verifierade fel innebär **inte** release-godkännande; prioritera oberoende full 15-rums Stella-/joystickreplay, TIA-raster, ljud, originalarkivets bevis, grafik och coda | RELEASE_BLOCKED / INDEPENDENT_VERIFICATION_PENDING | [Independent Verification Issue #5](https://github.com/Odourman/mellanrum/issues/5), PR #4 fortsatt Draft/open |

**Historik:** MEL-024..MEL-027 förekommer två gånger i äldre avsnitt med närliggande betydelser. Dessa rader ska renummereras i en separat arkivstädning, inte tolkas som självständiga nya auktoritetsbeslut. Ingen historisk källa eller status skrivs över i tysthet.

## User-authorized title, Presence silhouette and Pachinko 2.0 – 2026-11-22

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-032 | 2026-11-22 | Titelskärmen får ha **endast ordet `MELLANRUM`** som text, helt och läsbart; bibehåll val av kampanj/FRI SKOG utan ytterligare skrivna ord | DESIGN_APPROVED / ROM_CHANGE_AUTHORIZED / NOT_IMPLEMENTED | Användaren har uttryckligen bekräftat titeländringen. [ROM DEVELOPMENT Issue #8](https://github.com/Odourman/mellanrum/issues/8); ersätter aktuell MEL/LAN/RUM + KAM/FRI-avvikelse i MEL-028 när implementation lyckats |
| MEL-033 | 2026-11-22 | Närvaron får en **sällsynt, oidentifierbar, ofullständig silhuett av negativt utrymme mellan barrträden** under sina redan fastställda varnings-/intrångsfönster. Måste faktiskt kunna skymtas i emulatorn, inte bara margin-HUD. Ingen separat fiende eller regeländring | DESIGN_APPROVED / ROM_CHANGE_AUTHORIZED / NOT_IMPLEMENTED | Användaren: "Det låter bra. Kör på det och låt Rom development göra det." [Scope](MAIN_TO_ROMDEV_TITLE_AND_PRESENCE_2026-11-22.md). Preciserar V5.1 visuell fallback; ersätter inte de tre materiella motiven eller Närvarons FIRE-timing |
| MEL-034 | 2026-11-22 | PACHINKO ska utveckla verklig **GitHub Actions-driven allsystemsdiagnostik**: frame-indexerad joystick, 15 verkliga rum, faktisk TIA-grafik/scanlines, WAV-ljud, slump-/extremstress, tillståndsgrafer och reproducibla artefakter | TEST_MANDATE_APPROVED / NOT_EXECUTED | [PACHINKO 2.0 order](MAIN_TO_PACHINKO_2_0_FULL_COVERAGE_2026-11-22.md), [Issue #7](https://github.com/Odourman/mellanrum/issues/7); "ALLT" gäller kontrollerbar testmatris, inte matematiskt oändliga möjliga inputs |
| MEL-035 | 2026-11-22 | Gammal PR #4-ROM SHA `ec791...` är fryst historisk baslinje. **Efter ROM DEVELOPMENT:s nya commit/ROM-SHA måste tester och oberoende verifiering återköras på den nya identiteten** | VERSION_BOUNDARY / NO_CARRYOVER_PASS | Ny source-/build-/emulatorkontroll efter reviderad titel/Närvaro, ingen automatisk release |
| MEL-036 | 2026-11-22 | PACHINKO kör diagnostiska tester även i GitHub Actions men utfärdar aldrig Independent Verification- eller release-PASS. Faktisk audiolyssning, estetisk bedömning och eventuell fysisk hårdvara kan inte antas PASS bara för att CI är grön | PROCESS_BOUNDARY_RECONFIRMED | Independent Verification [Issue #5](https://github.com/Odourman/mellanrum/issues/5), ny testmatris |

**Supersession exakt:** MEL-032 ersätter behovet av att godkänna developer-designens gamla segmenterade text; MEL-033 gör tidigare valfri lokala PF-silhuett till ett nytt synligt genomförandekrav, men upphäver inte förbudet mot traditionell monsterkropp, extra materiellt motiv eller ny hot-AI. Dessa är beslut **från användaren**, inte verifierad implementation. Tidigare rapporter för `8bdecde...` gäller tills vidare endast gamla ROM-bytes.

## Framtida kontrollprofil för A/B Difficulty – användarbeslut 2026-11-22

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-037 | 2026-11-22 | **Enda valmetod för spelläge är konsolens fysiska vänstra Difficulty A/B-reglage** (eller dess motsvarande hårdvaruknapp på RetroN 77). **A = standard/Kampanj** (15 rum), **B = FRI SKOG**. **Joysticken ska aldrig användas för att välja eller växla spelläge**; SELECT ska inte heller växla spelläge. FIRE startar det läge som konsolens A/B-reglage anger. Normalt rekommenderad uppstart: A = Kampanj. Inga lägesnamn eller menytext ska synas på titelskärmen, som endast visar `MELLANRUM`. | USER_DESIGN_APPROVED / **DEFERRED_IMPLEMENTATION_NOT_AUTHORIZED_YET** | Användaren instruerade att **vänta tills ROM DEVELOPMENT avslutat nuvarande titel/Närvaro-uppdrag** innan nytt implementationsuppdrag. Teknisk implementerbarhet och knappmappning ska därefter kontrolleras med riktig Atari 2600/RetroN 77/Stella. Mekanisk A/B-position kan inte ställas om av ROM:en; om reglaget fysiskt står på B vid start är B valt. |

**Giltighet och vänteläge:** Detta är en beslutad framtida användarkontroll, inte instruktion att avbryta eller expandera pågående ROM DEVELOPMENT Issue #8. MAIN ger en separat implementation order **efter att användaren skickat nuvarande ROM-leverans**. Den nya A/B-funktionen måste därefter testas i riktig emulator och RetroN 77-kartläggningen. Eventuella gamla textval (KAM/FRI) och SELECT-menylogik försvinner först när den nya implementeringen är verifierad, inte genom detta dokumentbeslut.

## Issue #8 handoff verified and post-Issue #9 assigned – 2026-11-22

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-038 | 2026-11-22 | ROM DEVELOPMENT levererade uppdaterad horisontell titel MELLANRUM och en rent visuell, ofullständig Närvaro; MAIN hämtade native DASM ROM från CI och fick 4 096 bytes, SHA `a9531d5bbbff033711fbe54f8688b8e0259640e0a9a284c8ab585eea415c0bd5`. Stella-bilder visar titel i produkt-ROM och silhuett i **separata instrumenterade testvarianter** | DEV_IMPLEMENTATION_RECEIVED / NATIVE_HASH_VERIFIED / REAL_STELLA_VISUAL_OBSERVED / NOT_RELEASE | [MAIN intake](MAIN_ROMDEV_ISSUE8_INTAKE_2026-11-22.md), [CI run 45073465951](https://github.com/Odourman/mellanrum/actions/runs/45073465951), Draft PR #4 HEAD `eea143...`; ej full 15-rums joystickreplay |
| MEL-039 | 2026-11-22 | Nu när Issue #8 har levererats genomförs MEL-037 som **ett separat auktoriserat ROM DEVELOPMENT-uppdrag**: vänster fysisk Difficulty A/B för lägen, ingen joystick/SELECT-meny | IMPLEMENTATION_ORDERED / NOT_YET_IMPLEMENTED | [Order](MAIN_TO_ROMDEV_AB_HARDWARE_ONLY_2026-11-22.md), [Issue #9](https://github.com/Odourman/mellanrum/issues/9). Ny ROM-SHA ska sedan styra Pachinko 2.0 och independent Verification. Ingen merge/release |

**Observera:** MEL-032/033:s nya titel- och Närvarokrav är implementerade enligt utvecklaren och delvis synliga i MAIN-kontrollerade Stella-bilder. MEL-037 A/B är fortfarande **inte** implementerat. Godkännande av bildmaterial eller bygget får inte likställas med ett independent gameplay- eller ljud-PASS.

## Implementation #9 intake and full-system Pachinko test gate (2026-11-22)

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-040 | 2026-11-22 | MEL-037 vänster fysiskt Difficulty A/B har implementerats av ROM DEVELOPMENT; A=Kampanj, B=FRI, endast konsolväxel, FIRE startar, ingen joystick/SELECT-lägesmeny. MAIN verifierade **4096-byte ROM från två Actions-arkiv** med SHA `e9ea87d381bcf8da39ec055d7d6951ceff97b21d3a798addd10fbbe540c5e974`. Produktsource SHA `6cb862...`; PR #4 evidens HEAD `49eb168...`; Draft/unmerged. | DEVELOPER_IMPLEMENTATION_RECEIVED / MAIN_NATIVE_HASH_PASS / STELLA_AB_BLACKBOX_OBSERVED / NO_RELEASE | [MAIN intag](MAIN_FINAL_AB_ROM_INTAKE_2026-11-22.md), Actions 45075716636 / 45075039996; tidigare MEL-037 `DEFERRED` historik nu ersatt i aktuellt projektläge. Faktiska SWCHB/RAM-transkript ännu NOT_VERIFIED |
| MEL-041 | 2026-11-22 | MAIN fryser ovanstående A/B-ROM-bytes och utfärdar [fullständig PACHINKO 2.0 Github Actions diagnostikorder](MAIN_TO_PACHINKO_2_0_FINAL_AB_E9EA_FULL_TEST_2026-11-22.md), inklusive riktig 15-rums joystickgenomspelning, grafik/TIA, TIA-ljud/WAV, A/B, seedad adversariell stress, cykler/scanlines och evidens. | TEST_ORDER_ACTIVE / FULL_SUITE_NOT_RUN | [Pachinko Issue #7](https://github.com/Odourman/mellanrum/issues/7); Stage0 ska ej längre invänta framtida A/B-SHA, testet är bundet till `e9ea87d3...`; independent Verification #5 separat |

**Supersession:** MEL-040/041 ändrar status, inte originalregler: MEL-037 är fortfarande designbeslutet, A/B är nu implementerat och bildobserverat, men inte independent verifierat. MEL-039:s `NOT_YET_IMPLEMENTED` var sant vid dåvarande tidsstämpel men är historik, ej aktuell status. Inga nya gameplayändringar eller release har auktoriserats.

## PACHINKO 2.0 emulator evidence and raster followup (2026-11-22)

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-042 | 2026-11-22 | MAIN checked true PACHINKO Gopher real-input **2×15/15** and Stella/libretro **3×15/15** room routes on frozen E9EA ROM, plus actual emulator WAV samples; does **not** count as independent Verification, human playtest or release approval | REAL_EMULATOR_ROUTE_EVIDENCE_RECEIVED / DIAGNOSTIC_PARTIAL | [Original-artifact review](MAIN_PACHINKO_2_0_E9EA_INTERIM_INTAKE_2026-11-22.md); Gopher Actions 45077617532; Stella 45078424709; audio 45078436099. Gopher 166/166 mode/room/beat checkpoints, Stella real original PNG/video callbacks |
| MEL-043 | 2026-11-22 | Native Gopher2600 TV reports stable **261** scanlines for 119/119 frames twice versus NTSC 262 acceptance; old developer 262 CPU-model PASS cannot substitute. MAIN opens **separate diagnostic-only** cross-emulator RCA [Issue #12](https://github.com/Odourman/mellanrum/issues/12), **not** a code change. No PR4 modification, no merge/release. | P1_RASTER_DISCREPANCY_CONFIRMED_IN_GOPHER / ROM_CAUSE_UNCONFIRMED / IMPLEMENTATION_NOT_AUTHORIZED | [PACHINKO Issue #11](https://github.com/Odourman/mellanrum/issues/11), native artifact 14775931750, [MAIN intake](MAIN_PACHINKO_2_0_E9EA_INTERIM_INTAKE_2026-11-22.md). Stella scanline audit NOT_RUN; troubleshoot with known 262 control ROM |

**No gameplay canon change** made by MEL-042/043. Product ROM remains exact `e9ea87d3...`; any confirmed future fix will require separately authorized code change, new immutable SHA and new Pachinko/Verification checks. Earlier MEL-041 full test mandate remains active and only partial cases have real evidence so far.

## Ny symbolpalett och TIA-fördelning – användarens formbeslut (2026-11-23)

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-044 | 2026-11-23 | **Designriktning godkänd:** de två påhittade, rituellt/runinspirerade tecknen (ersätter visuellt STEN och UTGÅNG) **och spelarens markör ska vara rödorange i samma färgfamilj**. Ugglan ska i möjligaste mån ha samma färg som barrträden och får avsiktligt vara svårare att hitta. Två tecken ska ha olika form; ingen direkt etikett/förklaring för spelaren. **Föreslagen** TIA-allokering: PF=träd, BL=abstrakt uggla, P0/P1=två olika tecken med samma rödorange färg, M0=rödorange markör (delar P0:s färg). | USER_VISUAL_DIRECTION_APPROVED / TIA_ALLOCATION_TECHNICAL_PROPOSAL_ONLY / NO_ROM_IMPLEMENTATION_AUTHORIZED | Användarens diskussion om egen mystisk symbolvärld och precisering av färgen till rödorange (ersätter tidigare 'orange'); verifiera färgkontrast över alla tre akter, träffsäkerhet/igenkänning, markörens rörelse, 4K utrymme och 6507/TIA raster. Separat GRAPHICS/ROMDEV förstudie krävs; status för faktiska sten/utgångspositioners byte är OPEN, ingen regel-/rumsändring beslutad |

**Avgränsning:** Detta är designavsikt, inte en bekräftelse på att ball/missile kan rita önskade former eller att de 15 rummen ska få andra logiska positioner. Original-ROM `e9ea87d3...` och aktiv PACHINKO/VERIFICATION behåller sin oförändrade identitet; en framtida ändring kräver uttryckligt godkänt implementationsscope, ny ROM-hash och nya tester.

## Förtydligande efter GRAPHICS-koncept (2026-11-23)

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|

| MEL-045 | 2026-11-23 | **Korrigering/precisering av MEL-044:** stenens och utgångens **synliga gestalter ska ersättas av två olika mystiska symboler**, i samma rödorange färgfamilj som markören. **Ugglans färg är INTE bunden till trädens färg**; tidigare förslag om kamouflage var ett tekniskt försök att lösa registerdelningen, inte ett krav. Konkreta TIA-objekt och ugglans slutliga visuella färg/form är öppna inför teknisk prövning. | USER_DESIGN_CLARIFICATION / SYMBOL_DESIGN_APPROVED / OWL_COLOR_OPEN / PRODUCT_IMPLEMENTATION_NOT_AUTHORIZED | Användarens direkta korrigering efter GRAPHICS-paketets överlämning; supersedes endast ugglans färgbundenhet och tvärsäkerhet om objektfördelning i MEL-044. Övriga uttryckliga krav, gameplay/koordinater, fryst ROM och testgrindar oförändrade |

**Supersession:** MEL-045 ersätter i MEL-044 endast antagandet att ugglan ska ha samma färg som träden. PF/BL/P0/P1/M0 är en kandidat, inte gällande teknisk arkitektur. GRAPHICS har rekommenderat "Brytning / Kretsrest" (symbolpar 1) som *förslag*, men användarens slutliga symbolparval och teknisk ROM-feasibility är ännu inte godkända. Originalmaskerna behöver levereras/inspekteras separat.

## Bindande designprioritering efter 30-tricksgenomgång (2026-11-23)

| ID | Datum | Beslut eller fråga | Status | Källa / avgränsning |
|---|---|---|---|---|
| MEL-046 | 2026-11-23 | **Stenen och utgången ska visuellt bli två olika mystiska symboler. Ugglan MÅSTE fortfarande vara igenkännbar som en uggla**, inte en punkt eller ett oigenkännligt BL-streck. **Träden bör vara gröna. Alla övriga färger är öppna för bästa tekniskt och konstnärligt fungerande lösning**, inklusive symbolernas tidigare rödorange och markörens tidigare rödorange (nu preferenser/förslag, **inte** hårda färgkrav). Ingen särskild färgkoppling uggla/träd eller fast PF/BL/P0/P1/M0-fördelning är auktoriserad. | USER_DESIGN_PRIORITY_APPROVED / REPLACES_CONFLICTING_MEL-044_AND_MEL-045_COLOR_AND_OWL_ASSUMPTIONS / NO_ROM_IMPLEMENTATION_AUTHORIZED | Användarens uttryckliga korrigering efter granskning av samtliga 30 tricks. Prioritet: 1 två distinkta mystiska symboler 2 uggla visuellt som uggla 3 gröna träd 4 färger/markör/objektfördelning väljs efter verklig TIA-rasterfeasibility. ROOM coordinates/logic remain unchanged unless separately authorized |

**Supersession:** MEL-046 är aktuell canon för ovan angivna visuella mål, och supersederar motsägande MEL-044 och MEL-045. Brytning/Kretsrest är GRAPHICS-förslag, inte slutvalt av användaren. Fryst E9EA ROM och aktiv test/Verification påverkas ej.

## U3-godkännande och separat fullspelsauktorisation – 2026-11-23

| ID | Datum | Beslut/mandat | Avgränsning och källor |
|---|---|---|---|
| MEL-047 | 2026-11-23 | **USER_VISUAL_APPROVED:** horisontellt spegelvänd **U3 Vingkropp** med lodrät näbb och **tre vinganimationsrutor utan ögonblinkning**. Exakt 8-byte top-down: **B0** `18 7E DB F7 F7 7E 7E 24`, **B1** `18 7E DB F7 F7 FF BD 24`, **B2** `18 7E DB F7 F7 FF FF 24`. Källformat 9-byte bottom-up inklusive nollraden: B0 `24 7E 7E F7 F7 DB 7E 18 00`; B1 `24 BD FF F7 F7 DB 7E 18 00`; B2 `24 FF FF F7 F7 DB 7E 18 00`. Exakta frames accepterade som **utseende**, föreslagna animationstider och val av färg inte separat godkända. | [GRAPHICS användarintag](https://github.com/Odourman/mellanrum/issues/13#issuecomment-7088461360), [verifierad portabel data](https://github.com/Odourman/mellanrum/blob/graphics/u3-user-accepted-handoff-20261123/design/u3-user-accepted-handoff/U3_SELECTED.json). **S3:s exakta pixlar och Närvarons B-PF2-frames är användarpreferenser/designförslag, inte egna final-art-PASS.** |
| MEL-048 | 2026-11-23 | **Separat, ny uttrycklig användarauktorisation i [Issue #15](https://github.com/Odourman/mellanrum/issues/15)**: ROM DEVELOPMENT får färdigställa en **ny** komplett spelkandidat med U3/S3/Närvaron och improvisera inom skyddade spelregler. Detta **supersederar äldre 'NO_PRODUCTION_IMPLEMENTATION' endast för ny kandidat**, **inte** för frysta PR #4 eller fri merge/release/canon-avvikelse. Ny 4096-byte ROM SHA `45d3422371d41bf896c0ac0076c57d93e600dcf7f4a1e51d4d352312fce8d7a7`, [Draft PR #16](https://github.com/Odourman/mellanrum/pull/16) på `56d70c316031bf55a5260e1fbbe0fe187c55f297`; development-resultat dokumenterade men **independent Verification pending**. | [Användarorder Issue #15](https://github.com/Odourman/mellanrum/issues/15), [ROMDEV sluthandoff](https://github.com/Odourman/mellanrum/issues/15#issuecomment-7088832924), [MAIN independent Verification #17](https://github.com/Odourman/mellanrum/issues/17) och [PACHINKO #18](https://github.com/Odourman/mellanrum/issues/18). Utvecklarens Gopher/Stella PASS är inte självständig release-verifiering. |

**Historiska avgränsningar:** MEL-044/045/046:s äldre förstudie- och färgformuleringar får inte åberopas som förbud mot den uttryckligt senare begränsade Issue #15-implementationsauktorisationen. MEL-046:s visuella grundkrav består. **U3 godkänd art i MEL-047 ≠ S3/Närvaro-slutgiltigt konstgodkännande ≠ färdigställa/merga/releasa på eget bevåg.**

## Användaråterkoppling efter faktisk PR #16-video och ny MAIN-testning – 2026-11-23

| ID | Datum | Nytt beslut/krav | Status och avgränsning |
|---|---|---|---|
| MEL-049 | 2026-11-23 | **USER_AUDIO_DIRECTION:** Byt det i början brusdominerade ljudet mot **mycket mörka droneljud i titel/start/inledning**; spara korta skrovliga/brusande effekter främst till **Närvarons framträdanden**. Använd autentiska Atari 2600/TIA-kanaler, inte inlagd modern ljudfil. | USER_AUDIO_CHANGE_AUTHORIZED_FOR_NEW_CANDIDATE / SOUND_FINAL_LISTENING_PENDING. [Teknikuppdrag #20](https://github.com/Odourman/mellanrum/issues/20). Ingen förändring av frysta PR #16 `45d342...` eller gamla PR #4, ingen merge/release. Bekräfta i faktisk emulerad TIA-inspelning före slutlig konstnärlig acceptans. |
| MEL-050 | 2026-11-23 | **USER_GAMEPLAY_DIFFICULTY_CONCERN CONFIRMED BY MAIN LOCAL NATIVE STELLA DIAGNOSTIC:** 14/15 ursprungliga rum i nuvarande PR #16 löser sig själva utan joystick/FIRE efter normal rumsstart. I-02 ej löst efter 36 000 idle-frames (10 min). Ingen gameplayinteraktion krävs i 14/15 rumssegment, även om man fortfarande måste trycka FIRE mellan rummen för att avancera. | P1_USER_EXPERIENCE_AND_DESIGN_RELEASE_BLOCKER / EXISTING_CANON_UNCHANGED / DESIGN_REMEDIATION_PROPOSAL_REQUIRED. [Exakt diagnostic evidence](https://github.com/Odourman/mellanrum/blob/review/pr16-passive-idle-evidence-20261123/diagnostics/passive-idle-20261123/MAIN_REAL_STELLA_RESULTS.md) och [designuppdrag #19](https://github.com/Odourman/mellanrum/issues/19). Ändra inte V5.1:s fem geometrier/15 koordinater, regler, mapper eller release utan separat beslut om reviderad canon och implementeringsscope. |
| MEL-051 | 2026-11-23 | **USER_CURSOR_CLARIFICATION:** tre primära spelarmarkörstillstånd ska vara neutral, godkänd, nekad. Separat specialtillstånd vid kapning av Närvaron får finnas och ska inte misstolkas som ett fjärde primärt val. | UI_ART_REVIEW_OPEN; current ROM implements 4 `ackType` statuses only as M0 hardware widths 1/2/4/8 pixlar, while 4 predeclared 8×8 `CursorIdle/Ack/Denied/Intercept` graphic tables are NOT referenced by active renderer. Ingen separat slutacceptans av symbolformen eller ny rasterimplementation. |

**Prioritet:** MEL-050:s verkliga 14/15 passiva auto-vinster är en allvarlig designgrind trots starka tidigare emulator-/stresstestresultat; dessa tidigare bevis var korrekta inom sitt begränsade scope men saknade nollinmatningsgrinden. Förlängning/långsammare uggla eller en trivielt krav på valfri FIRE-tryckning är inte en tillräcklig designlösning. Användarens uttalade kritik ger inte automatiskt fri behörighet att ändra alla skyddade rum/regler tyst. MEL-049 är däremot en uttrycklig ljudändringsbegäran med avgränsat implementationsmandat.

## MELLANRUM cartridge ROM size upper bound – user decision 2026-11-23

| ID | Datum | Beslut | Omfattning och skydd |
|---|---|---|---|
| MEL-052 | 2026-11-23 | **USER_APPROVED NEW MAXIMUM CART_ROM = 32 KiB** (32768 bytes) for future MELLANRUM candidates. Prior `4 KiB unbanked` is **not** a mandatory target or artistic virtue. A standard **F4 32 KiB bank-switched Atari 2600 cartridge** (eight 4 KiB banks) is historically compatible with an unmodified original Atari 2600 when implemented with appropriate cartridge logic; Atari's original *Fatal Run* is a 32 KiB example. No additional coprocessor or non-standard console modification is authorized by this decision. | Design and implementation planning may budget up to 32 KiB **where justified**. Do not fill 32 KiB gratuitously. Smaller 4K/8K/16K outcomes remain acceptable; an image with 24 KiB used may still require physical 32 KiB/F4 image/mapper layout. The Atari 2600's 128-byte RIOT RAM, TIA player/missile/PF, 6507 speed and 76 cycles/scanline limits remain. [Stella bankswitch docs](https://stella-emu.github.io/docs/) and [Fatal Run cartridge reference](https://www.atariprotos.com/2600/software/fatalrun/fatalrun.htm). **No ROM mapping, code, canonical room coordinates, gameplay rules, release, or new implementation step is changed or individually authorized here.** Future mapper choice must be explicit in separately authorized new candidate implementation, with bank layout, reset/IRQ vectors, F4 hotspots, cross-bank jumps, clean DASM, authentic Gopher/Stella, original-Atari cartridge hardware validity, and user RetroN 77 Stella 7 SD/physical cart compatibility evaluated distinctly. Preserve immutable Draft PR #16 source SHA `56d70c316031bf55a5260e1fbbe0fe187c55f297` and original 4 KiB ROM SHA `45d3422371d41bf896c0ac0076c57d93e600dcf7f4a1e51d4d352312fce8d7a7`, plus frozen PR #4/E9EA. |

**Rationale:** The new room-design gate [Issue #19](https://github.com/Odourman/mellanrum/issues/19) found 14/15 passive zero-input wins in the original PR #16 and the user wants genuinely meaningful interaction; [audio Issue #20](https://github.com/Odourman/mellanrum/issues/20) needs authentic low TIA drone and a contrasting noise vocabulary for Närvaron. ROM capacity expansion can relieve code/data/graphics/audio space pressure, but **does not itself solve the level-design flaw or increase RAM/TIA cycles**. A change to 32 KiB *maximum* is not a command to immediately produce a 32 KiB ROM.

## MELLANRUM ROM limit correction — explicit later user decision 2026-11-23

| ID | Datum | Bindande beslut | Omfattning och skydd |
|---|---|---|---|
| MEL-053 | 2026-11-23 | **USER_FINAL_NEW_MAX_ROM = 16 KiB (16384 bytes)**, superseding prior **MEL-052 32 KiB limit** for future MELLANRUM candidates. **Preferred standard mapper: F6 / four 4 KiB banks**, without an unnecessary coprocessor, extra cartridge RAM, console hardware modification or extra accessory. 16 KiB is a **hard upper limit** unless user explicitly revises it again; 4 KiB/8 KiB remain valid when sufficient. User asks that this capacity improve game quality rather than act as artificial restriction. | **MEL-052 SUPERSEDED for ROM-size maximum; its historical approval remains in the log, not active authority.** Do not silently use F4/32 KiB or larger ROM. F6 compatibility supported by [Stella docs](https://stella-emu.github.io/docs/) and [RetroN77 compatibility reports](https://forums.atariage.com/topic/280100-retron77-compatibility-list/page/10/), but end-to-end original Atari NTSC/RetroN77 Stella7 SD/cardridge remains to be actually tested. More ROM allows distinct 15-room state/geometry and solver data, real TIA drone/enhanced sound sequence, distinctive cursor acceptance UI and Presence/animation variants, but DOES NOT increase 128B RIOT RAM, available TIA objects/audio channels or per-scanline 6507 time budget. **User's size choice is architecture/budget authorization, NOT authorization to implement revised V5.1 geometry/rules, to start next separate game-implementation step, or to merge/release.** Keep frozen old 4K Draft PR#16 HEAD `56d70c316031bf55a5260e1fbbe0fe187c55f297`, binary SHA `45d3422371d41bf896c0ac0076c57d93e600dcf7f4a1e51d4d352312fce8d7a7`, and original PR#4 intact. Reworked game design and true no-input tests remain Issue #19 pending explicit design canon approval; scoped audio redesign remains Issue #20. |

**Latest authority:** MEL-053 **16 KiB ceiling overrides MEL-052's 32 KiB**; the previous proposal of “16 KiB preferred with 32 KiB fallback” is no longer authorized. Any actual new ROM hash/bank scheme requires separate tracked implementation and completely fresh source/campaign/idle/graphics/audio/raster/stack/physical compatibility tests; prior 4K source-hash evidence is not portable.

## Ny uttrycklig fullproduktionsauktorisation – 2026-11-23 (senare än MEL-053)

| ID | Datum | Senaste bindande beslut | Avgränsning och supersession |
|---|---|---|---|
| MEL-054 | 2026-11-23 | **USER_AUTHORIZED_COMPLETE_AUTONOMOUS_MELLANRUM_VNEXT_DEVELOPMENT**, fullständig ny spelkandidat, högst **16 KiB (MEL-053)**, konventionell **F6 4×4 KiB** föredras, **omdesign av samtliga 15 rum och nödvändiga regel-/geometriförändringar är nu uttryckligen auktoriserad för den nya kandidaten**. ROM DEVELOPMENT får självständigt lösa tekniska och spelmässiga problem utan mikrogodkännanden, bevara originalets konstnärliga kärna enligt gällande användarbeslut och dokumentera alla kanonavvikelser. Obligatorisk genomgång av **alla 30 Atari 2600-tricken**, använd bara de som faktiskt hjälper och går att bevisa i riktig emulator. Läs tillgänglig Atari-research i Google Drive som rådgivande teknik, inte andra projekts canon. Även tidigare användarönskad **mörk autentisk TIA-drone** i början och **brus kopplat till Närvaron**, samt tydlig markör neutral/godkänd/nekad, ska ingå. | [Ny fullständig implementationsorder Issue #21](https://github.com/Odourman/mellanrum/issues/21), bygger på senare uttrycklig användarinstruktion samma dag. **Supersedes tidigare "Issue #19 endast designförslag/separat tillstånd före geometri- och regeländring" och "Issue #20 endast ljudimplementation" som begränsningar för just den nya integrerade kandidaten**. Historiska Issue #19- och #20-fynd kvarstår som krav. Original Draft [PR #16](https://github.com/Odourman/mellanrum/pull/16) HEAD `56d70c316031bf55a5260e1fbbe0fe187c55f297`, ROM SHA `45d3422371d41bf896c0ac0076c57d93e600dcf7f4a1e51d4d352312fce8d7a7`, och fryst PR #4 får inte ändras. Ny branch + ny ROM/SHA + ny Draft PR krävs. Detta är **utvecklingsauktorisation, inte förhandsgodkänd slutcanon, ändring av konstnärlig kärna, merge, release eller oberoende Verification/Pachinko**. |

**Förändringsdisciplin:** Endast nödvändiga och motiverade förändringar inom den autentiska experimentella/dadaistiska skogsidentiteten (uggla/träd/sten/Närvaron, 3 akter/15 rum) är delegerade. ROM DEVELOPMENT får dokumentera avvikelser och bygga klart utan att fråga om varje rum; slutlig konstnärlig acceptans och release ägs fortsatt av användaren. 16 KiB är fast kapacitetstak, inte krav på utfyllnad.

## MEL-055 – ny separat användarauktorisation: faktisk 16 KiB F6-utbyggnad (2026-11-23)

| ID | Datum | Senaste explicita beslut | Avgränsning och supersession |
|---|---|---|---|
| MEL-055 | 2026-11-23 | Användaren vill **inte längre nöja sig med den 4 KiB-stora vNext-kandidaten**; ger ROM DEVELOPMENT **ny, separat och uttrycklig implementationstillåtelse** att självständigt **utveckla/förbättra MELLANRUM till en verklig 16 KiB (16384 bytes) F6-bankväxlad ROM**, med materiellt bättre spelmekanik, fler nyanser i 15 rum, grafik och genuin TIA-drone/Närvaro-ljud. Den extra kapaciteten ska göra spelet upplevt bättre, inte fyllas med tomma banker/utfyllnad; 30 Atari-trick och Drive-research ska utnyttjas selektivt och bevisas i nya emulatorkörningar. | [Fullskalig nästa implementationsorder Issue #26](https://github.com/Odourman/mellanrum/issues/26). Detta **skärper MEL-053:s äldre 16 KiB-tak och MEL-054:s 4 KiB-tillåtelse** till ett **faktiskt 16 KiB F6-mål för en NY spelkandidat**, inte ändring av historiskt tidigare beslut för äldre kandidater. Förra [PR #23](https://github.com/Odourman/mellanrum/pull/23) HEAD `2a6794f42b2991231a4927cc8c1f5dcdd291bc9b`, ROM `63e719a362ae2eb5689484ca7c28c628b495a2843723898ebec3fe6374c43bdc`, samt tidigare PR#16/PR#4 och deras bevis ska förbli orörda, Draft/unmerged. [Verification #24](https://github.com/Odourman/mellanrum/issues/24) och [Pachinko #25](https://github.com/Odourman/mellanrum/issues/25) gäller ENDAST gammal PR23 4 KiB SHA och kan inte verifiera ny 16 KiB SHA; ny separat oberoende granskningsorder krävs för ny kandidat. Ingen merge/release eller slutlig konstnärlig acceptans ingår i mandatet. |

**Exakt förtydligande:** 16 KiB är här både användarens hårda kapacitetstak och det **positiva produktionsmålet (genuin 16 384-byte F6-binärram)** för Issue #26. Att ensam artificiellt fylla upp den befintliga 4 KiB-ROM:en till 16 KiB uppfyller inte uppdraget. Äkta TIA/6507/RIOT och originalkassettstandard utan extra RAM/hjälpprocessor är oförändrade hårdvarukrav. Om relevanta meningsfulla förbättringar inte kan byggas ska utvecklaren rapportera begränsningen snarare än fabricera nyttan. Dessa krav gäller bara den nya separat auktoriserade implementationen.

## MEL-056 – separat ny implementationsauktorisation efter fullständig videogranskning (2026-11-23)

| ID | Datum | Senaste uttryckliga användarbeslut | Scope / auktoritet och skydd |
|---|---|---|---|
| MEL-056 | 2026-11-23 | **USER_AUTHORIZED_FINAL_ARTISTIC_GAMEPLAY_REDESIGN_IMPLEMENTATION**, "Ok,gör en ny prompt åt Rom development. Låt den göra Följ dina rekommendationer till ett klart spel." ROM DEVELOPMENT får självständigt **IMPLEMENTERA** alla rekommenderade förändringar från MAIN:s genomgång av verklig 16KiB PR27-video och bygga en ny komplett **äkta 16384 byte F6 NTSC** spelkandidat. Prioritet P1: **15 genuint mer mångstegiga och varierade banor**, meningsfulla val och rättvis återkoppling; **tre markörformer som faktiskt ser olika ut** neutral/godkänd/nekad samt extraordinär Närvaron-interception, med riktiga Stella-bilder; mörk, läsbar akt III, synligare barrträd/uggla/sten/utgång, kraftigare negativrums-Närvaro, rikare och mindre 4,267-sekundsrepetitiv TIA-drone och avslut som inte bara fryser/stängs av. Alla 30 relevanta trick/Drive-research värderas på nytt och används när de ger faktisk vinst. | **Full implementation order [Issue #32](https://github.com/Odourman/mellanrum/issues/32).** Ersätter tidigare "bara designförslag, ingen ROM-ändring" i [#30](https://github.com/Odourman/mellanrum/issues/30) och [#31](https://github.com/Odourman/mellanrum/issues/31) **enbart för NY separat full spelkandidat**, inte retroaktiv ändring av testad PR27. Fryst [Draft PR #27](https://github.com/Odourman/mellanrum/pull/27) HEAD `178d915a5395e2b62857886a3c60dd254af858d2`, ROM `7ce777dc273e1c30d8621843052e941ced41fcf2961bcdf835576a11c9592446`, samt PR23, PR16, PR4 **får inte modifieras**. Ny utvecklingsgren, nytt ROM-SHA, nya riktiga DASM/Stella/Gopher-tester behövs. Befintliga oberoende [Verification #28](https://github.com/Odourman/mellanrum/issues/28) / [Pachinko #29](https://github.com/Odourman/mellanrum/issues/29) gäller ENDAST den gamla PR27-checksumman och inte automatiskt nya ROM:en; ny oberoende verifiering krävs efter implementation. Konstnärlig slutacceptans, physical Atari/RetroN77, merge och release är fortfarande **inte auktoriserade**. |

**Förtydligande:** Prompten är faktisk implementationsauktorisation för hela den nya kandidaten; den godkänner inte okända framtida scopeändringar utanför MELLANRUM:s tre grundmotiv (barrträd, autonom uggla, sten), negativa Närvaron och tre akter. En optimerad botgenomspelning på 3m52s eller 92 % bildrutor utan styrning är en signal om låg interaktionstäthet men **inte** ensam vetenskaplig evidens för mänsklig nybörjarsvårighet. Kräv både verkliga emulatortester och ärligt märkt användar-/människoplaytest, utan påhittade PASS.
