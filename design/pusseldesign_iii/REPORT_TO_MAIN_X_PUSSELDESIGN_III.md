# MELLANRUM: PUSSELDESIGN III / MAIN X
2026-12-14 | SOURCE_ONLY | DESIGN_READY_FOR_HUMAN_REVIEW_WITH_LIMITATIONS

## 1. Mandat och frysta källor
Arbetsorder: https://github.com/Odourman/mellanrum/issues/87#issuecomment-7713878506. Detta är ett designexperiment, inte ny canon eller implementation. A1C, Revision I/II och produkt-PR82 får inte ändras. A1C commit `37d611642f0f6aff39724f3028f91d7220c7ca31`; exakt nedladdad 16384-byte F6 NTSC ROM SHA256 `74a2f4a2cfee616debcfbe57ecb72aea5944d0a249cf9c3e26c0d89885de7390` (read-only). Revision I `5535bb53e33de4d79126528b6a844bce28932931`, II `b14ac800937733ee28e07aceeb28e3f953c49ecb`; II komplett arkiv SHA256 `55731edbc1b2df955040f6e2c61a709dc6435aeceff6c103f68d27f743ae8f1f`. Arkivets 51 manifestposter verifierades. Live AGENTS, beslut, MAIN X-order, status och registry lästa. Tidigare MAIN IX-mottagning är underlag, inte fristående rätt att integrera. Ingen produktkod, ny ROM, byggning, emulator, merge eller release.

## 2. Rekommendation
III är den bästa undersökta kandidaten enligt de valda anti-slumpkriterierna, inte globalt optimal. Bevara otidsbegränsad återhämtning och pröva helst en icke-dödlig, gradvis P2-destabilisering. Hård tidsgräns och glidbudget finns som jämförbara hypoteser, men rekommenderas inte som obligatoriska regler. De kan hjälpa slumpagenten genom automatiskt återställande av svåra positioner och missgynna långsam eftertanke. Ett särskilt användarbeslut krävs för att ersätta det tidigare kontaktbaserade dödsvillkoret. Ingen senare grind startad.

## 3. Matematik och data
Tillstånd = (uggla, P1, heading, eventcounter, latch). Fyra riktningskommandon, 8x6 rutor; blockerat drag är självövergång, godkänd glidning når landning, P1 gör sitt enda konstruktiva steg, Bristningens kontakt går till omstart med eventlatch bevarad. Eventspärrar modelleras som tidskostnad, inte godtycklig ny väntesvårighet. Omvänd BFS från mål över enbart säkra glidningar bevisar ändlig återhämtning. Döds-/FIRE-omstart ingår inte i återhämtningsbevis. Gamla händelsekrav får inte kringgås. Exakt 153848 arkiverade fyrariktningstransitioner jämfördes; 241 terminalrader uteslöts ur den jämförelsen. Alla 12384 icke-terminala III-eventtillstånd har säker väg till mål, 49536 riktade kommandoutfall; 15/15 rum. Ingen ny idle-vinst i modellen.

| Kampanj | Minsta säkra glidningar | Eventtillstånd | Förv. uniforma försök | Förv. uniforma glidningar | Förv. Bristning-kontakter, uniform | Förv. säkra slumpglidningar |
|---|---:|---:|---:|---:|---:|---:|
| A1C |133|12965|123691|62643|2592.2|91697|
| I |133|12956|129873|66424|1075.2|91993|
| II |135|12541|102013|51491|737.8|39505|
| III |138|12384|108794|54906|721.0|94154|

Markovbelöningar löses via (I-Q)x=r på absorberande graf; fördelningar propageras till 100/1000/10000 försök, median/p90 där identifierbara. Sannolikhetsmassa efter gränsen rapporteras som censurerad, inte vinst. Värden summerar separata rum, inte en uppmätt human longplay. Uniform agent väljer alla fyra riktningar; nonblocked exkluderar blockerade; hazardaware känner till säkra glidningar; antirepeat väljer säkert och undviker föregående riktning om alternativ (kan skapa deterministiska cykler); planner använder BFS-avstånd (oracle, inte människomodell). Noisy planner väljer optimal glidning 80%, annars uniform säker. Ingen agent får hjälpledtråd i mänsklig prototyp. Slumpagenten utan blockering/fara har 2.38 gånger II:s förväntade glidningar i III; kortaste kampanj bara +3. Uniform agents dödsförväntan ökar inte. 384000 seedade jämförelseförsök (230400 på A1C/I/II, 153600 på III), cap 10000 per rum. Dessa är separata från Markovlösningen. Seeds och rådata finns i NPZ, exakta kolumnbeskrivningar i JSON och skript. Median/p90 vid cap är endast nedre gräns. Ingen recovery cap användes som lösbarhetsfilter.

## 4. Kartval och teknisk terräng
173 tidigare kvalificerade alternativ återanvändes, 196 unika kartalternativ inklusive de tre frysta referenserna screenades; 196 statiskt kompatibla. Kriterier: bibehåll minimala kausala P1-stopp/avledningar, kortaste väg inom II..II+2, dödsförväntan högst II + max(2,15%), minst 10% ökning i säkra slumpglidningar, vinstsannolikhet vid 100/1000 ej försämrad med >0.01; viktad score (1-p100)+(1-p1000)+0.12 log(1+E glides). Kriterier är PUSSELDESIGN III:s designbeslut, inte användarcanon. 01 och 15B identiska med A1C. Sex förändringar mot II: 02 archive-10, 04 archive-6, 07B archive-0, 09 archive-15, 12 archive-5, 13 archive-1. Exakta kartor i maps.json. Sten, hazard, event, lösenord, akt, skyddade faser bibehållna. Värsta återhämtning i kampanjen 27, men rum02 26 mot II 24 och rum04 25 mot II 23. Rum02 har stark långsvans: hazardaware förväntan ca 57879 mot 4620 i II; p1000 ca 27.3% mot 36.5%. Det kan upplevas orimligt av människa trots 2 glidningar vid optimal lösning. 07B kräver 10, följande 08 kräver 9; progressionen är inte strikt monoton. I rum04 ökar anti-repeat p1000 något. II är därför fortsatt viktig jämförelse och alternativ för rum02 vid playtest. Inte bevis att alla policies försämras.

Statiskt oracle mot faktisk A1C-bytefil: 720 occupancy, 360 normalpar/720 celler, 72 alternativa par, 180 Bristning-faser, 16 mallar, 27 sidgränser PASS. 38 ersättningar i redan allokerade tabeller (bank1 23, bank3 15) mot A1C; 0 nya bytes, mallar, permanent RAM, rendererkod, bankväxling. Exakt fysisk offset, CPU-adress, före/efter i terrain/byte_allowlist.csv. Inga ändrade ROM-bytes skrivna. Reserv från föregående kvalificering: bank0 331 skyddade, bank1 339 (planeringsmax 256), bank2 13 disjunkta +815 kvalificerade (planeringsmax 751), bank3 4 hålls orörda. Detta är statisk datakompatibilitet, inte ny native timing/implementation. Ingen extra allokering för geometri.

## 5. Tidsmodell och separat P2
P1 = konstruktiv fysisk aktör, P2 = osynlig störning av rum/ljud, Bristningen = separat synlig fast kontaktfara. P2 får inga kollisionsceller, ingen ny kropp, ingen ändring av P1:s hastighet. Befintliga P2-händelser och deras latch bibehålls. Påbörja föreslagen tid vid room load. Räkna tid under väntan, flykt och gamla lås, inte terminal kontaktanimation/titel/kod/reveal/coda. Vinst eller redan fullbordad kontakt på sista tillåtna tick vinner prioritet; annars P2 får förstöra före ännu ej fullbordad kontakt. P2-död separat 48 modellrutor, omstart med latch bevarad. Glidbudget räknar initierade godkända glidningar, inklusive farlig glidning; blockerat eller idle kostar ingen glidning. Vinst på sista glidning tillåts. Efter icke-terminal sista glidningen och gammalt lås kommer P2. FIRE retained/ignored jämförbart i UI, separat beslut; Monte Carlo-agenter använder inte frivillig FIRE. I soft-läge byggs intensitet upp och stannar på max utan död, blockerande effekt eller extra väntan. Timern som realtidsexperiment motsvarar nominella 60 aktiva modellbildrutor/s, inte väggklocka vid inaktiv flik eller garanterad native NTSC-rate. Prototyp visar lågintensiva negativa kantrumsstörningar, mörknande upplösning, inte Bristningens kontaktgrafik; inga snabba blinkningar eller numerisk nedräkning som standard. Originalmusik och P2:s separata ljudlinje ska bevaras i framtida prövning, inte genereras här. Ingen TIA-ljudimplementation eller färdig konstnärlig P2-rendering.

49 536 nya modelledge-prov mot fryst JS: logiska övergångar matchar; 49 431 ursprungliga bildkostnader exakta, 105 gamla låskanter avvek 1 bildruta (konservativt +1). Korrigerade faktiska JS-kostnader används i deadline_results.json och III-rågrafen. Ursprungliga Markov-expected_frames i results.json är den äldre konservativa kostnaden, action/glide-statistik oförändrad. 184320 enkelrumsförsök och 276480 upprepade rumsförsök, totalt 844800 seedade modellförsök inklusive tidigare jämförelse. Fyra fasta antagna tanketider per kommando: 0.25/1.5/4/8 sek, inte mänsklig mätning. 2048 enkelrumsförsök/agent/rum; utvärdera många gränser på samma råa försök. 512 upprepade försök/rum/agent/policy; cap 10000 kommando- eller återställningshändelser. Kalibrering: minsta testade gräns med >=99% oracle vid 8 s och >=95% noisy vid 4 s; om inte nåbar väljs längsta testade, märks FAIL, ej godkänd gräns. Glidbudget motsvarande policy utan tanketid. Tabellen är experimentvärden för III, inte beslut. Övriga kampanjer använder samma rumsgränser i HTML.

| Rum | Kortaste glidningar | Tid s | Glidbudget | Tidmål | Glidmål | Noisy 4s vinst före deadline |
|---|---:|---:|---:|---|---|---:|
| 01 | 1 | 15 | 8 | PASS | PASS | 100.0% |
| 02 | 2 | 75 | 16 | FAIL | FAIL | 90.1% |
| 03 | 4 | 105 | 32 | FAIL | PASS | 93.0% |
| 04 | 5 | 100 | 25 | PASS | PASS | 95.3% |
| 05 | 6 | 140 | 30 | PASS | PASS | 96.1% |
| 06 | 7 | 80 | 21 | PASS | PASS | 96.3% |
| 07B | 10 | 140 | 30 | PASS | PASS | 98.2% |
| 08 | 9 | 100 | 18 | PASS | PASS | 99.4% |
| 09 | 10 | 210 | 50 | FAIL | PASS | 93.8% |
| 10B | 12 | 250 | 60 | FAIL | PASS | 93.5% |
| 11B | 12 | 165 | 36 | PASS | PASS | 95.1% |
| 12 | 13 | 180 | 39 | PASS | PASS | 98.7% |
| 13 | 16 | 320 | 80 | PASS | PASS | 95.7% |
| 14B | 15 | 250 | 60 | PASS | PASS | 96.2% |
| 15B | 16 | 320 | 128 | FAIL | PASS | 85.3% |

Tidmålet FAIL 5/15, glidmål FAIL 1/15. Även vid perfekt graflösbarhet blir vissa återstående tillstånd omöjliga vid liten återstående budget; se exakt omvänd viktad shortest-frame och recovery-fraction per rum. Exempel rum02: med 60 sek kvar och 4 sek tanketid per drag har 63.97% av de säkra eventtillstånden inte tid att nå mål i modellen. Det är inte acceptabelt att kalla detta ovillkorlig återhämtning. Ingen tvingad deadline går att kombinera med ovillkorlig tidlös återhämtning utan en förändrad regel.

## 6. Viktigaste negativa resultatet
Summerat cap-begränsat medelantal kommandoförsök per kampanj (inte Markovförväntan eller faktisk longplay). 7680 rumsförsök per policy/agent, cap 10000. Censurering gör att långsvansunderskattas. Tabell för den faromedvetna slumpagenten:

| Policy | Tanketid per kommando | Summa capped mean | Censurerade rumsförsök |
|---|---:|---:|---:|
| Ingen tid |0.25 s|26881.5|707|
| Tid |0.25 s|20711.6|398|
| Tid |1.5 s|22545.8|443|
| Tid |4 s|26597.3|572|
| Tid |8 s|32783.3|922|
| Glidbudget |0.25 s|25440.0|527|

Rum02 särskilt: 6742 capped försök utan tid (329/512 censurerade), 230 med tidsgräns och snabbt spel, 49 med glidbudget (båda 0 censur). Automatisk omstart löser slumpagentens problem åt den. Oracle behöver 138 glidningar i samtliga alternativ. Noisy planner untimed 251.7 försök; time4 252.5 och time8 295.2; genomsnittliga summerade P2-dödsfall ca 0.8 respektive 5.6. I de upprepade försöken klarar noisy-agenten samtliga rum, men den perfekta kartkännedomen och fasta tanketiden gör detta till en modell, inte mått på mänsklig frustration. Inga mänskliga tester. Slutsats: den icke-dödliga eskaleringen ger samma logiska anti-slumpmotstånd som III utan tid och bibehåller återhämtning. Hård tid kan ge annan dramatik, men uppfyller inte tillräckligt anti-slumpmålet.

## 7. Resursbedömning för timer (INCONCLUSIVE / ingen implementation)
Max 320*60=19200 bildrutor; en byte räcker inte för exakt per-frame. Kandidat 16-bit timer med 2 RAM-bytes överlagrade på lösenordens codeHigh=$B3/codeLow=$B6 i PLAY. Källans användningar tyder på lösenordsavgränsning, men fullständig liveness och alla korsbank-paths ej bevisade. Ytterligare P2-destruktionsstate/cause krävs eller återanvändning av befintligt state måste kvalificeras. musicParity $B9 och effektTimer $AD skyddas; eventFlags $AE används på flera paths. Använd inte musikens klocka som timer. Bank1: tidstabell 30B, init 10–16B, timer/expiry 20–40B, state/priority/cue/reset 40–100B, ca 100–190 B planeringsestimat före linker, render/audio-tillägg ej kvalificerade. Möjligen inom 256B planeringsmax bank1 men inte ett bevis. Naiv per-frame 16-bit decrement/gate ca 20–35 cykler > tillåtet +8 overscanmål. Glide-only: 15B tabell, 1 byte kandidat, DEC 5 cykler + branch/check/state (kan också överskrida +8 på settle-path). Ingen bank3-ny kod föreslagen, 4B hålls. Bank0 skyddad; bank2 får inte användas utan bevisad kostnad för crossbank. Endast separat senare HEALTH/ROM-kvalificering kan visa byte-, RAM-, stack-, raster-, bank- och cykelmarginaler; timerteknisk pass är INCONCLUSIVE. Geometri är data-only och ny native validation är NOT_RUN.

## 8. HTML och bevisgräns
Fristående offline HTML: 4 kampanjer x 15 rum = 60 kartkombinationer, fem lägen (untimed, tid, halv tid, glidbudget, soft), separat FIRE-experiment, lösenord, coda enligt modell, valfri telemetri/JSON-export och avstängda ledtrådar som standard. Piltangenter, FIRE/Space; välj kampanj och policy före spel. Ingen separat FRI-mode eller autentisk TIA-rendering/musik. Node: 518 checks/240 hela rumsrutter, sista tick, kontakt, lås, idle, blockering, FIRE/reset, 14 lösenord och modellcoda. Chromium 144.0.7559.96: verklig tangentbordsstyrning och rum01-vinst, 20 kombinationer, P2 expiry, telemetri, ignored FIRE, debug; 0 JS-fel och 0 externa HTTP(S) anrop. Miljön blockerar file:// (policy); exakta HTML-bytes laddades med set_content, inte nätverk. HTML SHA256 a7200bda087cda9f2a7c005a633bfe625eeae03cad672d4c565b2ea86f0031ba. Detta är bounded modell/browser PASS, inte spelbarhetsacceptans.

## 9. Granskning och nästa beslut
MAIN X får bedöma III:s sex kartval och särskilt 02/04, jämföra II/III och välja mellan oförändrad, soft och dödlig P2. Begär faktisk human playtest med ovisad telemetri, separata sessioner utan lärandeeffekt om möjligt, tid/försök/återstarter/upplevelse. Därefter uttryckligt val av regel och separat PUSSEL LOGIK/HEALTH/ROM-arbetsorder. Native timing, fysisk hårdvara, full bus coverage, human acceptance, independent verification NOT_RUN i detta uppdrag. Historisk 69/1184 NOT_RUN och tidigare full bus INCONCLUSIVE ändras inte. Ingen produktionsauktorisation, merge eller release.
