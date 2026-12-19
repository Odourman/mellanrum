# Expertatlas: sökproveniens, variation och motprov

SOURCE_ONLY. Programmen här är värddatorns exakta spelmodeller och urvalsmetoder; inget är en produkt-ROM, en pågående native integration eller hårdvarubevis. Projektets skyddade placeringar är målcell 27 och Bristningens cell 11. Hela rad 3 och 3×3-området kring målet är trädfria. Övriga celler medger 33 fria trädbitar efter undantag för Bristningen.

## Sökning

expert.cpp betygsätter alla lagliga startposekombinationer per trädmask, inte ett slumpvalt startläge. Den konstruerar riktade kanter med ugglans faktiska glid, blockerande P1 och den medurs P1-patrullen. Blockerade kommandon, terminal vinst och död hålls skilda. Baklänges-BFS ger kortaste dödsfria lösning. En andra baklänges-BFS från varje olösbart stabilt tillstånd förkastar varje start som kan nå en säker permanent fälla. Att budget räknas bort här är avsiktligt; individuella budgetar verifieras separat. P2-låset projiceras bort endast i den snabba sökningen eftersom det inte ändrar kollision eller rörelse. Den efterföljande oberoende granskningen räknar P2-låsat tillstånd explicit.

Upp till 2 304 kombinationer per 48-rutors kvadrat utan P1-riktning, fyra riktningar per position; olagliga, överlappande och terminala lägen undantas. Bandstyrd evolution använder trädmutationen placera/ta bort/flytta, slumpmässiga omstarter och lokala elitfack efter antal träd/Hamming-geometri. Det är en iterativ, reproducerbar sökning, inte en full enumeration av 2^33 och inte ett bevis för den globala maxlängden. Slumpen är här endast modell-/spelverktyg utan säkerhetsanspråk. C++-loggklass 89 samlar längder 89 och uppåt; varje CSV för positiva träffar har exakt längd per mask, och record-/DONE-rader ger exakt högsta observerade.

| Frö | Försök | Unika inom körningen | 25+ glid | Längsta observerade |
|---:|---:|---:|---:|---:|
| 371369 | 20 000 | 15 944 | 1 481 | 101 |
| 80817 | 160 000 | 109 921 | 12 101 | 83 |
| 112617 | 160 000 | 95 118 | 8 375 | 110 |

340 000 försöksiterationer. De tre körningarna har dubbletter sinsemellan; CSV-unionen är 20 662 unika godkända masker med minst en lösning på minst 25 glid, inte summan av tabellens tredje/fjärde kolumn. Exempel på exakt observerad lösningslängd 110 är mask 634100025043, uggla 47, P1 22 med riktning 1; detta valdes inte in som normal spelbalans.

## Variation och riktade revideringar

shortlist.py väljer 32 varianter per band enligt målintervallen, optimerar minsta Hammingavstånd och avvikelser i trädradsprofiler och undviker att stapla snarlika masker. Det preliminära urvalet i SELECTED.json är inte den slutliga designen. Agenttester fångade bland annat två överlättade planeringsbanor i band II och ett fall som kunde spelas igenom med samma korta periodiska kontrollord. Det preliminära slutbandet innehöll också tre fall som delade en representativ kortaste sekvens och krävde 39 omedelbara riktningsvändningar på varje kortaste väg. Dessa fall var avsiktliga förkastningar, inte maskerade brister.

reserves.py, reserves_t4.py och t4_additional.py skapar separata reserver för riktade ersättningar. spawns.cpp kan granska fler startpositioner per mask än det ursprungliga sökarkivets enstaka bandrepresentanter. Host-sökningen använder kortaste lösning, närmaste trädmaskpar och provisoriska profiler; separat policyjämförelse, dual graph audit och slutlig atlasidentitet gäller design/FINAL_SELECTION.json. Reserve-policyer är egna förprov utan UCT och ska inte förväxlas med den enda slutliga policykörningen på den frysta designfilen.

## Tolkning av strategidata

strategy.py räknar entropin log₂ av antalet exakt kortaste styrordssekvenser, minsta P1-stopp på någon kortaste rutt, minsta antal direkta riktningsvändningar på någon kortaste rutt, minsta antal verkliga val med säkert suboptimalt alternativ längs varje kortaste rutt, och minsta faktiska P1-avledning nödvändig bland alla säkra vinster. De olika minima kan uppnås av olika rutter och bör inte summeras som om de kom från samma rutt. Det stationära P1-motprovet fryser P1 på startcellen men bevarar kollision; inga spelregler ändras. Den representativa minimibacktrack-ruttens upprepade ordlängd är inte en undre gräns för alla optimala lösningar; rapportera den som ett riskmått, inte som en tvingad rytm.

P1-nödvändighet vid faktisk mållandning kommer också av skyddszonens geometri: de fyra intilliggande rutorna är fria från träd, målet är ingen kant, och ett glid kan inte stanna på målet om den följande rutan omedelbart efter målet fortfarande är fri. Det var därför inte legitimt att jämföra varianters svårighet enbart med borttagen P1; stationärt motprov, aktiva avledningar, verkliga val och ruttvariation ger mer information.

STRATEGY_WITNESSES_WITH_SPOILERS.json innehåller riktiga facit för respektive dataset och ska endast återfinnas i lösnings-/evidensdelen, inte i den visuella katalogen.

## Reproducera

    g++ -std=c++20 -O3 expert.cpp -o expert
    ./expert 20000 371369 > pilot.csv 2> pilot.log
    ./expert 160000 80817 > search-80817.csv 2> search-80817.log
    ./expert 160000 112617 > search-112617.csv 2> search-112617.log
    python shortlist.py
    g++ -std=c++20 -O3 spawns.cpp -o spawns
    OPENBLAS_NUM_THREADS=1 python reserves.py
    OPENBLAS_NUM_THREADS=1 python reserves_t4.py
    OPENBLAS_NUM_THREADS=1 python t4_additional.py
    OPENBLAS_NUM_THREADS=1 python strategy.py ../design/FINAL_SELECTION.json final

Gör detta i sökkatalogen; spawns/restkörningar använder referenskoden och den oberoende auditmodulen i projektpaketet. Algoritmerna använder deterministiska heltalsfrön. Geometri, lösbarhet, färdig budgetkvalificering och omstart är separata bevisnivåer. Fysisk Atari-testning, mänsklig upplevelse och empirisk balans är inte körda här.
