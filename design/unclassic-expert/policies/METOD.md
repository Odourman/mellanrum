# Jämförande agentprov och exakt budgetanalys

Detta är datorberäknad pusseldesign på modeller, **inte** ett native ROM-prov, mänsklig upplevelse eller oberoende produktverifiering. Samma koordinatmodell jämför CLASSIC Puzzle Rebalance II (15), den ursprungliga atlasen (128), Prototype II (8) och den nya expertatlasen (128) på respektive beslutad glidbudget. CLASSIC:s designmetadata innehåller några ärvda historiska värden för kortaste lösning; varje faktiskt kartläge räknades om från den arkiverade ROM-kandidatens geometri i stället för att kopiera dessa tal. P2 ingår som logiskt spärr-/exponeringstillstånd men är inte en avatar eller kollisionssfär. Kontroller körs i stabila beslutslägen, inte i bildrutor mitt i ett glid.

## Reproduktion

C++17 och Python med NumPy/SciPy behövs. De senare används i referensoraklet, C++ för UCT. Från katalogen med denna rapport:

    g++ -std=c++17 -O3 uct.cpp -o uct
    OPENBLAS_NUM_THREADS=1 python diagnose.py --classic CLASSIC_KÄLLA.json --old URSPRUNGLIG_ATLAS.json --proto PROTOTYPE_II_ÅTTA.json --output BASELINE --workers 4
    OPENBLAS_NUM_THREADS=1 python diagnose.py --expert EXPERT_MAPS.json --output EXPERT --workers 4

De fyra filernas exakta SHA-256 och antal finns i resultatens intake-listor. Flera oberoende simuleringar ska köras på separata outputnamn. Körning utan UCT går med argumentet --skip-uct, men används inte för de slutliga matriserna. JSON har profiler och gruppstatistik. NPZ har radmatriser: vanliga agenter kolumn [försök där vinst registreras, debiterade glid, dödar, budgetomstarter], UCT [vinst, glid, dödar], samt periodiskt matrisprov i ordningen ESWN × längd 1 till 4. Inga lösningssekvenser i den spoilerfria kartkatalogen. Resultaten identifierar inte mänsklig felfrekvens.

## Policies

- **Uniform exakt:** vi räknar sannolikhet för absorberad vinst inom b debiterade glid via den ändliga Markovkedjan v(b+1,s) = (antal omedelbara vinstdrag + summan av v(b,t) för möjliga fortsättningar) / antal debiterade drag. Flytt som dör förbrukar ett drag, sedan återställs positionen lokalt och P2-låset behålls. Blockerade kommandon har noll kostnad och tas bort ur det uniforma betingade urvalet. Exakt rekursion, flyttalsutvärderad. Beräknas också utan någon död, med -25 % och +25 % glidbudget och vid exakt samma marginal över optimum (+12 och +24). Rapporterad total är medel av per-kartans sannolikheter, inte en beräknad kampanjvinst.
- **Uniform simulerad, medurs och anti-reversering:** 256 deterministiskt frösatta försök vardera per karta. Medurs söker efterföljande tillåten riktning i samma rotationsordning; anti-reversering lägger straff på omedelbar motsats.
- **Närmaste mål och P1-lokal:** Manhattan-proxy, säkerhetsstraff, direkt vinstprioritet; den senare ser även den omedelbara P1-avledningen, stopp och närhet. Ingen av agenterna använder facit eller global BFS.
- **Plan 3/6/12:** djupbegränsad lookahead med diskonterad slutdistansheuristik. Samma regler och lätt frösatt variation vid likvärdiga drag. Den begränsade horisonten räddar inte agenter från heuristiska återvändsgränder.
- **UCT:** 32 frösatta försök per karta, 40 simuleringar per styrbeslut, högst 18 glid i varje rollout, UCB-träd och svagt målstyrt rollout-beteende. Absolut omedelbar vinst accepteras; död straffas i utrullningen. Inte liktydigt med en sökning som finner optimala vägar. Rapportens konfidensgränser följer Wilsons intervall för det stickprovet, inte ett oberoende mänskligt urval.
- **Lärande:** djup-3 lokal heuristik, minne av tidigare utforskade (tillstånd,drag) och straff för upprepning; får göra fyra lokala budgetförsök. Första vinstförsöket kan jämföras direkt med övriga, medan upp till fyra försök särredovisas. Detta är inte ett neuralt nätverk eller allmän AI-träning.
- **Optimal:** baklänges-BFS i enbart säkra kanter. Behöver aldrig dö eller börja om innan vinst. Vinst 100 % betyder att karta och tilldelad budget medger den optimerade vägen, inte att en människa garanteras vinst.
- **Periodisk stresstest:** alla 340 ord av längd 1–4 för varje karta, ignorerar ej blockerade styrförsök; budget endast för laddade steg. När tillstånd, ordets position och oförbrukad budget återkommer avslutas banan som en exakt cykel. En vinst i ett sådant prov är inte ett automatiskt idle-win.
- **Komplexitet och återhämtning:** jämför även uppnåeliga tillstånd, egna/alternativa P1-positioner, verkliga stopp, P1-avledning, P1 avlägsnad respektive fast som statiskt hinder, valentropi, optimalvalets överraskning, betydelsefullt förgrenade beslut längs säker kortaste väg, säker återhämtningslängd och villkorad budget vid tidigaste säkra ankomst. Eftersom jämförelsen räknar livskraftiga beslut och kortaste väg separat kan inte en hög siffra ensam ersätta andra mått.

## Tolkningsregler

Högst optimal längd innebär inte orderbevis att *varje* slumpmässig rolloutsheuristik får svårare för varje nivå. Slump, sökstrategier och återhämtningskostnad kan ge olika rangordningar. En låg genomsnittlig vinst kan dölja en karta där en särskild strategi lyckas ofta. Rapportera extrema kartor i stället för att dölja dem. Väl valda genomsnitt och fasta budgetmarginaler stödjer designmålet men är inte mänskligt balansgodkännande.

Allt är **SOURCE_ONLY**. Ingen ROM, rasteryta, audio eller fysisk hårdvarubegränsning har prövats av denna modell.
