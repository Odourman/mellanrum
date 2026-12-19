# MELLANRUM: Puzzle Rebalance II

**SOURCE_ONLY / DESIGNFÖRSLAG / ROM FRYST / EJ NATIVE- ELLER SPELTESTAD.**

Fryst källa `ecf627d3e1ce0574cac4b3a222dc79c9bb8679f2`; ROM SHA-256 `539c70493385bbf00a5282860c4cd5fa7369a907d03b6e9cdb0ea99897cdf26f` (16,384 byte, NTSC F6). Egna avläsningar från den hashmatchade ROM:en bekräftar 15/15 kartdata och budgetar, 14/14 lösenord samt eventtabellerna. Inga ROM-byggen eller produktkodändringar gjordes i detta uppdrag.

## Rekommendation
Behåll 01 exakt. Låt logiska kartorna 12, 13 och 14B bli nya 02, 03 respektive 04, med mottagarens oförändrade akt-, P2-, musik-, visuella profil- och lösenordsidentitet. Gå vidare med 05–15 som ett granskningsbart designförslag, inte ett godkännande av progressionen. När budgeten tar slut ska samma bana laddas om med full budget. Död, FIRE, sista tillåtna vinnande glid, lösenord och progression får inte få nya sidoeffekter.

## Varför den förra kampanjen gick fort
Den kortaste verifierade modellvägen genom gamla 01–12 är 98 glid. Under fem minuter betyder högst ungefär 3,06 sekunder per faktiskt glid inklusive pauser och övergångar i ägarens runda, inte en uppmätt tänketid. De äldre uppskattade 4–16 sekunderna per beslutssteg var illustrativa, och den tidigare urvalsfunktionen belönade lokal och grund planeringsframgång. Detta förklarar varför mätningen kunde missa en erfaren spelares visuella läsning; det fastställer inte vilka ledtrådar ägaren faktiskt såg.

Gamla 12 har två optimala öppningar, 14 kortaste riktningstexter och kortaste väg 13 glid både med och utan Bristningen; den testade äldre lokala agenten vann 818/1 024. Gamla 13: två kortaste texter, en alternativ första väg kostar +8, hazardablation 14→8 och lokal agent 84/1 024. Gamla 14B har tre optimala öppningar och 32 kortaste texter men lokal agent 10/1 024; faroablation ändrar inte längden 15. Det senare problemet är alltså inte en snäv öppning. Förslagen behåller denna skillnad: tydlig introduktion, sedan en lockande felväg och därefter svårare inre planering. Detta är källgranskade diagnoser, inte nya mänskliga utfall.

## Uppmätta modellresultat
F = säkert alternativ som kostar minst fyra extra glid längs en vald optimal väg. R = lägen längs samma väg där varje optimal riktning tillfälligt ökar avståndet till stenen. En optimal riktningstext kan ha dolda symmetrier; F/R är inte ett antal mänskliga slutsatser. Slump-procenten är exakt inom den förenklade Markovmodellen: uniforma riktningsval med blockerade självloopar bortkonditionerade och ett glid för död eller säker rörelse. P3/P5 är hold-out-agentutfall, inte människor. 4x är högst fyra försök med inlärning; den räknas inte som första-försöksvinst.

| Bana | Kortast I → II | Budget I → II | F / R | Slump | P3 / P5 | Inlärning 4x | Periodiska vinster /340 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 01 | 3 → 3 | 40 → 40 | 3 / 1 | 44.4 % | 100.0 % / 100.0 % | 100.0 % | 37 |
| 02 | 4 → 13 | 49 → 54 | 2 / 4 | 7.0 % | 92.4 % / 100.0 % | 100.0 % | 0 |
| 03 | 5 → 14 | 41 → 54 | 11 / 6 | 0.4 % | 40.3 % / 44.1 % | 70.0 % | 0 |
| 04 | 6 → 15 | 35 → 57 | 9 / 5 | 0.4 % | 33.5 % / 51.7 % | 70.8 % | 0 |
| 05 | 7 → 14 | 36 → 54 | 13 / 5 | 1.1 % | 13.1 % / 73.4 % | 85.9 % | 0 |
| 06 | 8 → 14 | 40 → 50 | 8 / 4 | 0.7 % | 22.9 % / 52.1 % | 93.2 % | 0 |
| 07 | 9 → 16 | 40 → 44 | 2 / 8 | 18.5 % | 23.3 % / 51.4 % | 99.9 % | 0 |
| 08 | 10 → 15 | 36 → 40 | 3 / 3 | 8.9 % | 69.5 % / 95.4 % | 100.0 % | 0 |
| 09 | 10 → 15 | 35 → 65 | 11 / 4 | 1.1 % | 32.9 % / 51.9 % | 93.8 % | 0 |
| 10 | 11 → 16 | 44 → 50 | 10 / 6 | 2.6 % | 17.8 % / 69.8 % | 96.8 % | 0 |
| 11 | 12 → 21 | 34 → 54 | 9 / 8 | 0.3 % | 17.4 % / 49.9 % | 44.5 % | 0 |
| 12 | 13 → 17 | 36 → 69 | 7 / 8 | 0.9 % | 14.1 % / 49.3 % | 81.4 % | 0 |
| 13 | 14 → 21 | 42 → 57 | 10 / 7 | 0.5 % | 26.2 % / 61.1 % | 74.2 % | 0 |
| 14 | 15 → 22 | 47 → 62 | 14 / 8 | 0.0 % | 31.1 % / 32.6 % | 64.0 % | 0 |
| 15 | 16 → 24 | 49 → 82 | 15 / 10 | 0.1 % | 13.5 % / 85.3 % | 29.1 % | 0 |

### Aktvis jämförelse
| Akt | Tre drag I → II | Fem drag I → II | Visuell I → II |
|---|---:|---:|---:|
| 1 | 100.0 % → 55.9 % | 100.0 % → 73.8 % | 60.1 % → 29.0 % |
| 2 | 80.4 % → 33.3 % | 86.0 % → 64.1 % | 37.4 % → 9.9 % |
| 3 | 51.5 % → 20.4 % | 71.9 % → 55.6 % | 3.1 % → 4.0 % |

**Täckning:** 11,410 stabila modellägen och 45,640 riktningskanter för förslaget. Alla 15 rum är lösbara; inga stabila säkra återvändsgränder utan budget i den använda modellen. PASS för exakt bevarad bana 01 och bevarad statisk codabakgrund. Inga idle-vinster i rörelsegrafen (ingen input → ingen vinstövergång); detta är inte ett native idle-prov. Periodisk genväg efter introduktionen: ingen i den testade ordlängden.
**Risker för ojämnhet:** djupagenten har svagast kalibrering på 14 (P3 31.1 %, P5 32.6 %), 12 (P3 14.1 %, P5 49.3 %), 11 (P3 17.4 %, P5 49.9 %). En aktvis trend avgör inte att varje enskilt rum fungerar. Stäm av både tid till första förståelse och om lärandet bär över till nästa bana.

## Metod och avgränsningar
Slutomgångens sökbank innehåller 20,902 unika geometrier totalt i rum 05–15. 17,469 sorterades bort på hårda eller initiala modellgrindar. Övriga sparas, men endast stratifierade finalister undersöks med dyrare policyer. Första omgången valdes bort: rum 05 hade 26 nödvändiga glid och ett blindt stickprov gav noll vinster för P5; rum 08 släppte igenom periodiska ord. Andra omgången visade svag pacing och rörde codans bakgrund indirekt via 15. Tredje omgången avjämnades i rum 06, 09, 12 och 15 efter mätning; slutproven använder nya seeds. Avvägningarna sparas i selection.json, inklusive val som avsiktligt frångår Paretofronten. Se iterationsmapparna. Exakt lokator per design är slot och seed + id.
Kontrollserien verifierade 430,080 råa agentförsök mot sammanställningen. Vid exakt minsta budget vinner optimal agent i alla 15 rum; ett glid mindre räcker aldrig för agentens kortaste väg. Budgetkänslighet kördes med B−8, B och B+8: 90 policyfall × 1 024 försök och exakt slumpanalys för alla 45 rum/budgetfall. Fyra möjliga initiala P1-riktningar per rum undersöktes diagnostiskt; 0/60 gav tillstånd utan säker väg, vilket är en anledning att inte justera startfasen utan ny granskning. Se sensitivity.json; detta är en fasperturbation, inte ett test av realtid eller raster.
Den riktade grafen bygger på verkliga spelregler för riktning, glid längs celler, dödlig Bristning, P1-stopp/patrull och återställningsposition. Omvänd BFS ger avstånd, SCC ger attraktorstrukturen, optimerad rekursion räknar kortaste ord. För varje budget följer den fullständiga verifieraren säkra (läge, debiteringar)-par, inklusive sista vinnande glid. Skyddad budgettröskel 32 nås inte genom att föreslå ny straffbudget som svårighetsreglage. Frivillig FIRE används bara för att utvidga grafens tillstånd, inte som en policygenväg. Tids- eller FIRE-serier kan därför inte avskrivas som möjliga ROM-genvägar innan en separat native implementering finns. Tidsupplösta P2- och FIRE-kombinationer, raster- och scanlinekrav är inte simulerade; legacy-eventlatch är en diskret proxy och får inte ersätta native replay.
Policyer: uniform, anti-repeat, mål, väggföljning, statisk visuell landningsheuristik, djup 1/3/5 med cell- och dragminne, inlärning över försök, överförd trigram från förra banans lösningsmotiv, optimal. Hypotesproxy är (återbesök × riktning) och betydande säkra felgrenar, inte en full människomodell. Parvisa jämförelser delar utvärderingsseed för respektive rum och strategi. Wilson 95 % redovisas per policy och rum i JSON; gäller bara de definierade försöken. Noll observerade vinster är inte bevis för nollsannolikhet. Olösta inom simulerad horisont markeras i rådata.
Pareto: fler fällor/retreat och bättre P1-betydelse kontra lägre enkel-agentvinst, bibehållen djupagentvinst och återhämtning. Front och alternativa kandidat-ID:n sparas per rum. En genomskinlig urvalsheuristik föredrar sedan lagom längd, varierad geometri och försiktig planerarprogression; den påstås inte vara ett objektivt balansbetyg. SAT/MCTS/entropi skulle inte tillföra ett bevis i denna lilla fullständiga graf och användes därför inte som dekorativa mått.

## Teknisk risk och framtida kvalificering
- **Bank 1:** MapOwl $F565, MapShade $F574, MapDir $F583, MapStone $F592, Occ $F5B0, HazardCell $F507, BudgetLoTable $F6B6; samtliga föreslagna 8×6-geometrier representeras i befintliga fasta tabellbredder. För 05–15 hålls sten/farocell fasta. Samma-rum-omstart kräver framtida kodändring kring BudgetReload $FBEE, inte rumsdata; befintlig StartRoom laddar budget och återställer cue/tillstånd. En lokal gren-/storleksidé är inte en cykelmätning.
- **Bank 3:** PFLeft1Lo $F500, HazardRows $F5E4, HazardX $F6E4, HazardStone $FEB9, StoneRowsG1 $FC02. För 05–14 tillåts endast ordinära, befintliga trädmallar, och slot 13–15:s alternativa rasterrader måste speglas där de redan matchar. Donorerna 12/14B har hazardklass för sen ingång, 13 delar farorad med sten. 02–04 måste därför förena donorform med mottagarens konstnärliga profil genom synkroniserade datareferenser och framtida native rasterprov; rätt bankstorlek räcker inte för att bevisa timing.
- **Bankbudget, avgränsad datarevision:** 89 befintliga tabellplatser i bank 1 och högst 91 listade platser i bank 3 behöver skrivas om eller granskas; det är inte nya byte. Bank 3-siffran inkluderar reservräkning för alla tre donorkartors sten/faroväljare, inte en uppmätt diff. Framtida byte-, cykel- och bankgränser måste mätas för omstartskoden och renderer.
- **Bank 0/2 och RAM:** inget nytt permanent utrymme föreslås. Föreslagen datalayout utökar inte tabellernas längd. Datarepresenterbarhet är inte ett bevis för noll nettobyte efter assembler, RAM-liveness eller maximala rastervägar.
- **Coda:** tidig coda visar föregående rums geometri och renderlägen. 15 har identisk fast sten/Bristning/träd och därför ingen föreslagen förändring av dess statiska fond. P1:s slutposition eller animation kan skilja sig genom ändrade startlägen och val; fånga matchande codasektioner i framtida native prov innan godkännande.
- **Risk: regelgränser:** prova nollbudget med samtidig död, FIRE, P2, RESET, lösenord, vinst eller sista glid; säkra att död fortsatt håller återstående glid, att samma-rum-omstart verkligen fyller budgeten, samt att inget P2-ljud eller väntesekvens oavsiktligt blir en lösningsförutsättning.
- **Risk: konst och läsbarhet:** nya gamla donorkartor ändrar tidiga rums komposition. Modellen bedömer symbolernas logiska lägen, inte faktiskt TIA-utseende. Ingen ny artwork eller färgsättning är auktoriserad.
- **Risk: fortsatt agentgap:** registrera nya blindtest på riktig kandidat när separat implementation är auktoriserad. Be om tid till första formulerade hypotes, omförsök, budgetkollapser, felaktiga mentala modeller och vilka rum som känns för lika. Rapportera första genomspelningen utan facit separerad från en andra runda. Rum 02–04, språnget vid 05 och sista 15 har högsta prioritet.

## Källor och reproduktion
- [Version och leverans I](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7854558026) · [ägarens beslutsnotering](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7869798180) · [tidigare balansrapport](https://github.com/Odourman/mellanrum/blob/ecf627d3e1ce0574cac4b3a222dc79c9bb8679f2/development/puzzle-rebalance-i/results/PUSSEL_OCH_GLIDBUDGET.md).
- [Drive-original, fryst ROM](https://drive.google.com/file/d/1qdCumKnFF9zCVwiVGvxihSuoa4wbr20S/view) · [oberoende historisk modellkälla](https://drive.google.com/file/d/1yMwichNDGGgAylfusCYnYB784By9tRGy/view) · [historisk PACHINKO PR82](https://drive.google.com/file/d/1zuy7yzuAhGFwpUiQRK7Gax-hBlZWYezq/view). Historiskt tekniskt godkännande överförs inte.
- [AGENTS och källhierarki](https://github.com/Odourman/mellanrum/blob/ecf627d3e1ce0574cac4b3a222dc79c9bb8679f2/AGENTS.md). Projektets huvudgrens CURRENT_PROJECT_STATE är historisk navigation; den exakta kandidatleveransen och det senare ägarbeslutet styr här.
- Python + NumPy + SciPy; se REPRODUCERA.md och de separata graferna, seedloggarna och agenttabellerna. En oberoende PACHINKO-fas har inte startats.

## Rumskort

### Bana 01

Oförändrad introduktion. Provet etablerar hur glid stannar och hur Första Närvaron påverkar rörelsen.

Startändring: uggla H4 → H4, P1 D2/W → D2/W. Sten: D1. Bristningen: A3. Träd till: –; bort: –.
Modell: 998 tillstånd, 17 starka komponenter, 1 kortaste riktningstexter, 3 betydande säkra felgrenar längs den valda optimala vägen, 2 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 3. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 40: 37 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 8, max 16. Av 11,605 distinkta säkra (läge, använda glid)-par saknar 2,261 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 37/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 100.0 %, överförd trigramstrategi 100.0 %; inlärd trestegsagent upp till fyra försök 100.0 %.
Visuell katalog: flik 01. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 02

Gammal 12 som tidig läsövning: två likvärdiga öppningar, följ spelplanens gränser och hitta en landning på stenen.

Startändring: uggla C1 → G1, P1 H1/W → C5/N. Sten: G4. Bristningen: A5. Träd till: B2, C2, D2, E2, G2, B3, G3, F5, B6; bort: A3, B5, C5, D5, G5.
Modell: 525 tillstånd, 2 starka komponenter, 14 kortaste riktningstexter, 2 betydande säkra felgrenar längs den valda optimala vägen, 0 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 13. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 54: 41 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 15, max 19. Av 9,689 distinkta säkra (läge, använda glid)-par saknar 2,274 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 19.4 %, överförd trigramstrategi 1.9 %; inlärd trestegsagent upp till fyra försök 100.0 %.
Visuell katalog: flik 02. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 03

Gammal 13: första verkliga hypotesprövningen. En lockande geometrisk förkortning är farlig; det lönar sig att planera nästa frihugg.

Startändring: uggla H3 → B1, P1 H4/N → D3/E. Sten: E4. Bristningen: C4. Träd till: C1, E1, F1, A2, F2, F3, B5, B6, C6; bort: E2, G2, B3, D5, E5, F5, H5, A6.
Modell: 822 tillstånd, 1 starka komponenter, 2 kortaste riktningstexter, 11 betydande säkra felgrenar längs den valda optimala vägen, 1 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 8. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 54: 40 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 18, max 24. Av 26,253 distinkta säkra (läge, använda glid)-par saknar 8,786 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 18.7 %, överförd trigramstrategi 0.0 %; inlärd trestegsagent upp till fyra försök 70.0 %.
Visuell katalog: flik 03. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 04

Gammal 14B: skilj en bra öppning från en bra fortsättning. Flera öppningar fungerar, men lokalt målsökande räcker inte.

Startändring: uggla A6 → F5, P1 G1/W → A6/E. Sten: E3. Bristningen: G1. Träd till: H1, D2, F2, A3, A4, D5, E5, G6, H6; bort: C1, C2, C3, D3.
Modell: 1,006 tillstånd, 40 starka komponenter, 32 kortaste riktningstexter, 9 betydande säkra felgrenar längs den valda optimala vägen, 3 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 15. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 57: 42 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 20, max 25. Av 20,299 distinkta säkra (läge, använda glid)-par saknar 5,266 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 0.0 %, överförd trigramstrategi 0.0 %; inlärd trestegsagent upp till fyra försök 70.8 %.
Visuell katalog: flik 04. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 05

Första nya kontrasten utan P2: bryt mönstret att alltid gå direkt mot stenen; bedöm följden av en säker men dyr avvikelse.

Startändring: uggla A1 → A1, P1 B5/N → B1/N. Sten: C4. Bristningen: D3. Träd till: –; bort: D2, F2, D5.
Modell: 1,292 tillstånd, 1 starka komponenter, 1 kortaste riktningstexter, 13 betydande säkra felgrenar längs den valda optimala vägen, 4 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 14. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 54: 40 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 17, max 21. Av 22,601 distinkta säkra (läge, använda glid)-par saknar 5,796 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 7.1 %, överförd trigramstrategi 0.0 %; inlärd trestegsagent upp till fyra försök 85.9 %.
Visuell katalog: flik 05. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 06

Observera P1 både som stopp och som figur som kan avledas. Första slotten där den skyddade P2-händelsen kan presenteras.

Startändring: uggla D3 → B3, P1 F2/N → C1/N. Sten: G1. Bristningen: G6. Träd till: B2, F2, G4, C5; bort: F3.
Modell: 487 tillstånd, 7 starka komponenter, 44 kortaste riktningstexter, 8 betydande säkra felgrenar längs den valda optimala vägen, 4 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 14. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 50: 36 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 17, max 21. Av 7,657 distinkta säkra (läge, använda glid)-par saknar 2,480 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 0.0 %, överförd trigramstrategi 0.0 %; inlärd trestegsagent upp till fyra försök 93.2 %.
Visuell katalog: flik 06. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 07

Riktningsövning: använd en omväg för att etablera inträdeslinjen. Svaga policyers träffar kontrolleras särskilt före låsning.

Startändring: uggla H3 → G4, P1 E1/N → H3/N. Sten: G6. Bristningen: E2. Träd till: C3; bort: –.
Modell: 458 tillstånd, 73 starka komponenter, 22 kortaste riktningstexter, 2 betydande säkra felgrenar längs den valda optimala vägen, 0 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 16. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 44: 28 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 15, max 18. Av 12,906 distinkta säkra (läge, använda glid)-par saknar 3,987 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 1.7 %, överförd trigramstrategi 68.8 %; inlärd trestegsagent upp till fyra försök 99.9 %.
Visuell katalog: flik 07. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 08

Byt från enkel närhet till framtida landningspunkt. Slotten har kvar sin väntade, icke-dödliga P2-rytm.

Startändring: uggla C6 → E2, P1 D4/S → E6/N. Sten: C3. Bristningen: D2. Träd till: G4; bort: G5.
Modell: 316 tillstånd, 15 starka komponenter, 386 kortaste riktningstexter, 3 betydande säkra felgrenar längs den valda optimala vägen, 0 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 15. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 40: 25 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 13, max 16. Av 7,013 distinkta säkra (läge, använda glid)-par saknar 2,030 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 20.3 %, överförd trigramstrategi 100.0 %; inlärd trestegsagent upp till fyra försök 100.0 %.
Visuell katalog: flik 08. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 09

Rum som medvetet kräver längre horisont än de närmast före. Behåll extra budget och följ upp om upplägget läses som en regel eller som gissning.

Startändring: uggla E2 → G5, P1 B1/N → C6/S. Sten: D3. Bristningen: B5. Träd till: A4, C4, D4, G4; bort: C2, G2, B4.
Modell: 818 tillstånd, 9 starka komponenter, 17 kortaste riktningstexter, 11 betydande säkra felgrenar längs den valda optimala vägen, 3 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 15. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 65: 50 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 20, max 25. Av 19,110 distinkta säkra (läge, använda glid)-par saknar 4,916 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 0.0 %, överförd trigramstrategi 7.5 %; inlärd trestegsagent upp till fyra försök 93.8 %.
Visuell katalog: flik 09. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 10

Riktningsprioritering under hot: lokalt rimliga genvägar får inte ersätta planering. Kräver riktat speltest om visuella heuristiker klarar rummet för lätt.

Startändring: uggla H4 → B4, P1 D1/W → H4/S. Sten: D2. Bristningen: C5. Träd till: D3, E4; bort: –.
Modell: 784 tillstånd, 64 starka komponenter, 420 kortaste riktningstexter, 10 betydande säkra felgrenar längs den valda optimala vägen, 4 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 16. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 50: 34 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 15, max 20. Av 12,917 distinkta säkra (läge, använda glid)-par saknar 4,041 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 27.5 %, överförd trigramstrategi 0.0 %; inlärd trestegsagent upp till fyra försök 96.8 %.
Visuell katalog: flik 10. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 11

Första slutaktsrummet: kombinera flera säkra förberedelser; felvägen får ha en kostnad men ska inte kräva återspelning av föregående rum.

Startändring: uggla A6 → C3, P1 A3/N → A4/S. Sten: D4. Bristningen: C2. Träd till: B3, H3, E5, H5; bort: B5, C5.
Modell: 405 tillstånd, 38 starka komponenter, 868 kortaste riktningstexter, 9 betydande säkra felgrenar längs den valda optimala vägen, 5 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 9. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 54: 33 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 21, max 24. Av 6,552 distinkta säkra (läge, använda glid)-par saknar 2,338 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 0.0 %, överförd trigramstrategi 0.0 %; inlärd trestegsagent upp till fyra försök 44.5 %.
Visuell katalog: flik 11. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 12

Variationspunkt mellan tätare resonemangspussel. Låt spelaren tillämpa inlärd geometri utan att göra rummet till ett rent andningshål.

Startändring: uggla G1 → E3, P1 C5/N → A4/S. Sten: G4. Bristningen: A5. Träd till: A3, C3, D3; bort: B2, C2.
Modell: 659 tillstånd, 37 starka komponenter, 15 kortaste riktningstexter, 7 betydande säkra felgrenar längs den valda optimala vägen, 3 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 17. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 69: 52 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 17, max 20. Av 16,130 distinkta säkra (läge, använda glid)-par saknar 2,913 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 0.0 %, överförd trigramstrategi 3.2 %; inlärd trestegsagent upp till fyra försök 81.4 %.
Visuell katalog: flik 12. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 13

Analys av startfas och positionering på den bevarade faroraden. Pröva alternativa P1-faser mot samma visade träd.

Startändring: uggla B1 → B1, P1 D3/E → E3/E. Sten: E4. Bristningen: C4. Träd till: –; bort: –.
Modell: 1,004 tillstånd, 16 starka komponenter, 510 kortaste riktningstexter, 10 betydande säkra felgrenar längs den valda optimala vägen, 1 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 7. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 57: 36 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 18, max 24. Av 27,331 distinkta säkra (läge, använda glid)-par saknar 9,065 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 20.2 %, överförd trigramstrategi 0.0 %; inlärd trestegsagent upp till fyra försök 74.2 %.
Visuell katalog: flik 13. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 14

Sista hela prövningen före finalen: läs avledningen med ett senare landningsmål i åtanke, inte bara den närmaste fria linjen.

Startändring: uggla F5 → F1, P1 A6/E → C1/S. Sten: E3. Bristningen: G1. Träd till: H2, F4; bort: –.
Modell: 733 tillstånd, 9 starka komponenter, 50 kortaste riktningstexter, 14 betydande säkra felgrenar längs den valda optimala vägen, 4 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 22. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 62: 40 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 22, max 25. Av 13,840 distinkta säkra (läge, använda glid)-par saknar 4,929 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 0.0 %, överförd trigramstrategi 0.0 %; inlärd trestegsagent upp till fyra försök 64.0 %.
Visuell katalog: flik 14. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

### Bana 15

Final utan ny regel. Samma fasta kuliss, sten och Bristning som i den frysta kandidaten; ugglans/P1:s startläge varieras. Codans dynamiska färdiga P1-läge måste fortfarande jämföras native.

Startändring: uggla D2 → H5, P1 C2/W → C2/E. Sten: D4. Bristningen: B4. Träd till: –; bort: –.
Modell: 1,103 tillstånd, 9 starka komponenter, 3,384 kortaste riktningstexter, 15 betydande säkra felgrenar längs den valda optimala vägen, 7 felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen omöjlig; tas bara farocellen bort blir den 24. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.
Budget 82: 58 glid utöver optimal väg; P90 för säker väg från ett modellerat läge är 26, max 30. Av 47,992 distinkta säkra (läge, använda glid)-par saknar 12,027 säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.
Riktat motprov: 0/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning 0.0 %, visuell heuristik 0.0 %, överförd trigramstrategi 0.1 %; inlärd trestegsagent upp till fyra försök 29.1 %.
Visuell katalog: flik 15. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.

