# MELLANRUM: SKOGEN SOM LYSSNAR
## UNCLASSIC — Native Technical Prototype III

**DEVELOPER_EMULATOR_PASS / NATIVE_PROTOTYPE_PLAYTEST / FULL_ATLAS_HOLD / NO_MERGE / NO_RELEASE**

- Källcommit: `a9bf427819744f04f4e1b5eb1062040c7fd10f9e`, separat gren `romdev-xiii/unclassic-prototype-iii`.
- SHA-256: `61dc87409bb458992f889beab01264c7293d0f6e61aeedd38f140a60093ad5c3`. ROM: 16 384 byte NTSC F6, 6507/TIA/RIOT, 128 byte RAM; 262 mogna scanlines.
- Fryst före integration: Prototype II `5112cc17ad0ae8e32cf0eb9a85be9a540ecb7a521b163c966ad459fd3bf20de2`. Puzzle Rebalance II och övriga original ändrades inte.
- Faktisk `SMOKE_PASS` med delad Atari-toolchain. Två rena, byteidentiska DASM-byggen; källan har dessutom hämtats tillbaka från den faktiska GitHub-commiten och gett samma ROM i två till fristående byggen.

### Åtta expertkartor

| Poäng | Kartfamiljer | Kortaste säkra lösning | Individuell budget |
|---|---|---|---|
| 0–4 | EX-T1-F009 / EX-T1-F029 | 27 / 28 | 42 / 44 |
| 5–9 | EX-T2-F033 / EX-T2-F060 | 31 / 32 | 49 / 50 |
| 10–19 | EX-T3-F069 / EX-T3-F073 | 39 / 39 | 61 / 61 |
| 20+ | EX-T4-F121 / EX-T4-F127 | 52 / 53 | 81 / 83 |

Ingen F102 eller F110. Hål 27, Bristningen 11, godkänd skyddszon kvar, samma karta och poäng vid lokal omstart. Ingen tidsbaserad vinnarfunktion. Modellens säkerhetsgaranti bortser från återstående glidbudget; alla åtta ursprungliga starttillstånd klaras inom sina egna budgetar. Upprepade drag för att påverka P1 kan förekomma; dem ska ett mänskligt speltest bedöma. En miljon modellerade val verifierade alla frön och bandövergångar. Med två kartor och icke-repetition växlar de **deterministiskt inom bandet**, PRNG väljer vilken karta vid bandgränsen. Poäng 20+ har följaktligen bara två alternerande kartor; inte avsett att representera slutproduktens variation.

### Faktisk native kvalificering på samma SHA

| Prov | Resultat |
|---|---|
| Stella naturliga UC-vinster | 1000, 1929783 körda frames i fem kalla starter; samtliga 20/20 tillåtna ordnade övergångar, inklusive alla 12 övergångspar mellan band |
| Gopher2600 naturliga UC-vinster | 23 över 29749 bildrutor; alla fyra band och åtta kartor |
| CLASSIC kampanj | 15/15 rum och hela codan, 1 200 coda-frames i vardera Stella och Gopher2600 |
| CLASSIC riktade | 60 Stella / 30 Gopher2600; samtliga 14 lösenord, blockerade rörelser, Bristningen och budgetvägar samt vanlig entré där tillämpligt |
| CLASSIC neutral | 5400000 kontinuerliga neutralframes, 15 × 360 000 |
| UNCLASSIC neutral | 2880000 kontinuerliga neutralframes, 8 × 360 000 |
| UNCLASSIC stress | 100000 varierade och 21504 periodiska fysiska knappmönster (emulerade), extra stressvinster 0; ingen oavsiktlig poäng |
| Riktade UNCLASSIC | 48 = 8 ankomster/renderingar och per karta P2, död, död efter P2, sista glidet samt budgetuttömning |
| Styrpanel | 1 000 SELECT-kanter vardera i båda emulatorer; hållning, ny FIRE-kant och RESET kontrollerade |
| Poängmättnad | Separat diagnos: endast startpoäng injicerades till 999998; två riktiga vinster bevarade 999999 och kartbyte. Ej del av de naturliga 1 000 |
| Inga skyddade rasterregressioner i proven | 262 efter uppstart, observerad maxstack 4 byte, mätta scoremarginaler och bankgrindar i RESURSER.md och råspåren |

### Retrograd musik och CLASSIC

Först kvalificerades en isolerad ROM med musiklösning A (source d939176b07016b5fadf22d643629e5bd57e017b5, SHA bade1d4b07fe1eda61752b1abd671d4481937568540ac7109467fc4018a655f7); därefter kartintegration. Metod A använder `i XOR $3F` för båda kanalernas 64 musikslotar, bibehåller den framåtgående klockan, musiktabeller, volym, pauser, tonlängd, klang och spelregler. +47 kodbyte, 0 data, 0 RAM, 0 stack och 0 nya bankövergångar för musiken. Gemensam titel/coda/poängpanel och SFX är inte retrograderade. Faktiska noter, hela loopar, aktiva P2/FIRE-spann samt pausad musik och återinträde i båda emulatorer har separata spår.

På integrerad III är CLASSIC:s 9 908 Stella-pixelfingeravtryck, 5 191 268 PCM-par och 58 592 tidsatta TIA-skrivningar exakt lika Prototype II; i Gopher2600 matchar 58 598 exakta TIA-skrivningar. Mot äldre fryst Puzzle Rebalance II finns dokumenterade **ärvda** skillnader: 2 340 tidspositioner över 446 bilder, 1 905 137 tidigare PCM-skillnader och avsiktlig äldre meny/titelgrafik (142+1 bilder). De är inte införda i denna prototyp. Ingen ny mot Prototype II i kontrollerade CLASSIC-spår. Se AUDIO_QUALIFICATION.md för fördelning, 2 × hela loopar i båda riktningarna och TIA-data. A/B innehåller genuint ljud från det integrerade byggobjektet plus en isolerad samma-karta-jämförelse.

### Nästa grind

Frys exakt denna kandidat under mänskligt provspel. Kvalificera den senare 128-kartors laddaren och RAM-cache isolerat, med faktisk mätning av cykler, P2/FIRE och komposition i alla banker, innan expansion. Statiskt platsförslag och 1 024-byteplan finns i ATLAS-128-FEASIBILITY.md. Ingen hel atlas integrerades. Ingen officiell merge, release, egenpåstådd oberoende VERIFICATION/PACHINKO eller fysisk RetroN 77-kvalificering. De mätta timermarginalerna är inte en matematisk WCET över hela spelet.

