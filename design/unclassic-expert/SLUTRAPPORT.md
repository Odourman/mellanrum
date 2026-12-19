# MELLANRUM – UNCLASSIC som expertläge
**DESIGNKANDIDAT / SOURCE_ONLY / NATIVE-GRIND KRÄVS**

**128 nya kartor** kvalificerades matematiskt i fyra band, 32 per band. Ingen av de tidigare 128 nådde 25 optimala glid: de låg på 5–23; bara 14 höll den senare skyddszonen. De 15 frysta CLASSIC-rummen har 3–24. Den nya atlasen börjar på 26 och når 53. De svåra valen finns i motorns riktiga P1-lägen och vägarna till hålet, inte i en kallstarts­spärr eller en extra mekanik. Ingen ny ROM har byggts. Färdig Prototype II och Puzzle Rebalance II är oförändrade.

## 1. Nivå och individuella budgetar

| Registrerade poäng | Kartor | Kortaste dödsfria lösning | Glidbudget | Planerare 12 drag | UCT |
|---|---:|---:|---:|---:|---:|
| 0–4 | 32 | 26–28 | 41–44 | 45,5 % | 30,8 % |
| 5–9 | 32 | 31–34 | 49–62 | 30,4 % | 18,0 % |
| 10–19 | 32 | 38–44 | 59–69 | 33,3 % | 16,9 % |
| 20+ | 32 | 45–53 | 70–83 | 18,5 % | 6,1 % |

Optimal väg har 15–30 glid marginal. Individuell budget använder optimal väg, 95:e percentilen av tidiga säkra ankomster plus återhämtningsväg, samt 90:e percentilen av återhämtningslängd (exakt formel i DESIGN_NOTES). Den kan tillåta flera fel, men inte en godtyckligt lång omväg. I de 3 003 080 exakt nåbara budgettillstånden var 2 007 042 otillräckliga för en direkt säker lösning med just den kvarvarande budgeten; de är inte lika sannolika i verkligt spel. Samma karta kan provas igen, och ingen av dem är en permanent säker fälla utan budget. 442 riktade kanter visar att sista glidet får vinna.

## 2. Direkt jämförelse, samma matematiska villkor

| Atlas | Kortaste väg | Exakt uniform slump | Plan 3 | Plan 6 | Plan 12 | UCT | Lärande ≤4 försök | Periodiska vinster |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CLASSIC Rebalance II | 3–24 | 5,80 % | 36,6 % | 45,2 % | 84,2 % | 70,2 % | 72,2 % | 37 |
| Tidigare 128 | 5–23 | 9,40 % | 53,7 % | 75,1 % | 97,8 % | 85,7 % | 75,6 % | 175 |
| Proto II (åtta) | 8–21 | 3,22 % | 41,0 % | 69,7 % | 99,9 % | 77,3 % | 67,6 % | 5 |
| Ny expertatlas | 26–53 | 0,17 % | 2,1 % | 12,1 % | 31,9 % | 17,9 % | 10,5 % | 0 |

Den exakta slumpen väljer uniformt bland debiterade drag, inklusive dödliga, inte bland alla råa knapptryck. Optimallösaren vann från start i alla rum. Planerarna har explicita sökhorisonter och samma heuristikvillkor över alla atlaser. UCT har 40 utrullningar till djup 18, 32 frön per karta; övriga simulerade policyer 256 frön per karta. Totalt 723 168 huvudtrajektorier och 94 860 kart-/periodordpar i jämförelsen; deterministiska Markovkurvor och screening av reserver räknas separat. Rapporterad lärandevinst är inom högst fyra försök med lokal omstart.

Atmosfär och förståelse har inte simulerats. Den anspråkslösa kontrollen mot budget som enda svårighetsmekanism är den separata exakta budgetkänsligheten: vid +12 glid över optimum blir uniform vinst 0,126 % för expert mot 2,680 % för CLASSIC; vid +24 0,239 % mot 4,503 %. Kort agenthorisont och enskilda mätetal måste inte sjunka i varje band. Det råa lokala entropimåttet för optimalt nästa drag är 0.413 bitar mot CLASSIC:s 0.515; lägre betyder inte att den längre samordningen är enklare. Empirisk tröskel för människors frustration återstår.

## 3. Bindande säkerhet och faktisk variation

- Två självständiga grafmetoder matchar varje kant: 129 791 beslutslägen och 519 164 kanter. Noll säkra återvändsgränder när budget räknas bort, inklusive händelselås efter naturlig död. Alla 128 har en dödsfri lösning inom budget. Rörelsemodell, inte emulatormätning. Giltiga vinstkanter kräver ett aktivt glid och faktisk landning.
- Hål 27, Bristning 11, samtliga åtta grannceller och hela hålraden trädfria. P1 måste röra sig i samtliga 128: den oberoende ablationen når inte vinst med en fryst P1 vid start, heller inte utan P1. Den skyddade zonen bevarar tillgång och estetik men gör också ett verkligt P1-stopp nödvändigt i alla fyra riktningar. Medianen längs vald kortaste väg har 29.5 beslut med säkra alternativ enligt grafen.
- 128 unika masker och familje-ID:n. Kartpar skiljer minst 7 och i genomsnitt 13.28 av 33 tillåtna trädceller. 13 kartor byttes ut efter preflight för att skära bort höga kortplanerar-/periodiska träffar och framtvingat pendlande. 4 008 enträdsprov ändrade geometri utanför vald atlas; 900 gjorde start olösbar. Det är ett konkret skäl att aldrig slumpa träden fritt på konsolen. Safe-trap- och förändringsprofiler finns per karta, inga påståenden att alla mänskligt upplevda lösningsprinciper är unika.
- Kartval: 1 048 576 modellval, 256 tillåtna startfrön, noll direkta kart- eller familjeupprepningar. Föreslagen LFSR-stride sju efter avvisad stride ett (bara 62 av 992 övergångspar per band med överlappande bitfönster). Det sena bandet nådde samtliga 992 tillåtna par; medel 31.76 och minsta 2 val till en upprepning. Konservativt högst 5 dragningar. Fördelningen är ett deterministiskt speltest av en design, inte entropi från hårdvara. Kortaste tid till samma karta får vara två; det är inte synonymt med noll periodiska följder.

Avvikare för blindtest: EX-T1-F016 och EX-T1-F019 klarades av trestegsplaneraren i 41,41 % respektive 37,89 % av försöken, men inte av något av de 340 korta periodorden. I band 4 kräver EX-T4-F102 minst 38 omedelbara vändningar på varje kortaste 51-glidsväg; låt det inte ingå i den första native-gruppen och byt ut det innan bredare godkännande om omvägarna upplevs som transport snarare än pussel. Band 3 är aningen lättare än band 2 för 12-stegsplaneraren och lärande agenten, även om UCT och exakt slump har tydlig progression över alla band. Samtliga 128 representativa kortaste sekvenser är olika i sluturvalet; det säger fortfarande inte att spelarna upplever alla pusselprinciper som olika.

## 4. Atari 2600 och nästa grind

Föreslagen dataform är testad mot alla 128 poster och exakt fryst Prototype II: 1024 byte autentisk mask-/start-/budgetdata kan placeras i identifierad utfyllnad i bank 0 och 2, så ingen grafik behöver offras för dataplatsen. Det bevisar inte att loader, skyddad RAM-liveness, kod och cykelmarginaler samtidigt ryms. Hardware/PLACERING.md visar adresser, kandidatram, separation från CLASSIC, blankningsbudget och högsta risker. Faktisk SMOKE_PASS hör till referens-ROM:en, inte den ännu oimplementerade atlasen. Fyrbanks-F6/16 384 byte/128 byte och 262 scanlines är bindande för ett framtida native prov.

**Rekommendation:** Frys den matematiska atlasen och auktorisera först en isolerad loader/cache/renderargrind med högst åtta representanter (alla fyra tabellbaser, värsta mönster, budget och FIRE/P2-lägen). Kvalificera i Stella och Gopher2600 på exakt SHA och provspela sedan blint; utvärdera om upptäckarglädjen överlever startbandets högre krav. Gå inte till 128 runtime-kartor, merge eller release utan nytt MAIN-/ägarbeslut. Rörelse, originalmusik, P2, Bristningen, poäng, återhämtning och CLASSIC ska bevaras.

