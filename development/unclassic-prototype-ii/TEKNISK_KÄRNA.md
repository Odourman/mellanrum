# UNCLASSIC Native Technical Prototype II: implementation och begränsningar

Utgångspunkt: Native Technical Prototype I, utvecklingskällcommit 441c7036ff92fa4974d13c0106921c698166d740, GitHub Issue #87 kommentar 7871632673. Ägaren godkände denna avgränsning den 19 december 2026 kl. 18.42 CET. Frozen Puzzle Rebalance II (d9f851…c925) och tidigare prototyp (d2342d…e48a) ändras inte.

## Åtta kartor, inget livebygge

- Ugglan och P1 laddas med respektive godkända startvärden, rörelse och skyddade händelseregler använder gemensamma motorn. Varje game map använder en av atlasens redan framtagna trädmasker, ingen improviserad placering på maskinen.
- Hål 27 = (3,3), Bristningen 11 = (3,1), samma som Prototype I. Trädfri 3×3 skyddszon (Chebyshev-avstånd minst två) plus hela målraden. I Stella syns 104 ordinarie grå hålpixlar i samma rektangel i lugn fas i samtliga åtta kartor, inga grå träd. Skyddet ändrar inte P2:s ordinarie avsiktliga, tillfälliga bildintrång. Bristningens befintliga färgmask kan skymma en del av ett träd i dess egen rad; den är inte den tidigare gråfärgningen intill hålet.
- Varje atlasfamilj representeras en gång, enligt atlasens definition (band + familje-ID). Åtta familjer, 48 faktiska ROM-rader. Cell 27 vinns bara vid en säker landning, inte genom att svepa över den. Modellrapporten visar alla möjliga faktiska infartsriktningar.
- Säker väg från varje nåbart stabilt läge utan budget; det är inte ett löfte att valfria omvägar alltid räcker med budget kvar. Alla startlägen har en dödsfri lösning inom budget. När budgeten tar slut laddas samma karta om; vanligt dödsfall behåller samma karta och budget efter det debiterade draget. All intjänad poäng bevaras vid båda.
- Det finns ingen sista karta. Samma BCD-poäng som i Prototype I, sex siffror och mättnad vid 999999. Poängmättnad avbryter inte spel eller kartval. Hård RESET går tillbaka till titelskärmen och nästa nytt spel börjar på noll; det är inte en lokal omstart.

## Slump och spelbarhet

Fysiska FIRE-startens bildräknare ger åtta bitars startvariation och initial karta. En 16-bitars maximal Galois-LFSR (mask B400) stegas därefter endast efter avklarat rum. Låga tre bitar 1–7 väljer en relativ förskjutning; 0 dras om. Samma karta/familj kan aldrig följa direkt. Varken miss, död eller en budgetkollaps avancerar generatorn. Sekvensen är deterministisk vid samma startbild och inte en kryptografisk källa. Inga 128 kartor är aktiva, och ingen generator kan konstruera en ny olösbar karta i spelet.

Hela modellperioden: 65 535 registersteg, 57 344 accepterade drag före återkommande följd; 14 steg högsta uttag över hela cykeln, högst 415 CPU-cykler inklusive JSR och RTS med konservativ grenräkning. 1 048 576 val över samtliga 256 launcherfrön, alla 56 tillåtna ordnade övergångar förekom. Andel per karta 12,44–12,55 %, närmaste senare återkomst efter två val, medel 7,99, längsta uppmätta mellanrum 73. Dessa är modellresultat; nativ giltighet verifieras separat med samma regler och verkliga styrtaper.

## RAM, raster, bankning och PCM

Den tidigare SELECT-latchen på F9 återanvänds som låga slumptillståndet först efter att UNCLASSIC startat, FA är titelval före start och sedan karta 08–0F. FB är enda nya persistenta byte; start skriver det entydigt, spel- och poängvisningens korta textrader når inte FB. F6–F8 förblir BCD-poäng. Ingen ny fysisk RAM. Native minsta SP FB betyder fyra använda stackbyte vid FC–FF, ovanför slumptillståndet. Den nya bank-1→2→1 laddningsvägen använder BIT vid ordinarie F6-hotspots och ingen extra stack. Själva kartdataavläsningen går aldrig över FFF6–FFF9. Fyra banker om 4 KiB, 6507, RIOT och TIA utan specialhårdvara.

Kartornas kompakta renderindex löses före andra radens WSYNC. Tidiga PF/GRP-nollskrivningar och den synliga andra radens förankring har CLASSIC:s tidigare cykelpositioner; slutgren vid F1FD korsar inte sida. Interimprover på andra SHA används endast som fejlfynd, inte som slutbevis. Faktiska scanlines, RIOT-minima och visuell kvalificering anges separat. Inga WCET- eller fysisk hårdvarubevis påstås.

58 598 TIA-ljudskrivningar stämmer i register, värde, ordning och bildruta mot båda tidigare referenserna i CLASSIC. Fas skiljer sig på 61 gameplaybilder mot Prototype I; två av 5 191 268 stereosamplepar skiljer sig. Båda är FIRE-tystningar där AUDV0/1 fortfarande nollas, men 18 färgklockor senare (cirka fem mikrosekunder). Den större äldre fasavvikelsen mot Puzzle Rebalance II är huvudsakligen ärvd från Prototype I:s titellogik, inte ändrade noter. Ingen bitexakt PCM, fysisk maskin eller mänsklig upplevelse påstås. Se den separata fasanalysen och dess råspår.

Nästa grind: MAIN XIII bedömer faktisk mänsklig spelvariation från de åtta kartorna. Ingen integrering av fler kartor, ingen merge och ingen release utan nytt mandat.
