# MELLANRUM – UNCLASSIC: Native Technical Prototype II

**BUILD_PASS / DEVELOPER_EMULATOR_PASS / ÅTTA KARTOR FRYSTA / FULL INTEGRATION HOLD**

- ROM: MELLANRUM_UNCLASSIC_PROTO_II_NTSC_F6.bin
- SHA-256: 5112cc17ad0ae8e32cf0eb9a85be9a540ecb7a521b163c966ad459fd3bf20de2
- Källcommit: 724e7eac5a38e02dc34312fffcb7fe87ba797116
- Gren: romdev-xiii/unclassic-prototype-ii
- Storlek och mapper: 16 384 byte NTSC F6, fyra banker om 4 KiB, 128 byte RAM; ingen extra hårdvara.
- Bygge: två rena byteidentiska DASM-byggen; återhämtade publicerade källfiler byggs byteidentiskt. Gemensam toolchain har verklig SMOKE_PASS med Stella och Gopher2600.

## Spel och kvalificerad kartatlas

SELECT växlar CLASSIC/UNCLASSIC; CLASSIC förvalt. Ny FIRE-kant startar. Åtta kvalificerade familjer, en variant per familj. Ett poäng per avklarad karta. Samma karta och poäng vid död och budgetomstart; ny karta väljs endast vid vinst. Ingen direkt repetition, ingen yttersta nivå. Hålet ligger i fast centrumcell, Bristningen har oförändrad fast position. Hela hålraden och de åtta granncellerna är trädfria. Åtta autentiska emulatorbilder visar att grått nu är begränsat till hålet i lugn renderingsfas.

| Variant | Budget | Kortaste dödsfria väg | Native kartval |
|---|---:|---:|---:|
| T1-F04-V1 | 48 | 8 | 122 |
| T2-F04-V0 | 48 | 11 | 116 |
| T2-F08-V0 | 48 | 12 | 132 |
| T3-F01-V1 | 48 | 16 | 112 |
| T3-F05-V3 | 48 | 16 | 125 |
| T4-F01-V3 | 57 | 19 | 136 |
| T4-F05-V0 | 60 | 20 | 126 |
| T4-F07-V1 | 63 | 21 | 131 |

Modellgrind: 10 624 nåbara stabila tillstånd, 42 496 kanter matchade två oberoende implementerade modellmetoder, inga säkra fällor bortsett från glidbudget. Alla åtta kan lösas säkert från start inom budget. Budgetgrafen visar att för långa omvägar fortfarande kan kräva nytt lokalt försök, enligt skyddad spelregel. 18 432 agentprov och 2 720 periodiska kart/ord-par; fem av de senare vann legitimt via hålet, inget kort ord vann på flera kartor. Exakt 1 048 576 modellerade kartval; inga direkta upprepningar, alla 56 tillåtna par. Registrerad deterministisk period: 57 344 accepterade val. Ingen oförutsägbarhet eller mänsklig balans påstås.

## Native utvecklarprov på levererad SHA

- Stella: exakt 1 000 naturliga vinster och kartbyten i fyra kalla omgångar à 250 på 555 307 bildrutor. Alla åtta kartor och 56 olika övergångspar. Varje vinst gav exakt ett poäng och rätt nästa geometri; ingen direkt repetition eller mogen rasteravvikelse.
- Gopher2600: tolv kartbyten på samma fysiska kontrolltape, 6 213 bildrutor och samtliga beslut/RNG/poäng matchade referenssekvensen. Högst fyra stackbyte och endast väntade F6-BIT-gateways. Det är en delmängd, inte ytterligare tolv av de tusen.
- 50 riktade Stella-fall inkl. 8 kalla snapshots, P2, Bristningen, budgetomstart och sista-glidet-seger/död; två omstarter provades efter intjänat poäng. 49 152 idle/kaos-bildrutor i 16 ytterligare native-fönster över de åtta kartorna gav 0 vinster och inget omotiverat kartbyte. Ett separat, uttryckligt diagnostikprov förladdade 999998 poäng och såg fortsatt naturligt spel och kartval vid 999999; det ingår inte i de 1 000.
- Meny: 1 000 faktiska SELECT-kanter i båda emulatorerna. Samtidigt hållen SELECT/FIRE gav inte oavsiktlig start, ny FIRE startade, fysisk RESET återställde CLASSIC.
- CLASSIC: 15/15 rum och 1 200 codabilder i både Stella och Gopher2600; 14 lösenord. 60/60 riktade Stella-fall och 30/30 i Gopher2600. Alla 9 908 Stella-bildhashar matchar Prototype I exakt. Mogen rasterlängd genomgående 262. På slut-SHA genomfördes även alla 15 tidigare långa CLASSIC idle-prov, sammanlagt 5 400 000 neutrala bildrutor, utan oavsiktlig vinst eller rasterfel.
- UNCLASSIC:s uppmätta konservativa marginal före potentiellt RIOT-underflöde: 418 CPU-cykler huvud-VBLANK, 63 top-prep, 200 overscan. CLASSIC: 266/63/254 CPU-cykler i mätfönstret. Första INTIM=0 kan vara normal nollintervall, inte underflöde. Vid de tolv verkliga poängökningarna var minsta uppmätta overscanmarginal 1 123 cykler, före nytt avdrag för slumploopens konservativa 415-cykelgräns. Det här är mätning och en isolerad loopgräns, inte ett fullständigt formellt WCET-bevis.

## Ljud och avgränsning

I CLASSIC matchar 58 598 TIA-ljudskrivningar referensernas register, värde, ordning och bildruta. Två av 5 191 268 PCM-samplepar avviker från Prototype I vid två FIRE-tystningar; de två kanalernas nollskrivningar kommer 18 färgklockor senare men båda kanalerna tystnar. Den större fasavvikelsen mot frysta Puzzle Rebalance II är i huvudsak ärvd från Prototype I:s titelövergång. Ingen ändrad musik, inget påstående om bitexakt PCM. Video: faktisk Stella-bild och faktisk emulerad tvåkanalig TIA, original PCM separat.

Oberoende VERIFICATION, fysisk hårdvara och mänsklig balansbedömning: NOT_RUN. Nästa rekommenderade steg är ett spoilerfritt provspel på RetroN 77 av variation, svårighetskast och läsbarheten runt hålet; därefter MAIN:s bedömning. Ingen merge, release, full 128-integration eller senare specialistfas.

Se TEKNISK_KÄRNA.md, modellens README, CLASSIC_FINAL.md, respektive logg och SHA256SUMS för spårbarhet.

