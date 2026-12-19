# UNCLASSIC II: urval och matematisk grind

Detta är modellbevis för exakt de åtta aktiva kandidaterna, inte emulator- eller hårdvarubevis. Kartkatalogens bilder är modeller, inte spelbilder. JSON och råarkivet innehåller lösningsuppgifter.

## Skyddszon och urval

Hålet är cell 27 = (3,3) och Bristningen cell 11 = (3,1), i ett 8×6-rutnät med nollbaserade koordinater. Inget träd får stå i den slutna Chebyshev-rutan rad 2–4 och kolumn 2–4 runt hålet; minsta möjliga träddistans är därmed två celler. Dessutom är hela hålets rad 3 fri från träd. Det sista kravet separerar hålet från träd även i Prototype I:s gråa stenkärna. Det ersätter inte native pixelprov. En öppen ruta är inte samma sak som en infart vid glid: modelldatan räknar endast verkliga säkra förflyttningar som avslutas på hålet.

Filtrering av den frysta atlasens 128 masker ger 14 kartor i exakt åtta globala familjer. En familj är band + familjenummer (dvs T2-F04 skiljer sig från T1-F04, enligt den ursprungliga 32-familjersdefinitionen). En karta har valts per familj. Inga nya masker eller ersättningsvarianter behövdes. Alla åtta har minst en riktig infartsriktning; fem har minst två.

## Rörelsebevis

Tillstånd har ugglans cell, P1:s cell, P1:s riktning och P2:s engångslås. Från varje tillstånd provas alla fyra riktningar. Gräns, träd och P1 blockerar glid. Första kontakt med Bristningen under sträckan är fatal, även om en annars giltig slutcell finns längre bort. P1 försöker gå en cell i aktuell riktning och prövar medurs till första möjliga steg; ugglan blockerar P1:s faktiska steg. Faktisk avledning kan sätta P2-låset, men P2 flyttar inget och skapar inga extra kollisioner. Vinst jämförs efter rörelse, inte under genomåkning. Blockerade kommandon debiteras inte. Modellen skiljer vanlig död med kvarstående glidbudget och lokalen som laddas om från budgetkollaps med full lokal budget. Sista glidet kan vinna. Ramcykler, FIRE/P2:s tidsschema, PCM, raster, poäng-/slumpval och övergångar i verklig ROM ingår inte i detta delbevis.

Två implementationer jämfördes kant för kant, inklusive eventflaggan: en egen cellbaserad stegning från ROM-kontrollflödet, och den tidigare oberoende referensgrafens förberäknade glidstrålar. 10 624 nåbara stabila lägen, 42 496 kanter (alla riktningar); 10 591 lägen nåbara från start utan död eller omstart. Baklänges-BFS följer bara säkra kanter till vinst. Samtliga nåbara lägen har en säker lösning om glidbudget ignoreras. Kortaste dödsfria lösning är 8–21 glid mot 48–63 i given budget. Även P2-låsta lägen efter en naturlig död är inkluderade. Ett läge med ytligt öppen mittcell räknas aldrig som vinst om glidet inte stannar där.

Budgetprodukten (stabilt läge × kvarvarande glid) innehåller 345 428 nåbara lägen. I 115 034 av dessa är återstående budget kortare än kortaste säkra lösning, så spelaren kan behöva ny lokal start; det är ingen permanent fälla. Detta är antalet tillstånd i grafen, inte sannolikhet för en verklig spelare. 48 produktkanter visar vinst på sista glidet. Kända omstarter kan aldrig importera annan kartgeometri i denna modell; native kontroll krävs.

## Stresstest

Exakt absorberande budget-DP räknar uniform chans vid slump bland accepterade glid. Den ligger mellan cirka 0,049 % och 11,475 % för olika kartor. Nio agentstrategier × 256 frön × åtta kartor ger 18 432 prov. Optimala agenten löser alla kartor utan död. Tre-stegsplaneraren misslyckades på alla 256 frön för sista kartan; konstruktionen är ändå bevisat lösbar, inte nödvändigtvis mänskligt välbalanserad.

Alla 340 periodiska ord av längd 1–4 kördes per karta, till vinst, slut på budget eller exakt upprepning av deterministiskt tillstånd. 5 av 2 720 kart/ord-par vann, samtliga på de tre tidiga kartorna. Inget periodiskt ord vann på mer än en av de åtta kartorna. Testet lovar inte att ingen enkel spelare kan vinna med en sådan sekvens eller att blind upprepning över flera fulla lokala omstarter har samma chans. Det visar att identiska korta kontrollord inte löser spelläget generellt.

## Reproduktion

Från arbetsytans projektrot: python unclassic-prototype-ii/model/qualify.py , python unclassic-prototype-ii/model/catalog.py och python unclassic-prototype-ii/model/witnesses.py. Körningen använder oförändrade arkiverade kopior i reference/ av unclassic/results/maps.json, unclassic/src/reference_graph.py och unclassic/src/stress.py från designen; verifiera atlasens exakta SHA-256 i rapporten. Python-paket: numpy, scipy, Pillow, reportlab. RAW.npz grupperar per ROM-kartindex. Grafkolumner: uggla/P1/heading/P2, fyra destinationer (-1 vinst), fyra kantklasser (0 blockerad, 1 säker, 2 död, 3 vinst), minsta säkra glid. Periodik: vinst, försökskommandon, dödsfall, glid kvar, bevisad blockeringscykel. Agentdata: vinnande försök (0 = ingen vinst), glid, dödsfall, lokala budgetomstarter.
