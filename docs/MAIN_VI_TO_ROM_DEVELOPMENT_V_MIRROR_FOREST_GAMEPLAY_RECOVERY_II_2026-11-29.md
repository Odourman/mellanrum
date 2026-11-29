# MELLANRUM: SKOGEN SOM LYSSNAR
# MAIN VI → ROM DEVELOPMENT V
# MIRROR FOREST – GAMEPLAY RECOVERY II
## Fullständig implementationsorder, 2026-11-29

## 0. STARTPROMPT OCH MANDAT

Du är ROM DEVELOPMENT V för MELLANRUM: SKOGEN SOM LYSSNAR, Atari 2600.

Läs hela denna arbetsorder och genomför uppdraget fullt ut. Användaren har uttryckligen sagt: "Följ dina egna rekommendationer och gör en stor prompt, som en fil, till Rom development. Improvisera utefter dina egna rekommendationer. Ta utvecklar ansvar."

Den föregående diskussionen gäller ensidig spegelträdsinteraktion, stenens faktiska funktion, bristande begriplighet, ljudets återkoppling, ugglans flygning, pusslens utformning och fullständig audiovisuel granskning. Detta är ett nytt separat implementationsmandat för en spelbar MIRROR FOREST-kandidat, inom just detta scope. Det ersätter den tidigare diagnosgränsen för detta uppdrag, inte tidigare frysta referenser eller andra specialists uppdrag. Användaren delegerar de normala tekniska utvecklarbesluten inom denna inriktning. MAIN:s föreslagna regler nedan är designmål för kandidaten, inte ett påstående att en otestad ny mekanik redan godkänts som slutlig canon.

Ta ansvar för alla normala utvecklarfrågor. Improvisera när ett tillvägagångssätt inte fungerar. Fortsätt från fungerande checkpoints. Prioritera spelbarhet, konstnärlig kvalitet och verifierbara resultat. Stanna inte vid en plan eller en modell om en fungerande riktig ROM kan levereras. Genomför faserna i samma uppdrag utan att begära mikrogodkännanden. Faserna är interna kontrollpunkter, inte separata tillstånd att starta andra specialister.

Du får skapa isolerade tekniska experiment, genomföra källstudier, utveckla modeller, omarbeta alla 15 rum, implementera, optimera, bygga, utvecklartesta, korrigera och publicera en ny separat Draft PR och komplett evidens. Ändra inte frysta PR62/64/65/66 eller huvudbranchens produktkod. Ingen merge, tagg, release eller påstådd oberoende Verification/Pachinko/physical PASS. Inget mandat att starta en annan chatt genom GitHub. Mänsklig acceptans och större avsteg från den konstnärliga identiteten är fortfarande användarens beslut. Om ett hårt krav inte kan uppfyllas, redovisa konkret blockerande bevis och leverera bästa ärligt märkta experimentkandidat utan att smyga in en annan mekanik.

## 1. KÄLLOR, PROVENIENS OCH STARTPUNKT

Repository: https://github.com/Odourman/mellanrum
Projekt-Drive: https://drive.google.com/drive/folders/1rO3ZTTBgyZZhqOx1WCxevM6sE3CrvUcl

Kontrollera automatiskt att GitHub, Google Drive, Project Sources, tillgängliga plugins och byggmiljöer fungerar. Läs AGENTS.md, docs/DECISIONS.md, docs/CURRENT_PROJECT_STATE.md, docs/SOURCE_REGISTRY.md, relevanta senare användarbeslut, godkända original och senaste överlämningar. Statusfiler på main är historiska i delar. Verifiera faktiska PR, branches, commits, ROM-bytes och Actions. Följ auktoritetsordningen; använd inte Memory som canon. Bevara historiska beslut och notera uttrycklig supersession inom detta uppdrag.

Exakt fryst referens:
- PR66 https://github.com/Odourman/mellanrum/pull/66
- Branch romdev/pr65-gameplay-recovery-20261129
- HEAD 94433a6a03e56460f21d28365382e6f78b5cea55
- ROM SHA-256 2d19e23034a434dfd8cc40de5ba0b8bce49ed542e465296403477548d8f1ebbf
- Git blob 4c29654cd897032fcafc11f7ef2d11faee715364
- experiments/gameplay_recovery_i/rom/bin/MELLANRUM_16K_NTSC_F6.bin
- Source: experiments/gameplay_recovery_i/rom/src/main.asm och data.inc samt rom/f6/
- Native CI https://github.com/Odourman/mellanrum/actions/runs/46210605137, artifact 15289617661, job 141183239122.
- ROM https://drive.google.com/file/d/1z4YmtubMYsE1vkE9J5aRjA_rJwhKEVKl/view
- Leverans https://drive.google.com/drive/folders/1kZtAE3om4z_FN7aWBLUbxd_KrbbQCpVe
- Evidens https://drive.google.com/file/d/17YAKarRXeq2ixi006cOXak8bLAYYsEtm/view (rapporterat 11040977 byte, SHA-256 2a3628ce9d78fb46302f0a66a29e2663d30daad4ea21cab7dc84a88a02b0b584)
- MAIN-handoff https://drive.google.com/file/d/1gq_m3_LKMfbbZ3F3lNE0ztjRXsFlTeY4/view
- Gameplayvideo https://drive.google.com/file/d/1Usd_71IjUQbbIIwI0IDlxijt1MdXz1wY/view
- Bana 3 jämförelse https://drive.google.com/file/d/1q0kIgFAg1WwHRPR-1DFkQOKr2TbEGul3/view
- Spelguide https://drive.google.com/file/d/1m5aVz2xn5t5jBqZ7wR2knQcvNoocBPWz/view
- Källpaket https://drive.google.com/file/d/1c2hd8zkTcu1qRDY4hGGleAHa-N5qfykW/view
- Publicerad handoff https://github.com/Odourman/mellanrum/issues/60#issuecomment-7248782338

PR65 mänskligt underkänd: SHA 59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498, HEAD 06f705d98a8411178816fa2c9c80e8d23a7cff64. PR62: HEAD c983df385fef2181b5bde09e92e34090b97bf520, SHA 4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace. PR64: HEAD 82929376a4e9b2e647032e795e1570f6c12cdfd2, SHA 2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7. PR58: HEAD c4ca55d6a2ed8e6dc6f7790b0e5ced998011e28a, SHA 4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5. Endast relevanta historiska jämförelser. PR58 var annan gameplayprototyp; inte en fungerande ersättning för aktuella 15 rum.

Tidigare oberoende PR65-rapport: https://github.com/Odourman/mellanrum/issues/60#issuecomment-7247463648
TEST TOOL LAB I: https://github.com/Odourman/mellanrum/tree/23b5a4a19f5c1dd52195ea966fdb0598d2bebfe4/diagnostics/test_tool_lab_i
Läs även aktuella 30 Atari-tekniker och tidigare projektöverföringsresearch från Drive. Bedöm varje tekniks nytta och använd endast de som ger mätbar fördel. Andra spels resultat är rådgivande.

Börja med att hämta och hasha faktiska PR66-bytes från GitHub, Drive och native CI. Bygg referensen två gånger med native DASM. Om referenserna skiljer sig: isolera avvikelsen innan utveckling; kalla inte olika binärer samma SHA. Använd separat arbetsgren från exakt kontrollerad PR66-commit, exempelvis romdev/mirror-forest-gameplay-recovery-ii-20261129, med egna experimentkataloger, CI och tät sparning av checkpoints. Ändra inte PR66:s branch.

## 2. PROBLEMBILD: VAD SOM ÄR BEVISAT OCH VAD SOM INTE ÄR DET

PR65:s gamla 96-frame logiska intervall och blind repulsion orsakade dålig mänsklig spelupplevelse. Utvecklaren reproducerade i Stella en naturlig bana 3-situation med (x,y,d,polaritet,öppet träd,timer,Närvaro) = (8,5,0,1,28,0,2), utgång (8,4). PR65 vände nedåt (8,6), PR66 gick in i utgången. PR66 använder rött söker/håller vid sten och blått söker utgång, 48-frame flyttförsök, 72-frame initial väntan, 32-frame interpolation, markörens första repeat efter 12 frames och fortsatt repeat 4, återväxt 5 ticks. Bevara förbättringarnas innebörd; utvärdera parametrar på nytt om spegelpusslen kräver det. Inga nya artificiella väntetider.

Utvecklarrapporten för PR66 anger 45/45 rum i tre stock Stella-kampanjer, 544 checkpoints, 29577 nåbara modelltillstånd, 384243 kanter, 0 dead states i begränsad one-edit-per-tick-abstraktion, 0 idle-vinster i modellen, 18k idle-callbacks. Detta är inte ett mänskligt PASS eller en garanti för alla inputtider.

Nyare VIDEO-testmaterial enligt användarens inlämnade rapport:
- MELLANRUM_PR66_PLAYER_PROFILES_AND_STRESS_EVIDENCE(1).zip, rapporterat 44,5 MB/420 filer.
- Sju profiler: strategen 2:50, otålige 3:10 (4 SELECT), utforskaren 3:22 (2 SELECT), nybörjaren 3:40, försiktige 3:18, speedrunnern 2:50, kaosspelaren 4:47.
- 7/7 genomspelningar, 105/105 rum, 86347 callbacks, 23:59 uppgiven speltid; separat stress 15/15, 5:55, 116/120 fulla block + 2 delvisa, 3 SELECT. Totalt rapporterat 120/120 och 29:54 video.
- Fem experimenterande profiler löste inga rum under sina begränsade fria försök; de gick sedan över till modellhjälp. Detta är varningssignal, inte fem faktiska mänskliga misslyckanden.
- Tio modell/ROM-avvikelser i två profiler, bl.a. FIRE registrerat en callback senare än förväntat. Grundorsak ej slutverifierad. Rum 15 längst i alla sju profiler.
- MAIN VI kunde inte öppna ZIP eller tidigare mänsklig video 1000048910.mp4 på grund av lokala verktygsfel. MAIN VI har inte gjort den begärda fulla video/PCM-granskningen. Sök exakt material i Project/Drive/Library och använd bifogat arkiv om det finns. Hitta inte på en videoobservation, hash eller ljudbedömning. Om materialet saknas: dokumentera det, hämta verifierad PR66-video och återskapa relevanta profiler i egen emulator. Märk nya inspelningar som nya, inte som original.
- PR65 oberoende strict FRI fas3: 1667094 int16-skillnader mot PR62, 7 TIA-ljudskrivningar 5 CPU-cykler tidigare efter start-FIRE. PR66 rapporterat exakt mot PR65 inom prövade profiler, ärvd avvikelse kvar. Det är inte automatiskt hörbar skada, inte heller en waiver. Full Gopherkampanj PR66 NOT_RUN.
- MAIN har live granskat PR66:s LatchFire, CampaignEdit, ToggleTree, FieldMove, RenderPlay, PoCStoneColor, AutoStateSound. De visar de faktiska tekniska problemen nedan. Kontrollera åter själv.

## 3. DESIGNMÅL: EN SKOG SOM PÅVERKAS VIA SIN SPEGELBILD

Användarens nya idé: "Vad tror du om man trycker på ett träd så försvinner bara dens respektive på andra sidan? Inte trädet man trycker på."

Gör detta till kampanjens centrala nya interaktionsregel. Originalskogen är speglad; varje interaktivt träd har en verklig motsvarighet på samma rad på motsatta sidan. Markera ett träd och tryck FIRE: just det valda trädet förblir synligt och blockerande, endast dess partner avlägsnas och blir passerbar. Inga båda-träd-försvinner-lösningar. Ingen grafisk illusion där osynligt träd fortfarande blockerar. Ingen falsk passage genom det kvarstående trädet. Spegelns asymmetri är avsiktlig och ska vara tydligt läsbar.

Prioritera bevarande av PR66:s en-öppning-policy: ett nytt giltigt trädval återställer föregående öppning och öppnar den nya, om det är säkert. FIRE på det kvarstående trädet vars spegel redan är öppnad bör återställa detta par, som en begriplig toggle; pröva modellen. Om användaren väljer den tomma, öppnade rutan bör det normalt nekas (ingen osynlig trädkontroll). Välj exakt regel och dokumentera den i maskinläsbart regelkontrakt och spelguide. Regrowth akt II/III ska utgå från faktiskt borttaget träd, inte båda. Behåll nominellt 5 ticks om bra; kalibrera om efter tester. Förhindra återväxt ovanpå ugglan eller genom dess aktiva förflyttningsintervall. Nytt trädval som skulle göra en farlig återväxt nekas utan att delvis ändra tillstånd. Gör detta för båda sidor, inte bara spegling av en kontroll. Rumsgränser och sten/utgång kan aldrig försvinna eller bli otillgängliga av oavsiktlig kartdata. FRI SKOG förblir separat installation, ingen automatisk kampanjmekanik.

Spelaren får påverka världen indirekt på två sätt: sten styr ugglans mål; träd påverkar andra sidan. Förstärk konstnärlig identitet genom konsekvent orsak/verkan. Gör inte skogen slumpmässigt oförutsägbar och kalla det dadaism. Spelmekaniken måste kunna läras, även om betydelsen förblir tvetydig.

Återkoppling:
- Valda trädet reagerar kort, men försvinner inte.
- Partnern försvinner tydligt och omedelbart, utan att resten av raden eller skogen blinkar.
- Kort distinkt TIA-klang och markörens godkända form signalerar giltig handling.
- Vid nekad handling ska annan markörform/ljud synas, ingen dold state change.
- Återväxt är synlig och hörbar, med subtilt förvarsel om möjligt.
- Prova enkel puls eller lokal negativrumsförändring, utan att förstöra godkända barrträdsformer. Färg får inte vara enda informationsbäraren när en diskret geometrisk signal är möjlig. Prioritera läsbarhet vid verklig 1x NTSC.

## 4. TEKNISK MIRROR FOREST-FÖRSTUDIE OCH IMPLEMENTATION

PR66:s LatchFire komprimerar x via MirrorX (0,1,2,3,4,4,3,2,1,0), pendingKey = speglad kolumn + GroupBase[y]. mapRows har åtta byte med fem vänsterbitspositioner. ToggleTree ändrar delad mapRows och pfbuf. RenderPlay sätter CTRLPF=$11 (reflekterad playfield). Enbart ny logik med samma speglade PF skulle ge falsk grafik; enbart ändrad PF ger falsk kollision.

Undersök minst följande genomförbara arkitekturer; välj enklaste som faktiskt klarar hårdvaran:
A. Speglad basmap + en aktiv ensidig undantagsnyckel (fysisk borttagen kolumn/rad eller packad nyckel med sidbit). Ändra inte delad grundmask vid ensidig öppning. Kontrollera fysisk candidateX/Y mot undantaget före vanlig mask. Använd befintligt slot/alias när säkert; beräkna faktisk borttagen partner som x'=9-x för det 10 kolumner breda koordinatsystemet.
B. Mid-scanline PF-uppdatering på relevanta rader: vänsterhalvans och högerhalvans korrekta masker i faktisk beam-order, med timing både för krona och stam, och speglingens PF0/PF1/PF2-orientering.
C. Specialkernel enbart för aktivt undantagsband/rad, statisk/dynamisk tabellmask eller precompute i befintlig scratch där liveness bevisas. Övriga rader fortsätter använda stabil speglad kernel. Om en lokal variant inte kan bära andra sprites/Presence, pröva alternativ asymmetrisk kernel eller omstrukturera bankkod/tidsbudget.
D. Vid behov packa separata sidmasker eller välj annan bevisat resurseffektiv representering. 128 byte RAM är absolut; ingen extra RAM. En idé i en rapport är inte en fungerande kernel.

Bygg liten diagnostisk ROM eller isolerad proof-of-concept på separat experimentväg, innan full integration. Visa vänster/höger val i flera kolumner/rader med krona, stam, gräns, uggla, markör, sten, utgång och Närvaro. Mät riktiga TIA-skrivtider, faktisk pixelmask samt kollision. Testa normala, mörka och störda scener. Stressa bankbyten, WSYNC, HMOVE, stack, spritepositionering och kritiska rasterlinjer. Bevisa 262 scanlines och 76 CPU-cykler per line, inga överskridna registerdeadlines. Granska reflekterad bitordning, båda sidor, inte bara en fin bild.

Implementera därefter i ny spelkandidat. Alla berörda kollisioner, OwlKey/slot0Key, intercepted, pendingKey, FieldMove, återväxt, SELECT/reset och coda-inträde måste följa fysisk position och skyddad livstid. FRI:s gamla regler och rendering ska inte oavsiktligt förändras. Coda och titelskärm får inte läcka öppnad ruta. Undvik att öka logisk state med nya bytes om packning eller säkert alias är bättre; visa verklig RAM-liveness och bank/ROM-budget. Var särskilt försiktig med $A0–$AF render scratch (16 byte återanvänd livstid, inte fritt RAM), $F6/$F7 canary/reserv och $F8–$FF stackområde. Använd inga förbjudna specialchip.

## 5. STENEN – BEVISA FUNKTIONEN OCH GÖR DEN BEGRIPLIG

Användarens observation: "Sedan ser jag inte i klippen om stenen verkligen fungerar som den ska."

Bevara tills test visar bättre lösning PR66:s röda attraktion och kvarhållande, blå frigörelse och riktning mot utgång. Ingen direktstyrd uggla, ingen teleportation. FieldMove väljer kollisionsfria föredragna riktningar och vid behov detour; det gör att rätt polaritet inte alltid innebär minskat avstånd i varje tick. Utred och dokumentera när avvikande riktning är nödvändig respektive onödigt förbryllande. Undvik att återinföra PR65:s blinda repulsion. Vid blått och fri direkt passage till angränsande utgång måste spelaren normalt kunna förvänta sig inträde; utred om prioriterad vinst när den är giltig krävs för begriplighet. Rött ska faktiskt hålla vid kontakt, även under idle. Ingen automatiserad vinst utan meningsfull spelhandling i de designade startlägena.

Gör följande kontroller i riktiga emulatorer med naturlig joystick, ingen RAM-injektion i gameplaybevis:
1. På samma bana/startläge: röd utan FIRE, faktiskt mål sten, väg och kontakt.
2. Röd vid kontakt: flera flyttförsök, stabilt kvarhållande. Blå FIRE: registrerat edge, polaritetsbyte, frigörelse, ändrat mål, faktisk förflyttning. Visa samma situation i kort A/B-video med frameindex och motsvarande ren video.
3. Blå till röd mitt i förflyttning; nästa logiska beslut följer rött; visuell animation får inte visa motsatt rörelse i orimligt lång tid.
4. Blockerad väg för båda polariteter; öppna endast spegelpartnern; kollision och faktiskt förändrad väg. Visa fritt alternativ, helt blockerat alternativ och förståelig feedback.
5. Bana 3 med tidigare near-exit-problemet: reproduktion eller närmaste legitima jämförbara scen på ny rumskarta. Om kartan ändras, bevara PR66 separat och märk inte gammal exakt state som ny. Följ med vinstregistrering, frameindex och position.
6. Närvarons påverkan i akt III; visa vad som ändras, att feedback inte ljuger om vem som växlade polaritet.
7. Negativa kontroller: FIRE på tom cell, gräns, utgång, uggla, lång hållning, dubbla tryck, olika tickfas, SELECT/RESET, ingen oavsiktlig stenväxling; FRI separat.
8. Per rum: kontrollera att stenskifte inte bara är dekorativt; identifiera rum där det behövs, är ett val eller medvetet inte behövs. Minst genuin meningsfull användning i alla tre akter.

Skapa verkliga visuella och auditiva reaktioner som kan förstås i 1x:
- Kort lokal färg-/luminanspuls eller liten diskret förändring kring samma godkända S3-stensymbol, inte ersatt med en ny generisk ikon.
- Två distinkta klanger och tydlig korrelation mellan FIRE, stensymbol/färg, förändrat mål och ugglans nästa rörelse.
- Synlig/hörbar signal när ugglan hålls vid stenen respektive lämnar den. Undvik omfattande extra spriteobjekt som inte ryms i TIA.
- Närvaro kan störa men ska inte dölja alla grundsignaler. Färgblindhet/låg kontrast: prova form- eller intensitetssignal som komplement.
- Mät input→state, state→render, state→ljud, och state→nästa flyttförsök. Ange normal/max observerad latency i frames och ms. Målet är omedelbart begriplig respons på giltig input; rörligt svar senast nästa logiska flyttförsök, inte tom väntetid. Om latency varierar måste förklaringen och beviset finnas.

## 6. LJUDDESIGN: FÖRSTÄRK ORSAK OCH VERKAN

Källfynd: data.inc AutoStateSound beräknar Manhattan-avstånd |owlX-4|+|owlY-stoneY| i båda polariteterna. Samtidigt är blått mål exitX/exitY i FieldMove. Det är en verklig inkonsekvens i målreferens, inte i sig bevis för ett hörbart fel.

Pröva ny tvåkanalig TIA-feedback där rött följer avståndet till stenen och blått avståndet till utgången. Matcha faktiskt mål; bevara autonoma detours och ange vad ljudet representerar. Förbättra distinkta korta händelser för vald sten, öppnat spegelträd, nekad handling, blockerad uggla, magnetiskt hold, återväxt, Närvaro och rumsavslut. Håll ljuden integrerade i den mörka dronen, inte arcade jingles, konstant pip eller ljudspam. Bevara originalets 11520 score-byte och bankdata om möjligt; det är skyddat grundmaterial. Om en lösning kräver att dessa bytes ändras, behåll originalet och markera kompromissen som ej accepterad, välj hellre annan arkitektur. Bevara titel, akt I/II/III:s särprägel, FRI och coda.

Läs den ursprungliga konst-/ljudresearchen och TIA-constraints. Pröva faktiska AUDC/AUDF/AUDV-värden i emulator, inte konstruerad WAV från modell. Korta accentfönster får inte slå ut längre dronerytm. Mät verklig audio PCM: sample count, RMS, peaks, DC, clipping, tystnadsperioder, repetitioner, tonal förändring, timing av händelser och skillnad mot PR66 i matchade profiler. Mät även TIA-registersekvenser i kritiska fall. Gör jämförelseklipp PR66/ny kandidat på samma normala ljudnivå utan efterhandsnormalisering som döljer fel. Inkludera rå-WAV. Separera objektiva mätningar från verklig avlyssning; om ingen mänsklig eller faktisk auditiv granskningsmöjlighet finns, säg AUDIO_LISTEN_NOT_RUN. Ingen slutsats om hörbarhet enbart från hashskillnad.

FRI: kör fyra kalla 240-frame och fyra 12000-frame profiler mot PR66 samt stock-referens PR62 för känd fas3, med samma verkliga input och PCM-kontrakt. Inkludera start-FIRE f33/f34 och negativ kontroll utan FIRE där relevant. Försök isolera ärvd avvikelse om det kan göras utan scopeförlust eller ny regression; skydda en stabil checkpoint. Rapportera 1667094 int16 historiska skillnader som tidigare resultat och re-mät. Ta inte bort skillnaden genom att byta inputsemantik eller avklippa början. Ingen tyst waiver. Om ljudkvalitetsfix ej genomförbar inom kandidatens budget: redovisa öppet och föreslå separat fix; den nya kampanjens ljud ska inte vänta på en osäker perfekt FRI-hash om inga nya hörbara problem uppmätts.

## 7. UGGLA, GRAFIK OCH TILLGÄNGLIGHET

U3:s godkända design med lodrät näbb och tre vingfaser är skyddad. Bevara två olika läsbara S3-symboler, barrträdens godkända silhuett, orange utgång, markörens tre distinkta normala former och separat Närvaro-kapning. Närvaron främst negativt utrymme, störning och förskjutning. Inga vapen, bossar, HP, poängsystem eller konventionella fiender. Bevara mörkt men spelbart akt III.

48 frames/tick och 32 interpolation är stabil start. Förbättra kontinuitet, särskilt vertikal rörelse; den gamla max 11 px-skillnaden är fortfarande en begränsning. Undersök spritepositioner per frame, vingfas, horizontal/reflection, riktning, splitband, animation vid stopp, stenkontakt och utgång. Mät max steg, antal distinkta positioner, stillastående del av cykeln, faktisk registrerad rörelsehastighet, flicker och osynliga frames. Pröva 36/40/48 eller längre visuellt fönster vid samma logiska intervall om säkert. 24 frames kan vara för snabbt för mänsklig reaktion; välj med spelbarhetsargument och data, inte bara snabbast. Behåll goda kontroller och verklig tid att tänka. Ingen omräkning av gameplay enbart för att få snygg video. Om finare interpolation kräver riskfylld kernel eller resurskompromiss, behåll fungerande bas och dokumentera.

Tydliga korsvisa trädändringar är P0; flygpolish är P1. Om det krävs: gör ny kernel stabil före ytterligare grafisk förfining. Visa faktiska matchade PR66/ny emulatorbilder och 1x animerade crops i samma scen. Konceptbilder är inte emulatorbevis. Testa också närvaro, markör och uggla på samma rasterband som det asymmetriska trädet, inklusive yttersta tillåtna x9 markör, båda kanter och akt III. Ingen färgmaskering av ett fortfarande blockerande träd.

## 8. PUSSELDESIGN – ALLA 15 RUM, NY REFERENSMODELL

Det nya spegelundantaget ändrar topologin. Utgå inte från att gamla lösningar är giltiga. Läs tidigare V6/GLOBAL HOLD-pusselunderlag som referens, inte som automatiskt godkända nya kartor. Skapa om kartor där det behövs inom tre akter × fem distinkta rum. Start/sten/utgång ska vara läsbara, passabla och inte ligga på blockerade rutor. Bevara visuellt symmetrisk grundlayout men utnyttja asymmetri efter handling. Använd motsatt sida för meningsfull planering, inte en ologisk straffregel.

Rekommenderad progression (justera vid mätning):
I-01: lär röd/blå sten och kontakt/frigörelse; minimal risk för feltolkning.
I-02: demonstrera en tydlig korsvis öppning genom ett trädpar.
I-03: kombinerad sten + spegelträd, tydlig väg till utgång; referens för användarens gamla problem.
I-04/I-05: alternativa vägar, sekvenser av trädval och reversibel planering.
II-01..II-05: introducera återväxt stegvis, vägval, tidsmässiga konsekvenser utan twitch-krav.
III-01..III-05: introducera Närvaro med läsbar störning, utnyttja tidigare kunskap, avsiktligt mörker, sista pusslet kombinerar mekaniker men blir inte ett ogenomskinligt väntemaraton.
FRI SKOG och coda bevaras som separata uttryck.

Definiera komplett maskinläsbar regelmodell och oberoende testorakel för fysisk vänster/höger, polaritet, riktning, ugglans cell, markör, öppning, regrowth, Närvaro, latched input och timernivå. Gör BFS/grafanalys av abstraktion för alla rum, med uttalade tids-/inputantaganden; identifiera deadlocks, återhämtningsmöjligheter, cykler, väntetider, triviala autovinster, kortaste/alternativa lösningar och krav på sten/träd. Inkludera faktiska naturliga joysticksekvenser med realistisk markörtid; verifiera att abstrakta lösningar kan realiseras utan omöjliga inputsekvenser. Inga automatiska vinster i start-idle. Alla 15 har lösning och återhämtningsstrategi; om permanenta misstag med SELECT som enda väg finns, gör dem tydliga eller förbättra design. Testa ablationer (utan stenskifte/utan träd/utan timing/andra sidan), visa spegelmekaniken faktiskt spelar roll. Skapa enklare alternativa strategier, inte bara en hårdkodad solver.

Granska kvalitativt rum för rum: vad ser spelaren först, vad kan spelaren rimligen prova, vad lär handlingen, hur upptäcks motsatt sida, hur känner spelaren till återväxt, vilka val förändrar ugglans väg, kan misslyckande repareras, och hur många sekunder aktiv tanke kontra passiv väntan? Undvik orimligt exakt timing, långa loops utan förklaring, repetition av samma pussel och onödig mikromanövrering. Besvara alla frågor i tabell och spelguide. Optimala lösningsvägar är utvecklingsverktyg, inte onboarding för användaren; normal provspelning ska kunna ske utan facit.

## 9. INPUT, TIMING OCH DE TIO AVVIKELSERNA

Om exakt VIDEO-evidens finns, läs råloggar för de tio avvikelserna. Annars reproducera motsvarande FIRE/SELECT/joystickfall med ny testkod och redovisa original NOT_RUN. Jämför callback, faktisk TIA/RIOT INPT4/SWCHA/SWCHB-läsning, state före/efter, ack, pending, position och flyttklocka. Undersök om det är testmodellens framekontrakt, naturlig emulatorpolling, inputprioritet eller produktfel. En förskjuten modellprediktion får inte maskeras som spel-PASS. Åtgärda bekräftade produktfel inom detta scope och rerun positiva/negativa kontroller. Om en avvikelse är modell/harness-fel, korrigera testet på separat spår och bevara motexemplet. Inget påstående om oberoende Verification.

Använd stock Stella för naturliga inputprov. TEST TOOL LAB I:s exakta binär- och ROM-pins måste respekteras; vid instrumentering ska ny ROM kvalificeras med positiva/negativa kontroller och naturlig input. Modifierad frame-latched core är separat diagnostiskt läge, inte fysisk input eller grund för tyst ersättning av stock. Historisk källkodsbyggd variant är ej automatiskt kvalificerad. Pin core SHA och version. Testa korta tappar, hållning, repeat, samtidig FIRE/riktning, sten/träd precis vid tick, denied, SELECT återställning, RESET prioritet, input vid room transition/coda/title, alla x/y-kanter. Håll input avsiktlig, responsiv och stabil.

## 10. VERKLIG AUDIOVISUELL GRANSKNING

Gör den tidigare blockerade granskningen om underlaget går att nå. Åtta MP4, alla kodade frames och rå-WAV. Kontrollera manifest, ffprobe, frameindex, fps, upplösning, färgformat, duration, ljudsample rate, avbrutna/dubbla/mörka frames, crop. Beräkna maskinellt per-frame pixel-/hash- och rörelsedata, identifiera avvikelsekluster, sprites, markörformer, synlighet, onormala blankframes, skugg-PF, trädkronor/stam, coda/title. Koppla till verklig RAM/input och rasterlogg. En codec-framehash är inte samma som rå framebuffer; använd original PNG/FB där möjligt. Granska utvalda kritiska sekvenser visuellt i faktisk uppspelningshastighet och frame-by-frame, inklusive varje rum, alla spegelträdshändelser, stenreaktioner, alla vinst/room transitions, återväxt, Presence och avslut. Maskinellt lästa frames är inte liktydigt med subjektivt granskade frames. Redovisa antal dekodade frames, antal faktiskt visuellt inspekterade stillbilder och sekvenser, tidsstämplar och ej granskade delar. Lyssna faktiskt om miljön stödjer det och separera från PCM-mätning.

Om lokal miljö blockerar körning: använd GitHub Actions med pin till exakt källcommit, emulatorversion, byggverktyg, scripts, ffmpeg/ffprobe, actions artifacts och manifest. Filer i chatten är inte automatiskt åtkomliga för Actions; säkra original via godkända kopplingar eller återskapa profiler med tydlig proveniens. Kontrollera inte in användarens privata MP4 i ett publikt repo utan uttryckligt tillstånd. Använd godkända privata testartefakter/Drive där tillgängligt. Om åtkomst saknas, gå vidare med verkliga nya inspelningar och notera blockeraren.

Leverera ren gameplayvideo och diagnostiskt overlaymaterial på slut-ROM, från kall title till coda/title, normala 60 Hz utan accelerering, med autentisk TIA-PCM. Skapa korta riktade A/B-filmer för spegelträden på båda sidor, röd hold/blå release, nära utgången, återväxt, denied, Närvaro, alla fyra markörformer och vertikal flygning. Bevara originalkomprimeringsfria kritiska frames. Video ska vara tydlig, inte nästan svart, inte klippt så problem döljs. Håll overlays separat från produktgrafiken.

## 11. TEKNISKA HÅRDKRAV OCH RESURSGRINDAR

Omodifierad NTSC Atari 2600, 6507/TIA/RIOT, standard F6 exakt 16384 byte (4×4096). 128 byte RIOT RAM; ingen Superchip, ARM, DPC/DPC+, CDF, specialhårdvara eller extra RAM. 262 scanlines, 76 CPU-cykler/scanline. F6 hotspots och trampoliner, kallstart/reset, bankplacering, vectors, stack, RAM/scratch alias, RIOT timers, WSYNC/HMOVE, TIA write deadlines, sprite/playfield och tvåkanalig audio. Skydda 11520 originalscorebytes. För varje resurs redovisa PR66 och ny kandidat, faktisk användning, fria bytes, marginal, bankhashar, dynamisk high-water mark, statiska maximala call paths och aliasintervall. Ingen artificiell padding som ersätter nyttig utveckling.

Använd DASM native (historiskt 2.20.14.1), Stella stock (tidigare 8.0_pre 8dd5600, core SHA 2130ed1153cef66ef3f34bf9063f675f1f3342bc18320eb9ae5101743e3042df), native Gopher2600 (historisk commit 74c544203378c1448a33c29bc8b4586079b050f4). Verifiera verkliga versioner och bytes; välj andra kvalificerade versioner vid behov och ange varför. Inga obestyrkta tool claims. Se 30 Atari-tekniker: spriteåteranvändning, asymmetrisk PF, mid-line writes, NUSIZ, HMOVE, rasterfärger, kernels, ROM-tabeller, bankväxling, cycle-exakt kod, scratch/bitpackning m.fl. Dokumentera värdering i kort tabell. Mät nyttan av faktiskt använda tekniker, inte lista trick för syns skull.

## 12. UTVECKLARTESTER – SLUTKANDIDATENS EXAKTA SHA

Genomför på samma slutliga ROM-bytes:
- Två rena native DASM-byggen matchar GitHub incheckad kandidat och CI-artifact; kontrollera SHA-256 och storlek.
- Stock Stella och native Gopher: verkliga fulla 15/15 rum, coda och title, plus naturliga alternativa/återhämtningssekvenser. Kör full Gopher denna gång, inte endast kort startup. Notera startup-partial separat.
- Sju tidigare spelarprofiler om tillgängligt/återskapade, märk modellhjälp. Förbättra fria testfaser (meningsfulla enkla strategier, ingen solver innan fria fasens slut), logga fria vinster, time-to-first-meaningful-action, antal återställningar och motbevis. Jämför med PR66 med rättvis tids-/inputbudget; påstå inte mänsklig nybörjartest.
- Alla 15 rum: naturliga kritiska motprov för spegelöppning, fel sida, nekad handling, återväxt, sten och vägalternativ enligt rumsmekanik. Testmatris med PASS/FAIL/NOT_RUN/INCONCLUSIVE och exakt input.
- Alla 15: långa idle från naturliga entry states utan automatisk progression; eftersträva projektets fulla 15×216000 kompletta frames (3,24M) och 1M aktiva stressframes. Redovisa faktisk täckning och skillnad mellan callbacks/full TV-frames/save-restored/cold. Om långa testbudgetar blockerar: kör shards via Actions och spara råbevis, rapportera exakt resterande NOT_RUN. Utvecklartest ersätter inte senare oberoende Pachinko.
- Raster, bank, stack, RAM-liveness, scratch, RIOT/TIA, frame deadlines: test av de faktiska kritiska spegel-PF-linjerna, båda halvor, alla trädkronor/stammar, glyph/uggla/cursor/Presence-overlap, x9, SELECT/RESET/coda. Kontrollera actual native CPU/TIA traces; en grön build räcker inte.
- FRI jämförelse och scorebytes enligt §6; testkör båda Difficulty-lägen, B kampanj / A FRI, och latch vid title FIRE. Skydda coda, titel, symboler och rumsmärkning.
- 4 markörformer i matchad 1x-scen, 12 U3-masker och animation, valda två S3-symboler, alla tre aktpaletter, synlig video med faktisk audio. Skilj visuellt bevis från diagnostisk forced-state.

Vid fel: isolera reproducerbar input och exakt SHA, korrigera endast på utvecklingsgren, bygg om, upprepa berörda test plus nödvändig regression. Bevara tidigare frysta experiment så jämförelser kan göras. Byt inte ROM mitt i testlogg. Varje ny slut-SHA behöver nya bevis; gamla PASS överförs inte.

## 13. PRAKTISKT GENOMFÖRANDE OCH CHECKPOINTS

Fas A: källor, hash, baseline, återhämtning av VIDEO-evidens, definiera kort regelkontrakt, resursbaseline och referensmodell.
Fas B: verklig asymmetrisk TIA-kernel-PoC, fysisk kollision på båda sidor och marker/Presence/stack/raster; välj arkitektur.
Fas C: ny full kampanj med 15 rum, solver/ablation/återhämtning, spegelträd och sten; fungerande checkpoint med ROM.
Fas D: återkoppling, ljud, animation, inputtiming, svårighetskurva, all-rum tester och jämförelser. Iterera tills bästa verkligt fungerande kandidat.
Fas E: slutlåsning, native CI, real Stella/Gopher och avgränsad stress, frame/PCM-granskning, komplett leverans.

Spara checkpoint efter varje fas med exakta identiteter, ändringar, godkända tester och kvarstående blockerare. Genomför i ett svep så långt verktygen medger; inga generiska mellanrapporter som slutleverans. Återuppta vid verktygsfel från senaste fungerande checkpoint. Använd GitHub Actions som faktisk bygg-/testmiljö när lokal container saknas; skapa branch-specifik workflow som körs på push eller tillgänglig dispatch, inte anta att dispatch finns. Läs jobblogg och hämta artifacts. Pin dependencies, bevara testsekvenser, autentisera på säkert sätt; lägg inte tokens eller privata råfiler i kod. Om tjänst begränsar arkivstorlek: dela kontrollerat med SHA för delar och rekonstruerat original; testa återhämtning.

## 14. SLUTLEVERANS TILL MAIN VI OCH ANVÄNDAREN

Leverera en komplett ny spelbar 16KiB F6 NTSC-ROM (om faktisk implementation lyckas), nedladdningsbar separat .bin med tydligt namn MELLANRUM_MIRROR_FOREST_GAMEPLAY_RECOVERY_II_NTSC_F6.bin. Skapa komplett källpaket, evidens-ZIP, kort spelguide utan spoilers och separat fullständig lösningsguide. Publicera en ny Draft PR; spara relevanta verktyg och dokument på rätt branch. Publicera ROM, källpaket, rapport, kortfilmer, ren fullvideo, evidens och manifest på projektets Google Drive. Verifiera verklig readback; om lokala sandbox-länkar inte går att skapa, använd kontrollerad Drive/GitHub-fil, hitta inte på länkar. Återhämta arkivet och kontrollera CRC, storlek, SHA-256 och manifestposter. Ingen merge/release.

Evidenspaket ska innehålla minst:
00_START_HERE.md (exakta identiteter och läsordning).
01_MAIN_VI_EXECUTIVE_HANDOFF.md (beslut, scope, största resultat, kvarstående risk).
02_RULE_CONTRACT.md + maskinläsbara regler.
03_PR66_BASELINE_AND_DELTA.md, full diff och jämförelsetabeller.
04_MIRROR_KERNEL_AND_COLLISION.md, PoC, CPU/TIA/FB-bevis båda sidor.
05_STONE_CAUSALITY_AND_FEEDBACK.md, positiva/negativa kontroller och latency.
06_PUZZLE_DESIGN_15_ROOMS.md, kartor, progression, fulla lösningar, modellens tillståndsgraf/ablation och naturliga inputsekvenser.
07_OWL_ANIMATION_AND_GRAPHICS.md, 1x bilder, mätningar, uggla/markör/Presence.
08_AUDIO_REVIEW.md, TIA, PCM, matchade profiler, lyssningsstatus, FRI-avvikelse.
09_INPUT_AND_TIMING.md, tio ursprungsavvikelser om åtkomliga, nya reproduktioner och slutsatser.
10_AUDIOVISUAL_REVIEW.md, ursprungsmaterialets åtkomst, antal frames, råmätningar, visuella exempel, tidsstämplar och ljudbedömning.
11_EMULATOR_AND_STRESS_MATRIX.csv/.md, exakta PASS/FAIL/NOT_RUN/INCONCLUSIVE.
12_HARDWARE_RESOURCE_REPORT.md, stack/RAM/ROM/RIOT/CPU/bankar/raster.
13_REPRODUCE.md, pin av scripts, kommandon, miljöer, input, referenser, Actions.
14_PLAYER_GUIDE.md, spoilerfri kort instruktion, riktad mänsklig provspelning.
15_OPEN_GATES_AND_RECOMMENDATIONS.md, ärlig status, oberoende nästa steg.
ROM/, SOURCE/, BUILD/ (DASM loggar/listing/symboler), MODEL/, TEST_TOOLS/, INPUT/, RAW_LOGS/, FRAME_ANALYSIS/, SCREENSHOTS/, VIDEO/, WAV/, SHA256SUMS, bankhashar, CI-artifactreferenser. Råbevis ska gå att återköra, inte bara skärmdumpar av terminal.

Publicera handoff med kort status i relevant projektdokument eller Issue #60. Ange vilka beslut du tog på eget initiativ, varför de följer det delegerade scopet och vilka större konstnärliga/tekniska kompromisser som inte kan anses godkända. Beskriv aldrig automatiska test som mänskliga. Ingen påstådd oberoende certifiering. Om delar blockerats: leverera det som faktiskt finns.

## 15. ACCEPTANS OCH PRIORITERING

P0: verklig korsvis trädinteraktion med konsekvent kollisionslogik och läsbar grafik; fungerande sten med tydligt orsakssamband; 15 rum lösbara och begripliga; bibehållen bana-3-åtgärd; verklig 16 KiB F6 NTSC; native raster/stack/RAM utan kända kritiska fel.
P1: ljudfeedback, kontinuerlig uggla, inputrespons, progression, alla aktpaletter/Presence, verklig gameplayvideo och breda emulatortester.
P2: ytterligare konstnärlig polish och icke-kritiska optimeringar efter stabil funktion.

Kalla slutresultatet exempelvis MIRROR_FOREST_DEVELOPER_PLAYABLE_HUMAN_ACCEPTANCE_PENDING när P0 och redovisade utvecklartester är uppfyllda. Om P0 inte uppfyllts: MIRROR_FOREST_PARTIAL_WITH_OPEN_BLOCKERS eller MIRROR_FOREST_EXPERIMENT_ONLY. Använd inte PLAYABLE för olöst kritiskt render/kollisionsfel. Full releasegrind kräver separat mänsklig acceptans, ny oberoende VERIFICATION, PACHINKO på slut-SHA samt fysisk hårdvara; RetroN77 är emulatorbaserad provspelning, inte original-Atari-test. MAIN ska granska leveransen innan nästa specialists uppdrag. Inget automatiskt cutover/merge/tag/release.

Målet är inte att få 15/15 via en solver ännu en gång. Målet är ett märkligt, konstnärligt konsekvent och genuint engagerande spel som användaren kan förstå och spela. Spegelskogen och stenen ska upplevas som verkliga krafter som spelaren indirekt påverkar. Spara checkpoint, lös problem och ta ansvar inom det mandat du fått. Påbörja arbetet omedelbart.
