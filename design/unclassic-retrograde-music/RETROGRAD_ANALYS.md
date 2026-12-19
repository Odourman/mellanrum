# MELLANRUM — Retrograd musik för UNCLASSIC
**SOURCE_ONLY / statisk väg och kvalificeringsplan / ingen ny ROM**

## Rekommendation

Prova **omvänd läsadress till de befintliga tonparen** först. Båda TIA-kanalerna får samma inverterade stegindex medan musikens globala klocka fortsätter gå framåt. Uppskattning: **47 nya kodbyte i bank 0, 0 nya tondata, 0 ny RAM, 0 extra stackbyte eller bankbyten**. CLASSIC:s motsvarande instruktionstider kan bevaras på papperet. Det är en adress- och cykelplan, inte testad 6507-kod.

Om den nya dispatchen inte klarar den nativa grinden, välj **64-byte reservtabellen**: duplicera endast ordningen på redan existerande tonpar, inte tondata, volymdata, pauser, klocka eller spelkod. Med byteidentiska opkoder medför den inga nya körda cykler ens vid FIRE. Den kan dela bank 0 med expertatlasen utan att dess föreslagna 1 024 databyte växer.

## Vad musiken faktiskt är i fryst Prototype II

Basen är källcommit 724e7eac5a38e02dc34312fffcb7fe87ba797116, ROM 5112cc17ad0ae8e32cf0eb9a85be9a540ecb7a521b163c966ad459fd3bf20de2, 16 384 byte NTSC F6. Utgå från [leveransen i Issue #87](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7872318757), inte från en gammal titelinspelning.

- Spelmusiken i bank 0 kommer från NewScore vid fysisk FIRE släppt. musicPage ($B8) går 0–63; läsaren använder de fem lägsta bitarna. musicRem ($BA) normaliserar 0→50 och väljer två lika halvor: 50–26 och 25–1. Den verkliga perioden i en och samma spelfras är **64 × 25 = 1 600 musikbildrutor**; den gemensamma sidräknaren har 3 200 per fullt varv eftersom den också används i äldre ljudvägar. En musikbildruta betyder att musikuret faktiskt tickar, inte att väggklockan fortsätter vid FIRE-paus.
- ScoreLo/ScoreHi[15] läser **RoomScore10** ($FB80–$FBBF), samma autentiska partitur som CLASSIC:s rum 11 (0-nollbaserat index 10). Detsamma är det befintliga UNCLASSIC-underlaget oavsett kartvariant. Föreslagen ändring skapar inte en ny mappning från expertens 128 kartor till de 15 originalfraserna.
- Varje byte är ett tonpar-ID, inte vågformsdata. ScorePair0/1 slår upp ett tonindex var och ScoreC/F/V ger TIA-kontroll, frekvens och volym. Retrograd innebär att **hela tonparet** läses i omvänd ordning på båda kanalerna. En ton som är identisk över flera steg blir en lika lång sammanhängande ton i motsatt ordning. Ch1 har nio bokstavligt tysta steg, 225 musikbildrutor. Ch0 har inga tysta steg i just denna partiturloop. Ingen baklängesvågform.
- Gemensam titel, CLASSIC-menyer och dess coda är egna ljudvägar. Den exklusiva 32-bilders UNCLASSIC-poängpanelen (titel 8) har prototypens korta **äldre enkanaliga basbädd** plus eventuell ordinär cue, inte samma tvåkanaliga spelfras. Låt den övergången vara oförändrad i första native-grinden. Om MAIN vill räkna även poängpanelens enda musikkanal som retrograd kan BassC/F/V[63−musicPage] provas i en separat titel-8-väg med bibehållna 50-tickssegment och volymenvelopper. CueNormal måste fortsatt få den vanliga sidräknaren. Gemensam titel och coda får aldrig påverkas. Ingen ny paus, ingångsreset eller tempoändring under poängpanelen föreslås.

## Metod A — samma data, omvänd läsriktning

Ordinarie steg i = 2 × (musicPage & 31) + (musicRem < 26) använder redan lika långa steg. Läs samma tabell med i XOR $3F i UNCLASSIC efter att båda delarna räknats fram. Att bara vända sidräknaren missar halvorna. Att spela de två TIA-kanalerna med separata räknare skapar risk för fasdrift, särskilt vid P2 och FIRE. Behåll fungerande global klocka och delad stegbit.

**Förväntad statisk placering.** Bank 0 $F624–$F63E (27 byte) för separat spelroute, fysisk FIRE-gren och oförändrad partiturpekare. $F6E0–$F6F3 (20 byte) för indexaritmetik. Båda kontrollerat $00-utfyllnad i exakt ROM och **utanför expertatlasens** $F640–$F6DF. Kart-ID och poängband ligger inte i ljudväljaren: framtida expertloadern måste behålla det logiska profilindexet map=15 för UNCLASSIC, medan sju bitars atlas-ID ligger separat. $BD/$BE återanvänds som redan existerande partiturpekare och Y fortsätter vara 0–63. A/X/Y och flaggor får sitt gamla kontrakt när den delade tonparsläsaren tar över. SFX, cache, RAM-länkplan och F6-hotspots ändras inte.

**Cykelplan med separata ankare.** Utgångspunkt BeatReady vid $F00B efter samma timer-normalisering. Använd tidig BEQ för PLAY och skilda hopprörar för Coda och Legacy, men låt Legacy ladda musicPage vid sitt gamla semantiska inträde. Grenarna måste ligga i samma sida. Förslagets 19-bytes huvuddispatch behöver en byte mer än ursprungets 18. Ta tillbaka den genom att ersätta det lagliga JMP ClockNext vid Coda-slutet med en tagen BNE ClockNext inom samma sida: DEC-vägen kommer redan med Z=0, och INC-vägen använder händelseindex 1–68, aldrig wrap till noll (68 händelser och 1 200 codabilder lästa från original-ROM:en). Därmed ligger första dataadressen BassC kvar på $F0F0, och åtkomstfasen för tabellerna efter den får inte flytta. Ingen timingmarginal från denna teori får bokas som verifierad förrän native-grinden körts.

| Väg, från BeatReady | Ursprung | Föreslagen |
|---|---:|---:|
| CLASSIC PLAY till NewScore | 19 cykler | 19 cykler |
| Legacy (delade skärmar) till första bassats | 17 | 17 |
| Coda till CodaAudio | 13 | 13 |
| UNCLASSIC släppt FIRE till första tonparsläsningen | 59/60 | 59/60 |
| UNCLASSIC hållen fysisk FIRE till delad pausväg | referens | +1 cykel |

Kompensation i den sista retro-indexvägen är medveten: 25-ticksgrenarnas asymmetri behålls och en absolut adresseringsform lägger tillbaka en cykel. Hållen PLAY-FIRE gör samma två nollskrivningar, samma steg/ljudtimerhantering och samma återupptagning; den statiska beräkningen för metod A har **+1 CPU-cykel endast i den nya UNCLASSIC-mutevägen**, inte i CLASSIC. Om MAIN även vill ha exakt samma absoluta UNCLASSIC-muteögonblick som före ändringen rekommenderas metod B eller separat kvalificerad fasutjämning. HELD modal kör sin separata ModalSilentReturn i bank 1; den modifieras inte.

## Metod B — reverserad ID-ordning, ingen duplicerad tontabell

Behåll alla opkoder, timer, klocka och prioriteringar identiska. Lägg RoomScore10-posternas 64 tonpar-ID i omvänd ordning i bank 0 på $F6C0–$F6FF och ändra bara UNCLASSIC-paret ScoreLo[15] ($FD96) och ScoreHi[15] ($FDA6) att peka dit. CLASSIC:s originalpekare vid index 10 ändras inte. Y=0–63 håller sig inom den nya sidans gräns precis som det gamla $FB80: ingen extracykel. För samspelet med expertatlasen flyttas en av dess fem 32-byte-radkolumner i första bandet till verifierad utfyllnad $F8E0–$F8FF; de övriga fyra blir $F640–$F6BF. Detta är en föreslagen alternativ atlaslayout, inte genomförd. Tabellen SHA-256 33a020db28856061b65c7e9403de3eecda27f9465e810c37804cfc3b87b83832, som 64 oförpackade ID-byte. Den finns analytiskt verifierad men **ingen binär patch har skapats**.

## Ljudprioritet, PCM och vad som faktiskt prövats

ScoreEvent, BreathTry och ProfileMode/V/C/F styr Andra Närvaron. effectTimer, eventFlags, presencePhase och frame är presentationsklockor, inte det retrograda musiksteget. Låt dödsljud, vanliga cues, P2-överlagring och eventuell bassduck fortsätta i framåtriktad tid och med samma prioritering. Det är tonerna *under* eventet som byts. Vid ren ljudjämförelse får P2 och ljudeffekter inte räknas som toner som ska vändas. Om en störning maskerar en ton fortsätter klockan enligt originalet.

Värdanalys på **exakt fryst ROM och DASM-symboler**: samtliga 16 partiturpekare lästes ur bilden, 64 par och båda kanalernas egenskaper normaliserades, två hela loopvarv (3 200 musikbildrutor) stämde mot en oberoende baklängesreferens, med 22 400 kontroller över lagliga timergränser och olika FIRE-håll. Varje kanals segmentlängd, tysta steg och kontroll-/frekvens-/volymvärde reverserades exakt i modellen. Kodkärnan ritades inte om, assembler kördes inte, och resultatet är inte en inspelning eller ett native PASS.

Prototype II:s gamla CLASSIC-observation mot Prototype I var 58 598 ordnade TIA-ljudskrivningar med samma register/värde, 306 fasförskjutna skrivningar på 61 gameplaybilder (+3…18 färgklockor), och två av 5 191 268 PCM-samplepar avvek vid FIRE-tystning. Den här åtgärden ska **inte försöka rätta eller förvärra** den ärvda avvikelsen. Rätt regressionsbas är exakt Prototype II: vid samma indata ska den nya CLASSIC-bussen matcha **absoluta** färgklockor, inte bara registerordning. Förväntad ny UNCLASSIC-PCM kan inte jämföras bitidentiskt med originalmelodin, men den kan jämföras mot uppmätta, förutsagda registersteg.

## Native-grind, först efter separat auktorisation

1. Tre rena källartefakter att skilja: fryst Prototype II, isolerad musikprototyp och först senare gemensam expertatlasvariant. Välj metod A först; bygg två hashidentiska NTSC F6-ROM:ar med gemensamma godkända toolchainen och faktisk SMOKE_PASS. Kontrollera adresser, relativa grenar och sidkorsning. Ingen annan kod får glida över F6-hotspots. Ingen ny RAM, trigger eller scanline.
2. **CLASSIC**: samma fulla 15-rumsyta, titel, meny, lösenord, coda, alla TIA-audioregister med absolut bild/scanline/klocka mot exakt fryst ROM i Stella/Gopher2600; verifiera PCM parvis sedan. Bevara fryst P2-, FIRE-, ljud- och bildbeteende. Avbryt om metoden introducerar CLASSIC-fasdelta; prova B i separat native-kandidat.
3. **UNCLASSIC**: börja naturligt vid olika globala faser. Spela in minst två fulla 1 600-tickloopar utan ljudstörning och matcha NOTMODELL.json per kanal/räkneskifte. Prova steg 0/1, 62/63, 63→0, musicRem 0/26/25/1, minst en lång paus över flera taktgränser, lås/budgetkollaps/död/RESET, vinster/poängpanel, samt samtidig P2 och FIRE. Jämför P2-/death-/cue-register mot referens med avsedd underliggande basskillnad separerad. Bekräfta oförändrat antal scanlines (262), timer, stack och portalväg i båda emulatorerna; verklig NTSC/RetroN testas separat.
4. Tillåt inte expertintegration förrän den separata åttakartorsgrindens loader/cache/renderarfas och musikgrinden tillsammans passerat, inklusive score-lägets eventuella extra RNG-arbete. Ingen merge, release, officiell musikalisk acceptans eller ny ROM ingår i denna leverans.
