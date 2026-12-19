# CLASSIC och TIA-ljud, exakt Prototype II 5112cc17…
 
Prov-ROM: `5112cc17ad0ae8e32cf0eb9a85be9a540ecb7a521b163c966ad459fd3bf20de2`, 16 384 byte NTSC F6. Referensparet: fryst Puzzle Rebalance II och färdig Prototype I enligt `README.md`. Alla native-prov använder samma verkliga kontrollsekvenser som sina referenser. Ingen RAM-deponering i kampanj eller riktade fall.

## Rendering

Stella: 9 908 faktiska kampanj-callbacks, 9 907 mogna ramar vid exakt 262 linjer; första kalla partiella bilden är 37. Samtliga 9 908 bildhashar är identiska mot Prototype I, inklusive spel, coda och övergångar. Mot fryst Rebalance II är endast de redan kända 142 titelframes (SELECT/nya titelmärkningen) och en förstameny-övergångsframe annorlunda. Det finns ingen ny CLASSIC pixelavvikelse i den jämförda kampanjen.

Interimsbyggen användes för att lokalisera tre verkliga raster/visuella avvikelser; deras resultat åberopas inte för slut-ROM. Orsakerna var en extra cykel över en WSYNC-gräns i radöppningen, en sidkorsning vid en relativ gren i bottenramen, och sena PF/GRP-clears på radöppningar. I slutkandidaten behölls den förankrade andra setupens timing, bottom-grenen ligger i samma sida och PF/GRP nollas på den ursprungliga cykeln innan nya radindexhanteringen. De ursprungliga frysta ROM-filerna ändrades inte.

## PCM

Stella: 5 191 266/5 191 268 PCM-samplepar matchar Prototype I. Titeln, menyn, ordinarie avslöjanden, lösenordsvisning och hela codan är exakt matchande. De två avvikelserna i gameplay återfinns i samplepar 646 111 och 1 180 067 (nollindex), där (2114,2114) blir (4095,4095). Motsvarande Gopher-busshändelser i frames 1 233 och 2 252 är faktiskt hållen FIRE: båda kanalernas nollskrivningar AUDV0/1 flyttas +18 färgklockor (ca 5 μs) men värde och ordning är identiska. Kort fasavvikelse är fortfarande en mätbar skillnad; inga slutsatser avseende mänsklig perception eller fysisk maskin. Mot den äldre frysta Rebalance II bör den redan analyserade titelrelaterade PCM-fasförskjutningen inte förväxlas med nya kartor eller ny musik. Själva musik-/notbytesområdet bank0 offset `$0000…$0E66` är byteidentiskt med Prototype I.

## Resultat på samma slut-SHA, full Gopher2600 och riktade prov

- Full CLASSIC: i respektive Stella och Gopher2600 alla 15 rum och 1 200 codabilder; 9 908 callbacks respektive, exakt 262 mogna raster. Ingen skillnad i den verifierade spelstatusen (karaktärspositioner, riktning, mål, rum, lås-, döds-, kontakt-, event-, vinst och budgetfält). Länkad Gopher-kärna såg högst fyra byte stack (`minSP=$FB`) på kampanjtapen och endast förväntade F6-byten via `BIT`.
- Stella 60/60 riktade kallstarter (15 vardera blockerat glid, död/återhämtning, lösenord, uttömd glidbudget) över 36 403 ramar; Gopher2600 30/30 (15 vardera lösenord och budget), 31 751 ramar. Kontrollerad mål-/rumsstatus, skyddade spelvärden och 262 raster efter kallram; se `directed-5112…/DIRECTED.json` och råfält. Inte de separata långa idle-proven.
- 58 598 TIA-ljudskrivningar matchar register, värde, ordning och bildruta mot båda referens-ROM:arna. Mot Prototype I avviker 306 skrivningars exakt tidpunkt, på 61 gameplay-frames inom +3…+18 färgklockor; alla andra lägen matchar fas. Mot Rebalance II avviker 446 frames i fas och 1 905 137 samplepar, nästan uteslutande den ärvda titelfasens eftereffekt. Rå soundtrack-PASS gäller inte bitexakt PCM.
- `classic-timers.json` redovisar observerade första pollvärden, inte fullständig bevisad WCET; `classic-qualification.json` innehåller spelets matchande status, bild- och rumsdata.

Primärprov i `prototype-II-5112cc17…`, kallstarter i `directed-5112cc17…`. Exkludera `preflight/` och `rom-snapshots/` vid publik kandidatpaketering. Reproducera kallfallen med `DIRECTED_GOPHER=1 python classic_directed.py ROM UTDATA` från den hämtade prototypmiljön. Källfilerna för den ändrade testmodulen hör till testbevisning, inte ROM-källan.

Det separata timerprovet återskapade Gopher-kampanjens hela kontroll-/RAM-TSV byteidentiskt. `classic-timers-full.json` parar TIM64T-start och första faktiskt observerade läsning där mätningen har båda. Konservativa minsta observerade marginaler till möjlig RIOT-underflow: **266 cykler** för ordinarie VBLANK, **63 cykler** för top-prep, **254 cykler** för overscan. Top-prep visar INTIM=0 i det reguljära nollintervallet på 552 av 8 835 första läsningar; max 385 cykler sedan TIM64T=7 (7×64−385=63). Därför är inte `INTIM=0` i sig ett fel. Detta gäller uppmätta spår, inte uttömmande framtida värsta-fallstiming.
