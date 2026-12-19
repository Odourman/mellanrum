"""Build the final Swedish handoff from closed native qualification, never from expected results."""
from pathlib import Path
import sys,json
w,p=map(Path,sys.argv[1:]); j=lambda k:json.loads((w/'evidence'/k).read_text());q=j('final-index.json');s=j('resources.json')
S=(w/'SOURCE_COMMIT.txt').read_text().strip();sha=q['rom']
assert q['classic_idle']==5400000 and q['uc_idle']==360000 and q['panel_switches']==1000 and sum(x['back'] for x in q['repeats'])==1000
assert sum(x['frames'] for x in q['chaos'])>=100000 and q['periodic']['patterns']==340
fmt=lambda i:f'{i:,}'.replace(',',' ')
r='\n'.join(f"| {b['bank']} | {b['old']['emitted']} | {b['emitted']} | {b['old']['explicit_padding']} → {b['explicit_padding']} | {b['changed']} | {b['old_branch_page_crosses']} → {b['branch_page_crosses']} |" for b in s['banks'])
tim=[]
for lane,vals in q['timing'].items():
 for a,z in vals.items():
  tim.append(f"| {lane} | ${a.upper()} | {z['samples']} | {z['min_intim_ticks']} | {z['elapsed_cycles_to_first_poll_max']} |")
t='\n'.join(tim)
(p/'SLUTRAPPORT.md').write_text(f'''# MELLANRUM: UNCLASSIC — Native Technical Prototype I

**BUILD_PASS / DEVELOPER_EMULATOR_PASS i redovisad domän / BITEXAK PCM AVVIKER / FULL INTEGRATION HOLD.** Prototyp I är ett separat spelbart testbygge, inte nytt canon-beslut.
 
Källcommit: `{S}`, gren `romdev-xiii/unclassic-prototype-i`. NTSC F6, exakt 16 384 byte. ROM SHA-256 `{sha}`. Fryst Puzzle Rebalance II (källcommit 1e6fadc0a379f5c2f52b0c08e6b1d1b5d5ed9e81, ROM d9f851101a209e43ee71cb5c898920d5eca860219b013eed75a95f787077c925) återbyggdes byteidentiskt före arbetet. Fryst FRI SKOG och designcommit 1955d8a930eb01b1faf3d063db00eb0b555e3bb5 är inte ändrade. Design-ZIP SHA 812d25514360946ad9d58935b70aa130c90aae9f1c414a9ace4e8d7fa5f33e18 och 45/45 designmanifest kontrollerades. Två rena DASM-byggen matchar. Faktisk SMOKE_PASS med godkänt gemensamt paket och dess X11-hjälpskript. Qualificering: Stella-baserad observer SHA 82a500026eb13e0c8e5df989b7aaf4b3d252a9b0ccb1bb4b587aa597488d9f9c, och Gopher2600 upstream 1b07252776ad92011bfcc3cb7a3fae524f5e1133 med read-only värdobservatörer och äkta input.
 
### Spela
 
1. Kallstart visar CLASSIC. Fysisk SELECT växlar namn med tryckkant; håll inte in för att upprepa. Samtidig SELECT/FIRE växlar utan start. Släpp FIRE, tryck sedan FIRE för att starta.
2. CLASSIC visar kampanjens vanliga meny och accepterar dess gamla lösenord. UNCLASSIC tar dig direkt till T3-F06-V0: uggla 30, P1 34/N, hål 27 och Bristning 11. Svårighetsreglagen väljer inte spelläge; alla fyra kombinationer provade i Gopher. RESET går till titel och väntar på neutrala SELECT/FIRE.
3. UNCLASSIC använder kampanjens rörelse, 48 glid, platsbunden Bristning, P1-blockering/avledning och icke-låsande P2. Vinst ger en poäng och den sexsiffriga räknaren visas mellan rummen. I det nya provrummets hålrad använder trädet närmast till höger samma grå färg som hålets kant med den ärvda sten-radkärnan. Trädet är fortfarande logiskt ett träd och silhuetterna är skilda. För hela atlasen ska färgseparationen vid den kombinationen kvalificeras innan integration; ingen CLASSIC-bild påverkas. Sedan kommer **samma fasta rum** igen. Vanlig död behåller kvarvarande budget och poäng; kollaps återställer full budget lokalt utan poängförlust. Ny omgång nollställer; 999 999 mättas men spelet fortsätter. Ingen full generator är ansluten.
 
### Verkliga prov på exakt SHA
 
- Stella + Gopher2600: full **CLASSIC 15/15 och hela codan/returtiteln**, 9 908 bilder inklusive partiell kallstart; övriga 262 rader. 60 naturliga CLASSIC-fall (15 starter, 14 via lösenord, samt 15 vardera blockerade, dödliga och lokala budgetfall) samt samma 15 starter och 15 budgetfall återspelade och kontrollerade i Gopher enligt bilagda råprotokoll. Samtliga 5 400 000 obrutna CLASSIC-idlebilder (360 000 per rum) med register-/RAM-invarianter och utan idle-vinst.
- UNCLASSIC: naturlig Stella och Gopher-körning av både avsedda och ogynnsamma inputsekvenser, rörelse, trädkollision, P1, Bristning, P2, lokal återladdning och seger. **360 000 obrutna** idle efter riktig start. **{fmt(sum(x['frames'] for x in q['chaos']))}** varierade native bilder, **340** korta periodiska ord (**{fmt(q['periodic']['frames'])}** bilder), **1 000** SELECT-växlingar och **1 000** naturliga vinster med återgång till rummet (4 kalla serier à 250 på identisk ROM, ingen RAM-injektion). Efter intjänad poäng genomfördes även {q['repeated_reset_native']['deaths']} dödar och {q['repeated_reset_native']['collapses']} budgetkollapser i ett naturligt riktat prov. Slutpoängen var kvar på 1 (se controllerband och rå RAM). Kontrollsekvenser för hållen samt samtidig SELECT/FIRE/RESET. Videon är en verklig 3 079-bilders Stella-replay med emulerat TIA-stereoljud. Gränsvärden för BCD provades även genom uttryckligt märkta direktdepositioner i ett separat Stella-test, aldrig räknat som naturliga vinster.
- Stack som mest 4 byte i observerade Gopher-fönster för kampanj, riktade UNCLASSIC-fall och panel. Bankbyten var enbart lästa F6-hotspots via BIT och testobserverade gates. 128 byte RIOT-RAM, ingen extra minnes- eller mapperfunktion. Rastret är uppmätt 262 bilder i testdomänen, inte fysikcertifierat. Långtestets fast-native fångar raster, callback, PCM-provantal och RAM, men har ingen aktiv bussmätning av stack i idle.
 
### CLASSIC: vad matchar och vad som faktiskt avviker
 
- Identiska controllerband i jämförelsen. Alla **{fmt(q['classic_frame_regression']['frames']-len(q['classic_frame_regression']['pixel_mismatch_frames']))}** matchande bildhashar är faktiska. Titelramar skiljer där den beställda etiketten visas. En callback där RAM redan säger meny (bild 8) har fortfarande föregående titelbild i båda ROM-versionerna; därför skiljer etiketten även där. Alla spelrutor, gemensamma menyer när de väl renderats och codans 1 200 bilder matchar på detta identiska band. Den historiska avvikande coda-övergångsbilden vid annan jämförelse/ingångstid har inte antagits löst. RAM-diff utanför titel begränsad till relokerade rasterpekare och stackreturadresser (F2, FE, E3, DF, FC).
- **{fmt(q['audio_register_regression']['ordered_identical_writes'])}** observerade CLASSIC TIA-ljudskrivningar matchar register, värde, ordning och bildruta. Absolut fas varierar (se exakta färgklockor per läge i final-index.json). PCM är **inte byteidentisk**: {fmt(q['pcm']['different_pairs'])} av {fmt(q['pcm']['sample_pairs'])} stereopar skiljer. Bytet ändrar inte den spelade register-/notsekvensen, men den tidigare ljudstarten på titel och små offsets på vissa spelbilder kan ändra oscillatorfasen genom den naturliga uppspelningen. Detta är inte utsagt som identisk akustisk signal eller som ett lyssningsgodkännande. Avlyssna på användarens hårdvara före eventuellt godkännande.
 
### ROM per bank (faktiska listingbytes)
 
| Bank | Fryst emitted | Prototyp emitted | Explicit padding gammal → ny | Ändrade fysiska byte | Relativa page crossings gammal → ny |
|---:|---:|---:|---:|---:|---:|
{r}
 
Alla banker är 4096 B fysiskt. Org-fill/padding är inte automatiskt återtagbart utrymme. 576 bytes atlas (448 + 128) ligger **verkligen i den assemblerade** bank 2 från $FD41 till och med $FF80 och är verifierad byte för byte. Den är en placeringsvittne, **ingen runtime-generator**. Det fasta rummet använder en enda ny kartpost och pixeltabell. Bank 3 använder tidigare tomma radindex 90–95 för samma karta och flyttar blankreferensen till 112; befintlig CLASSIC-kärna och referensbanor bevarade. Inga nya kostnader i aktiva synliga klassiska bilder utifrån motproven, men spel-/layoutpatchen har nya branch-adresser och är inte cycle-identisk. Slot 15 får inte peka utanför förlängda tabeller; old/new liveness, PF-höga/låga adresser och F6-hotspots dokumenterade i resources.json.
 
### RAM-karta i den byggda prototypen
 
| Intervall | Faktisk ägare och livstid |
|---|---|
| $80–$BC | Ursprungliga positions-, fas-, budget-, musikklocke- och styrfält. Slot/map 15 avser endast prototypkartan. I poängläget används samma winView som separat nedräkning. |
| $BD–$F5 | Befintlig render-/text-/ljudscratch med separat mask- och frihusägarskap. Sexsiffrig packning i poängläge använder $9B–$A0 och fem poster per TextL1, TextL2, TextR1 och TextR2. Dessa är döda utanför designad skärmfas eller skrivs om av sin normala ägare. |
| $F6–$F8 | Fast trebyte packed BCD-poäng, endast UNCLASSIC. Bank 0 ställer decimalflaggan bara inom engångsinkrementet; CLD före musik/retur. Tal över 999 999 begränsas till tre $99. |
| $F9–$FA | SELECT-latch och valt titelläge. RESET neutraliserar och lämnar CLASSIC förvalt. |
| $FB samt stack från $FC–$FF i mätt domän | $FB förblir vakt. Gopher observerade inga push under $FC i de prototypbundna instrumenterade controllerförloppen. Ingen universell stackgräns eller skrivlicens följer av detta. |

Den fulla designens 14 persistenta byte är **inte behövda eller implementerade samtidigt** i ett-rumsprototypen. Återtagandet av full karta/rums-RNG får inte antas disponibelt i samma RAM. Fem faktiskt nya persistenta byte har levnadsbevis i de körda nativebanorna; återstående nio och den föreslagna alternativa radkärnan är nästa grind. Råa UNCLASSIC-spår visar två eller tre olika värden per adress i den föreslagna framtida $DF–$EC-regionen, därför är den bevisligen inte ledig inom den nuvarande prototypens renderer. Full-lägets alternativa RAM-besittning kräver en annan fast raddispatch. Detta är en dokumenterad avgränsning, inte en obehörig RAM- eller timingdispens.
 
### Uppmäta tider, inte statisk WCET
 
Gopher loggar 6507-instruktionsgränser, TIA färgklocka, TIM64T och första INTIM-läsningen vid varje vänteloop i en bild. Maximal uppmätt förfluten tid är från senaste TIM64T-skrivningen till första läsning där en giltig föregående skrivning fångas. 0 i den kolumnen betyder att vänteloopen återanvänder ett tidigare timerfönster utan ny matchad start i mätintervallet, inte att vägen förbrukar noll cykler. Observerad minsta INTIM-tick gäller just den PC:n; det är en observerad marginal, inte en universell nedre gräns. Timerns delare är 64 CPU-cykler per normal tick; en observerad tick innebär inte att hela 64 cykler återstår. En visuellt robust prototyp behåller alla WSYNC/timers i de provade domänerna.
 
| Spår | INTIM-PC | Förstapoll per ram | Minsta timertick | Max uppmätta förlopp, CPU-cykler |
|---|---|---:|---:|---:|
{t}
 
### Nästa grind och begränsningar
 
**Rekommendation:** gör en separat, mätbar utvidgning av fast karta till en liten handfull atlasvarianter före 128. Följ minne/radlast och score-liveness genom varje växling, omstart, P2, titel/meny och TRÅ. Reservera ingen ytterligare RAM eller F6-väg före klart authoriserat scope. Kvantifiera och lyssna på ljudfasavvikelse, testa riktiga reglage och RetroN 77. Prototypen visar 1 rum, inte oändlig generator eller native kvalificering av de 128 kartorna. PACHINKO-inspirerade stressprov är utvecklarens. Oberoende VERIFICATION, PACHINKO och fysisk hårdvarukvalificering **NOT_RUN**. Inget merge/release/promotion.
'''.replace('\n \n','\n\n').replace('Qualificering','Kvalificering').replace('trevliga men även ogynnsamma','både avsedda och ogynnsamma').replace('är en placeringsvittne','är ett placeringsvittne').replace('timermarginal i en fotnot','timermarginal i detta spår').replace('titel/meny och TRÅ','titel och meny').replace('authoriserat','auktoriserat'),encoding='utf-8')
(p/'BANKAR.sha256').write_text(''.join(f'{v}  F6_BANK_{i}.bin\n' for i,v in enumerate(q['bank_hashes'])))
