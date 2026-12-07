# MELLANRUM – ROM DEVELOPMENT X → MAIN VI
## Global Balanced Solution: S checkpoint / statusöverlämning

Disposition: **BALANCED_INTEGRATION_CHECKPOINT_WITH_LIMITATIONS**. Användaren begär statusrapport till MAIN. Inte slutlig artacceptans, oberoende verification eller release. Två arbetsordrar: 4b02d7861dbc35e966bff38c8248bdeb93b9a640 och 363a83032d46ff6acf4b27a9565bf4deb6293f29. Avgränsning: ingen ändring av PURE-regler, kartor, godkänd U3, två S3, musik B, röd/blå kompass, SELECT-kontrakt eller 15-rumsprogression.

## Identitet och leveranser
- PR77 (draft): https://github.com/Odourman/mellanrum/pull/77 ; branch `romdev/global-balanced-final-integration-x-20261207`.
- Produktcommit `005611f97d281e878cf3c53a9e96689ffb9c5545`, binary publication HEAD `99117d5da42e6d9ea81808bc8f5c3decee73e92f`. ROM SHA256 `808f1f9d8983e311c8d8bb6162bf77999f1c1dc7ca1943d9c2dc370edeb3a326`, blob `92bca3a53f4e68a8fc873adc5f121ecf7e2e5a4b`. NTSC standard F6, 16384 byte. Källprefix `experiments/global_balanced_final_x/rom/`.
- ROM: https://drive.google.com/file/d/1zxyDlQLxwN7IG44pTluyWC3jyltqgUpC/view . Två nya lokala native DASM-byggen och båda faktiskt nedladdade CI-byggen matchar SHA exakt; Drive metadata och faktisk nedladdning matchar. CI https://github.com/Odourman/mellanrum/actions/runs/47938156587 ; artifact 16113950361 ZIP SHA `9d2f6082c0e25eba7c03d61e9fdc77c351217facd63b681090c5732c258e4f23`, CRC PASS. Fresh toolchain V1 SMOKE_PASS. Basarkiv 1626/1626, research 692/692 manifest verifierade. Äldre matematiskt T2-arkiv saknades i tillgängliga filer; MAIN:s tidigare versionslåsta rapport läst, men ingen ny T2-körning på dess faktiska binär ska hävdas.
- Ny full film: https://drive.google.com/file/d/10So_F8V1-kR9cOc6msZLhv4HOdlvxCNJ/view ; SHA `a0b51e8a8a69ab8b1bec2efc88f0e5085f7b0215e6335630f9ae7d4d87fb024a`, 399.133333 s, 320x456, H264, AAC 32 kHz från verklig 31440 Hz TIA PCM; titel, alla 15 rum, coda, återgång till titel och 30 s extra FRI. Extended run 23949 callbacks inkl startup, 23948 perioder på 19912 cykler.
- Verkliga bilder: [F/S jämförelse 1x](https://drive.google.com/file/d/1XHjJ9haDNBVZdRX-EDCGwV4tRnr830ql/view), [alla 15 rum](https://drive.google.com/file/d/1VgaydThj-V4b_igVfYHVNImbzt3WdcYI/view).

## Ändringar och val
Endast bank3 ändrad, 140 bytepositioner, +7 nonFF (4037/3597/4082/3954), ingen ny permanent RAM. D:s 12+4 kron/stam och gap-LUT införda; bredare graderad krona och kortare stam, distinkta fotmasker från faktisk parmask. Barrträden är fortfarande stiliserade; inte ägargodkänd slutform. Tre markerade återkopplingsmasker ändrade, neutral bevarad. U3 och S3 data oförändrade. R:s bank2-palett gav 1230 avvikande PCM-hashar, avvisad; S flyttar den mörka akt III-bakgrunden till befintlig synlig header/forest-rutin, $70 normalt, $00 när shadowOn. Bank0–2 exakt F. Kompassens åtta ordningar, ordningsstreck och fasformer bevarade. Ny separat spegelpartnerfokus, explicit FIRE-piktogram, stenfokusaccent och särskild echo-fotaccent INTE införda. Fotmarkering särskiljer lagligt muterbart stående träd från fast träd via befintlig fotdata; mänsklig begriplighet öppen. Ingen ny lösningshint. Ingen ändring av FRI-seed.

## Tekniska grindar, ny S-SHA
- Bank-aware CFG F: 5448 symboliska PC/anropsstacktillstånd från samtliga resetvektorer, 0 nåbara instruktioner i FF28–FF61; S: 5479 tillstånd, 0 CFG-fel, 27 nåbara nya instruktioner där. Gamla SelectSplitBand-koden borttagen, ingen kvarvarande branch in i nya WideStem. Kompletterad statisk adressanalys F/S 192/195 indexerade läsplatser, 0 utanför modellerade domäner. Bounded analys under angivna index- och bankantaganden, inte universell maskinreachability. 4/4 diagnostiska resetbankprover, ej fysisk reset.
- Inline mode-dispatch ersätter MirrorPrepare JSR; 14 cykler sparas i kampanj, 12 i FRI. Villkorad blåfas-envelope 2666 vs tidigaste observerade timer-zero 2689 = 23 cykler (F 2680/2689 = 9). Decoder-call envelope 2590. Ej global WCET eller disponibel fri cykelbudget. Rutinernas fullständiga liveness, seam-bit7 och c75-övergång på alla nåbara fysiska rasterlägen ännu ej slutbevisade. S:s full cart trace registrerar 291159588 reads (4669088+26651573+1382190+258456737), 13500 decoder-span, 0 otillåtna/avvikande värden; minSP F8, 0 guard writes. PF2R c48/c47 faktiska hist: F9B9 1357312 @144 CC; FF4E 678656 @141; F9E7 678656 @141; FA15 169664 @144. Inga extra scanlines i testad domän.
- Full naturlig Stella normal/worst 15/15 vardera, 22148/35537 kompletta 19912-perioder, 15 kritiska nekade handlingar och 15 misslyckade flygningar med recall, 360/593 modellmatchade ticks, utan SELECT i kampanj. Full Gopher worst 15/15 progression och coda, exit0, 2305/2305 samplade raster262, 81/84 kontrollpunkter matchar inom tillåten offset; tre tidigare FRI/reset room/heading-avvikelser kvarstår. Ingen synkroniserad Gopher PCM-jämförelse. Consoleprov 521 callbacks, rapporterade input/phase/raster errors 0. Coda exakt 720 frames på S-normal/worst.
- Aktiv Stella-matris 183/183 (105/105 vinnande planer +78 recalls), 183794 frames, inga orakelfel. Idle 15/15 x216000 =3240000 frames, 0 passiva vinster och 0 rapporterade guard/input/phase/rasterfel. Modeller: 2589/2589 planer,105 vinnare,40424 ticks/flight-state recalls,18524 edit edges,3169 echo-förändrade recalltillstånd, max8 edits/max11 markörsteg. Native instruktionsmodell, inte 2589 verkliga TIA-körningar.
- Ny full F/S-parad cart-rutt 22149 callbacks med identiska PCM-digests/callbacktider; 21208 bildskillnader i kampanj/vinstläge, 0 bildskillnader title/coda/FRI i denna rutt. Renderingsscratch pfbuf och D3 pendingKey skiljer, inte full RAM-paritet. FRI 8x50000 = 400000 nya callbacks, 8/8 trace-SHA exakt F, fyra kalla testpar identiska; alla giltiga profiler 0 fel. Två initiala p4-prover hade ogiltigt filindex (fri4 finns inte; script/fixture-fel), bevarade och ersatta med p0. AUDIO 2x216000 = 432000 kompletta ljudframes samt ny route 22148; alla 6400 fasvärden, CH0/CH1 i observerad domän och 12 negativa kontroller PASS. Samtliga tre PCM-, ordered-audio- och relative-timing-digests exakt F. Första VSYNC-relativa intervall 19904, därefter 19912; legacy warning/blocked-ljud ej observerade. Tidigare F-resultat räknas inte som nya.
- Forest oracle: 4096 modellerade radmönster (256 rader × maskdomän), 4096 fotkombinationer, 0 modelljoins/occupancyfel. Verklig Stella 10604 sampled frames, 45654044 kontrollerade pixlar, 494564 occluded/exkluderade, 0 fel efter korrigerat markör-occlusion-orakel. 153 observerade kontexter; inte alla teoretiska kontexter i fysisk TIA. Två avvisade orakelversioner bevarade. Compass actual 10604 samples, 8/8 tillstånd, 0 ordnings/ordinalfel, negativa wrong_heading/stale_presence/wrong_order/color_only avvisade. Slutlig separat fyrmarkör- och U3-pixel/occlusion-matris ej avslutad.

## Beslut och nästa grind
Behåll S som bästa nya utvecklingscheckpoint, inte slutgodkänd release. Återstående: FRI-seedorsak före SetColorsSound, fördjupat seam/liveness-/timingbevis, exakt same-cell markör/U3/kontrastgranskning och jämförelsefilm i tre akter; mänsklig art/nybörjarbedömning. Ingen tyst patch av FRI, ingen ny mekanik. Oberoende VERIFICATION/PACHINKO, fysisk Atari/RetroN77 och ägaracceptans NOT_RUN. PR72–76 live oförändrade/draft/unmerged. Ingen merge/tag/release. Slutligt fullständigt evidenspaket ännu inte stängt; bifogat statuspaket är avgränsat och inte full slutleverans.

## G01–G45 uppföljning

| ID | Problem | Aktuell disposition |
|---|---|---|
| G01 | Barrträdens krona liknar kors | PARTIAL – 12+4 taper, actual 15 rum; mänsklig igenkänning öppen |
| G02 | Intilliggande träd sammanväxer | PASS_BOUNDED – gap-LUT, 4096 rad/4096 fot, actual 45,65M pixlar; seam universell öppen |
| G03 | Stam för lång | PASS_BOUNDED – 12+4 i native kernel, rasterprov |
| G04 | Akt III för ljus | PASS_BOUNDED – synlig $70/$00 akt III, PCM lika; ägarbedömning öppen |
| G05 | Ugglan liten | PARTIAL – U3-mask exakt bevarad, ny bakgrund; kontrast/occlusion-slutprov öppet |
| G06 | Ugglans vertikala rörelse | PASS_BOUNDED – flyglogik oförändrad och modell-/ruttreplay; komplett pixelparitet öppen |
| G07 | Markör försvinner mot träd | PARTIAL – nya markörmasker; faktisk same-cell occlusion-slutprov öppet |
| G08 | 4 markörtillstånd otillräckligt | PARTIAL – fyra former i kod, ny separat fyrformsmatris ej avslutad |
| G09 | S3-symboler små | PARTIAL – S3-data bevarade; läsbarhet och mänsklig bedömning öppna |
| G10 | Närvaron otillräcklig visuellt | PARTIAL – $00 vid faktisk shadowOn, negativt utrymme; konstverkan ej accepterad |
| G11 | Kompass otydlig | PASS_BOUNDED – 8/8 actual kompasstest; mänsklig förståelse öppen |
| G12 | Förändringsbara/fasta träd svåra att skilja | PASS_BOUNDED – gap-LUT och faktiska mutabla fotmasker; human affordance öppen |
| G13 | Spegelrelation inte intuitiv | PARTIAL – faktisk spegeländring bevarad; ingen separat partneraccent |
| G14 | Oklar legal FIRE före handling | PARTIAL – muterbar fot före FIRE; ingen lokal explicit FIRE-affordance |
| G15 | Stenens launch/recall oklart | PARTIAL – befintlig fas/sten, ingen ny fokus-/FIRE-symbol |
| G16 | Plan/flyg otydligt | PASS_BOUNDED – oförändrade röd/blå fasformer, 10604 samples |
| G17 | Närvarons påverkan ej begriplig | PARTIAL – kompassordning och shadowOn; förståelse ej blindtestad |
| G18 | Återväxt upplevs slumpmässig | PARTIAL – faktisk echo/recall verifierad, separat echo-accent ej införd |
| G19 | Faktisk svårighetsgrad okänd | INCONCLUSIVE – modellsvårighet verifierad, human svårighet okänd |
| G20 | Misslyckad flygning tar tid | PASS_BOUNDED – 15/15 recall utan SELECT; ingen clockändring |
| G21 | Tidiga rum pedagogiskt otydliga | PARTIAL – ordlös kompass/fot och naturlig kampanj; blindtest ej kört |
| G22 | Skogens identitet för svag | PARTIAL – förbättrade proportioner och separation; stiliserad form kvar |
| G23 | Tre akter saknar helhet | PARTIAL – tre akter i ny film, mörkare III; konstacceptans öppen |
| G24 | Närvaron ej tillräckligt obehaglig | PARTIAL – svart transient vid shadowOn; upplevelse ej humanbedömd |
| G25 | Slutsekvensens verkan | PASS_BOUNDED – coda 720 frames och oförändrad bild mot F, effekt öppen |
| G26 | FRI SKOG:s kvalitet | PASS_BOUNDED – extra 30s FRI, 8x50000 exact F; cross-core seed kvar |
| G27 | Ljudbalans och musik B | PASS_BOUNDED – bank0–2 exakt F, 22149 PCM-par; 432000 nya ljudframes och 12 negativa kontroller |
| G28 | Presence ljud/bild samverkar | PARTIAL – ljudparitet och shadowOn-koppling; human effekt öppen |
| G29 | Äldre ljudhändelser saknar slutbevis | NOT_RUN – separat ny legacy CH1 warning/blocked-ljuddomän ej full |
| G30 | Stella/Gopher ljudjämförelse saknas | NOT_RUN – synkron Gopher PCM |
| G31 | Endast nio villkorade VBLANK-cykler | PASS_BOUNDED – villkorad 2666/2689 = 23, sparar14 cykler |
| G32 | Global worst-case ej bevisad | INCONCLUSIVE – ej universell WCET, c75 och seam vidare kontroll |
| G33 | Bankutrymme hårt | PASS_BOUNDED – 16KiB, +7 nonFF bank3; ingen ny permanent RAM |
| G34 | T2 återanvänd kod kan vara live | PASS_BOUNDED – bank-aware CFG och gamla branch borttagen; indexantaganden |
| G35 | FRI-seed/emulatoravvikelse | INCONCLUSIVE – 3 post-coda checkpoints avviker, ingen seedpatch |
| G36 | T2 RAM-liveness oklar | PARTIAL – S ej T2-header, D3 scratch skiljer; universell liveness ej styrkt |
| G37 | Raster/bank/stack/memory behöver kvalificeras | PASS_BOUNDED – 4 reset, cart/minSP/guards/raster; full liveness och seam öppna |
| G38 | Välj slutkandidat | PASS_BOUNDED – S vald och byggd två gånger/CI, PR77 |
| G39 | Gopher full ny grafik | PASS_BOUNDED – Gopher 15/15, 2305 raster; 3 FRI-avvikelser |
| G40 | Regression på exakt slut-ROM | PASS_BOUNDED – full kampanj, idle, aktiv/model/PCM, audio/FRI; återstående art/timing/seed-grindar öppna |
| G41 | Oberoende VERIFICATION | NOT_RUN – oberoende VERIFICATION |
| G42 | Oberoende PACHINKO | NOT_RUN – oberoende PACHINKO |
| G43 | Mänskligt nybörjartest | NOT_RUN – blind nybörjartest |
| G44 | Fysisk Atari och RetroN77 | NOT_RUN – fysisk hårdvara |
| G45 | Slutlig konstnärlig acceptans | NOT_RUN – konstnärlig ägaracceptans |

## Statuspaketets gräns
Statuspaketet innehåller den exakta ROM:en, native source/build, CI, huvudloggar, jämförbara bilder, testkörningarnas summary/orakel/inputs och analyskällor. Komplett råloggarkiv med alla stora trace-/write-filer, råvideoframes, PCM och alla avvisade alternativ är ännu inte slutpackat/publicerat. Filmen publiceras separat. Detta är inte ett påstående om full F5-arkivslutning.


## Publicerat statuspaket
[Drive status ZIP](https://drive.google.com/file/d/1IWAowzLWYhZrQ6S_U3pw6IxIGYLV1Ywb/view), 2487264 bytes, SHA256 `a0eb35496f2eab9e3987298dec8c5ea62dfe45c149b1a8b1d8193a78acb8973a`, 542 lokalt verifierade manifestposter, CRC PASS. Inte komplett slutarkiv.
