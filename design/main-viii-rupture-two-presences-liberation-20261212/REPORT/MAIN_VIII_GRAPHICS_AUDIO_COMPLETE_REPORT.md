# MELLANRUM: SKOGEN SOM LYSSNAR
## THE RUPTURE, THE TWO PRESENCES & THE LIBERATION
### GRAPHICS/AUDIO → MAIN VIII • Fullständig konstnärlig och teknisk källleverans, 2026-12-12

**Status: GRAPHICS_AUDIO_SOURCE_ONLY_COMPLETE / ARTISTIC_RECOMMENDATION / PHYSICAL_TIA_FEASIBILITY_NOT_RUN / ART_ACCEPTANCE_PENDING / REVISED_10B_LOGIC_ORACLE_PENDING / CONTROL_FROZEN / NO_IMPLEMENTATION / NO_CUTOVER / NO_RELEASE.**

## 1. Källauktoritet, versionslås och avgränsning

- MAIN VIII art order (exact 432693b6347c1abf7071ecd7d5672f6b7c2056d9): https://github.com/Odourman/mellanrum/blob/432693b6347c1abf7071ecd7d5672f6b7c2056d9/docs/MAIN_VIII_GRAPHICS_AUDIO_RUPTURE_LIBERATION_ORDER_2026-12-12.md
- Design original 5784c8cba333ee608cbc628ad7a663652ab06b7e, Drive archive SHA-256 0c145fb6b5fdee43888a54173dbd1c18bca463259cb12b63c3334f57e98393db: https://drive.google.com/file/d/1IBLlUvmQaa5TLcOKqEXh4G8Ytu9tM9aD/view
- Independent audit 9d7f1ce7818dd6e94b2f99a648993d00483c10e7, ZIP SHA-256 4c129bc96e41dabe24932707b290ddcb3ff6f26313cec657b0447f6a886540af: https://drive.google.com/file/d/1LXZVNhamYoQmOlGTzUicujwxuuF9lTJq/view
- MAIN VIII audit intake f84a16aa21d17ba61b2f2ecee2d2412842f8495e: https://github.com/Odourman/mellanrum/blob/f84a16aa21d17ba61b2f2ecee2d2412842f8495e/docs/MAIN_VIII_RUPTURE_INDEPENDENT_AUDIT_INTAKE_2026-12-12.md
- Protected CONTROL ROM SHA-256 8ebcb2aa371376005ae277d29b56146fcbd76650edffb6f2a6917bde1621f908 / 16384 byte; exact publication 50147965f6fa5a07d1f0f893cad9440922278f21; source checkpoint 9181e4e1387e90d9a8c53fcc2f7d9c7c599b81ce; source ZIP SHA-256 7310eb6cecdcf0a5ac3c2c2937d768a91c39ef9cbc0f5a2ea135b3d8af26a8ac
- Original Music B pitch/composition: https://github.com/Odourman/mellanrum/blob/2c04b6f997c8c2a597d5a73fc7ef62108a4a6c23/experiments/harmonic_forest_music_phase_fix/composition.json ; measured table https://github.com/Odourman/mellanrum/blob/792e3b16ed47d6a44ded4c1762afe6413f5d5c20/experiments/tonal_drone_audio_lab_i/pitch/pitch_table.csv
- Atari TIA hardware, playfield bit order and sprite/missile/ball color priority: https://www.atariage.com/2600/programming/2600_101/docs/stella.html
- Historical art research: https://www.modernamuseet.se/sv/stockholm/utstallningar/max-ernst/collage-frottage-grattage/ ; https://www.moma.org/collection/terms/dada/chance-creations-collage-photomontage-and-assemblage ; https://www.moma.org/collection/terms/surrealism


Både design- och auditarkiven har laddats ned och deras SHA256 kontrollerats lokalt. CONTROL-binära originalet har kontrollerats till exakt16 384B och SHA256 `8ebcb2aa371376005ae277d29b56146fcbd76650edffb6f2a6917bde1621f908`. Ursprungliga `work/art_g.json`, `sprites_g.inc`, `music_b.inc` och `bank3.inc` är källkopierade och orörda. Denna specialist har **inte** kört assembler, Stella, Gopher, native CI, ROM-ändring eller nya hardware-tester. Modellerna använder syntetiska RGB-värden och ungefärlig vågform. De utgör INTE faktisk emulatorgrafik eller verkliga TIA-ljud.

Källprioriteten: användarens nya beslut förfar 10B till cell34; den äldre designens `29` ligger **oförändrad** i ingångsarkivet, och visualiseringen applicerar en explicit, egen delta. De äldre matematiktotalerna (11733 tillstånd /46932 kanter) gäller fortfarande **gamla cell29** och är INTE omräknade här. Den oberoende granskningen rekommenderade 10B34 och MAIN VIII:s särskilda order godkände att designa för den; ett nytt fullständigt logikorakel måste tillkomma före implementation. Kartor, alla 14 bankoder, U3, Music B och synlig P1 har samma låsta original i paketet.

FRI SKOG ska inte längre ha någon obligatorisk resursreserv före kampanjens fullbordan; detta betyder inte att några RAM/ROM-byte fysiskt har frigjorts. FRI utvecklas inte och tas inte bort här.

## 2. Den konstnärliga helheten

Skogen är inte en monsterarena. Den är en plats där orsak och upplevelse glider isär. Spelaren rör ugglan genom indirekta konsekvenser, den synliga svarta Närvaron behåller sin oväntat konstruktiva regel och den osynliga Närvaron kan förskjuta det synliga utan att införa ännu en fiende. Bristningen blir en stillastående öppen spricka i ett grafiskt sammanhang snarare än ett objekt med kropp. Ugglans upplösning behandlas som ett tillfälligt avbrott i dess existens, inte ett våldsamt straff. Befrielsen måste kunna tolkas både som hopp och som att skogen fortsätter att leva utan ugglan.

Historiska referenser: dadaismens slump och collage (MoMA), Max Ernsts barkliknande frottage och osannolik juxtaposition (Moderna Museet), surrealismens overkliga förskjutning (MoMA). Denna konst kan föras över som **strukturella principer**: borttagna rasterbitar, oregelbunden upprepning, nedtonad avsaknad av bild och tystnader. Vi kopierar inga verk, filmer, låtar eller melodier. Inspirationsspråket från Badalamenti/Twin Peaks begränsas till övergripande melankoli, harmoniska suspensioner, varm bas och subtilt hot. Den nya musiken är original.

## 3. BRISTNINGEN: tre grafiska arkitekturer

**A: AVBRUTEN SÖM (rekommenderad designreferens).** Två 30-raders masker, vardera fyra självständiga bitar (var bit=4 färgklockor). Asymmetriskt brutna kanter och flerledade negativa glipor. Ingen låga, ansikte, explosionsring, spjut eller konventionell fiende. Två 16-rutorsdelade faser inom en 32-frame-loop, med stabil cellplats och avläst omkrets i båda lägen. Öppning i cellen förblir mörk. Faktiska nibbelvärden och ASCII-masker i `ORIGINALS/HAZARD_MASKS_AND_PALETTES.json` och `HAZARD_BITMAP_DATA_ONLY.inc`.

**B: IHÅLIGT EKO.** Tätare, mer symmetrisk öppning i samma rasterbudget. Den är läsbar men alltför jämn och liknar en portal. Kan vara tekniskt alternativ om A får lösa räls-upplevelser i verklig maskin.

**C: SMAL RÄMNA.** Smal central negativ spalt. Grafiskt sparsam men alltför lik en märklig trästam och dödlig cellgräns blir diffus. Konstnärligt avrådd.

**Dödlig kontaktgräns:** exakt logiskt centrum kommer för första gången in i Bristningens cell under ett *giltigt* glid (även passerad cell och tänkt sista landningscell, inte startcell). Ordinarie träd/kant/svart P1 stoppar först. Bristningen blockerar aldrig. P1 kan stå på eller färdas över Bristningen och förblir konstruktiv och oskadad. Om giltig ugglerörelse går in i dödlig cell har fatal företräde över vinst och P1-patrullering, utom konsol-RESET som har högst prioritet. Ingen TIA-spritekollision eller vinge utanför ankaret får skapa död. W/N-gränsens symmetriska likhet kontrolleras av framtida HEALTH mot nytt delta-orakel, inte av den här bilden.

**Visuell läsbarhet:** Bristningens fyrapixelsbredder fyller 16 klockor i var cell utan att vara ett solitt block. Den används från första bildrutan även i rum 01 och 14B. I källmodellen testades **120** kombinationer med P1 på exakt samma cell, alla fyra P1-riktningar och båda sprickfaser, minsta synligt resterande antal **213** klockpixlar (gräns64). Detta visar bara geometrisk bitmapkompatibilitet; **CTLPRF/färger/objektprioritet måste mätas native**. Färgerna på bilderna är fria *modellkoncept* (ljust silver/kallt lila). Delad COLUPF gör inte en separat silverfärgad Bristning gratis. Första native-alternativet skulle ärva den gröna PF-färgen, vilket kan göra faran svårläst. Båda färgscenarierna dokumenteras särskilt; kvaliteten är NOT_RUN.

**Värdering:** A bäst konstnärligt i modell, B reserv, C underkänd; oberoende av modellens pixelvärden är **A ännu inte tekniskt godkänt**. Framför allt måste verklig 6507-/TIA-kärna kunna göra uppsättningen utan extra PF-stores på den historiskt mätta 76/76-cykelraden.

### Samtliga 15 rum: positionskontrakt (0-baserat cellindex)

| Rum | Källkarta | Akt | Bristning cell=(x,y) | Träd | Originalmodellen |
|---|---|---:|---|---:|---:|
| 01 | 01 | 1 | 16 = (0,2) | 1 | 16 |
| 02 | 02 | 1 | 22 = (6,2) | 3 | 22 |
| 03 | 03 | 1 | 19 = (3,2) | 8 | 19 |
| 04 | 04 | 1 | 36 = (4,4) | 4 | 36 |
| 05 | 05 | 1 | 19 = (3,2) | 7 | 19 |
| 06 | 06 | 2 | 46 = (6,5) | 10 | 46 |
| 07 | 07B | 2 | 12 = (4,1) | 10 | 12 |
| 08 | 08 | 2 | 11 = (3,1) | 14 | 11 |
| 09 | 09 | 2 | 33 = (1,4) | 6 | 33 |
| 10 | 10B | 2 | 34 = (2,4) | 8 | 29 |
| 11 | 11B | 3 | 10 = (2,1) | 12 | 10 |
| 12 | 12 | 3 | 32 = (0,4) | 8 | 32 |
| 13 | 13 | 3 | 26 = (2,3) | 10 | 26 |
| 14 | 14B | 3 | 6 = (6,0) | 9 | 6 |
| 15 | 15B | 3 | 25 = (1,3) | 9 | 25 |

Kolumnen Originalmodellen visar gammal farocell endast för proveniens. Skillnaden **10B 29→34** är ett uttryckligt visuellt overlay; ingen karta har redigerats eller ersatts. Bilduppsättning `SCENES_160x212/` och `SCENES_4_3/` har ett representativt original för varje av 15 rum. `STORYBOARD/10B_BEFORE29_AFTER34_SOURCE_ONLY.png` visar exakt differensen. Initial 01/14B och black-P1-on-rupture finns i originalfilernas namngivna adversarialscener.

## 4. UGGLANS DÖD – exakt 36-frame storyboard

**0–7:** godkänd U3-vingform stannar vid kontaktankaret. Högst ±1 färgklocka lateral förskjutning i två kontrollpunkter, inga nya spelrörelser. Lokalt mattas färg utan röd bakgrund. CH1 ger en kort upphängd ters medan CH0:s fas fortgår.

**8–19:** kroppen sönderfaller till några små, asymmetriska källmaskdelar. Små skift ±2 färgklockor klipps inom 16×32-cellens område; den officiella U3-masken ändras inte. Ingen eld, ingen explosion, ingen projektil, ingen blinkande global skärm.

**20–35:** ugglan finns inte längre som P0-motiv. Skogen, Bristningen, stenen och P1 förblir stilla. Ljudet tystnar kort lokalt.

**Bildruta 36:** ordinarie lokal omstart återställer exakt naturligt starttillstånd för samma rum och kod. Eventuellt tidigare aktiverat engångsintrång inom samma rumsbesök förblir registrerat enligt kampanjens regel. Endast konsol-RESET går före fatal; FIRE under pågående DEATH ignoreras. Inga liv, sköldar, HP, poäng eller liveskärm. Den här modellen har 36 individuella 160×212 PNG och en nedprovad GIF, se `ANIMATIONS/` samt `STORYBOARD/DOD_36_FRAMES_STORYBOARD.png`.

**Audiooriginal:** 36 rutor ≈0,600s vid modellens 60fps, bestående av F2-bas och kort Ab3→D4 i CH1, följt av tystnad på CH1. Inget skrik eller överdrivet ljudhopp. TIA-AUDC/AUDF från källbundet frekvensunderlag; WAV är endast tonalsyntes och inte en TIA-ljuddump.

## 5. DEN OSYNLIGA NÄRVARON – åtta konkreta händelser

Följande triggar, regelomfång, originalblockeringstid och en-engångslås är övertagna från den exakta kampanjdesignen. De tre icke-blockerande signalerna har fått **förslag om en separat, begränsad dekorativ efterverkan**: RAM-timer 24/30/36 frames utöver grundhändelsens 18/24/30 frames. Tidsspåren påverkar endast yttre ramen, aldrig spelceller, Bristning, P0 eller P1 och ska **inte** stoppa nya kontroller. Detta är inte en införd gameplay-fördröjning eller native-verifierad timer.

| Rum | Händelse | Trigger | Originaltid | Ny visuell efterverkan | Kontroll | Huvudgrepp |
|---:|---|---|---:|---:|---|---|
| 6 | I_HINT | prewin_deflection 1 | 18f | 24f | FREE_INPUT | Den övre skogsgrenen finns inte längre. |
| 8 | II_HINT | settled_count 3 | 24f | 30f | FREE_INPUT | Två skogskanter förskjuts utan rörelse av kollisionsvärlden. |
| 10 | III_HINT | prewin_deflection 1 | 30f | 36f | FREE_INPUT | Skarv försvinner i nederkanten och kort rasp uppstår. |
| 11 | I_INTRUSION | prewin_deflection 1 | 36f | 0f | LOCK_ORIGINAL_TIME | Stegformad negativ silhuett, P1 och hazard skyddade. |
| 12 | II_INTRUSION | settled_count 4 | 24f | 0f | LOCK_ORIGINAL_TIME | Färger bleknar, höger kant blir omöjlig. |
| 13 | III_INTRUSION | prewin_deflection 1 | 42f | 0f | LOCK_ORIGINAL_TIME | Fm: Ab-mollters mot F-bas och kort tystnad. |
| 14 | IV_INTRUSION | prewin_deflection 1 | 48f | 0f | LOCK_ORIGINAL_TIME | Två åtskilda trädkronor reduceras till samma frånvaro. |
| 15 | V_INTRUSION | prewin_deflection 1 | 36f | 0f | LOCK_ORIGINAL_TIME | Övre ramens mitt saknas, rum blir nästan stilla. |

**Konsekvenser för implementation:** PUSSEL LOGIK:s åtta triggers förblir bundna till säkert avklarade drag eller kontraktets tröskel; idle, blockerade kommandon och dödligt drag får inte trigga. De tre FREE_INPUT-händelserna fortsätter visuellt efter nytt drag, utan input backlog, kontrollås eller extra paus. De fem låshändelserna (11–15) behåller sina exakta 36/24/42/48/36 frames och kontrollerna fryses under dessa. Scenen återställs fullständigt före rearm. FIRE/RESET/new-room/coda följer kontraktets latching-regler. Vid konflikt mellan efterverkan och något aktivt objekt vinner hazard/P0/P1/sten. Det finns **ingen ny skade- eller blockeringsregel**. I akter I syns frånvaron främst genom normal tystnad: inga intrång. I akt II tre subtila kantfel. I akt III fem eskalerande och faktiskt pauserade omöjligheter. I coda kan hela spelrenderingen överges.

Svagt skrovliga CH1-impulser kan anges som `AUDC8` och AUDF enligt designens källa, men förslagen är INTE syntetiserade med bit-exakt TIA-LFSR; om en sådan effekt inte kan göras konsonant bör CH0 undertryckas 8–20 frames och tystnad användas istället. En fullständig utebliven ljudsekvens är ofta mer originell och mindre skräckkliché än långa brusattacker.

## 6. KOMPOSITION: ett nytt original på två verkliga TIA-kanaler

### Form och harmonik

Nominal **72 BPM**, 4/4, exakt 50 videoframes per slag vid approximativ 60 fps, **200 frames per takt**. 16 takter =3200 frames ≈53,333 sekunder. I modellen är det först Fadd9/Dm7 fyra takter, sedan Bb6/Bb/Csus4/C fyra takter, och samma harmoniska båge varieras en andra gång. Detta är inte en transkription av något Twin Peaks-tema och inte en kopiering av Badalamentis melodier.

**Tillämpad polyfoni:** CH0 endast en monofonisk baston åt gången, främst F2 / D2 / Bb2 / C2, ibland en femte C3/A2/F2/G2; CH1 kan spela en **enda** kort ackordton i taget, inte en full fyrklang. Således betyder Fadd9 över tiden CH0 F2 plus separata A3 (durters), G3 (nona), C4, inte fyra samtidiga toner. Dm7 markeras av F3 (mollters) och C4 (septima). Bb6 via D4 och G3. Csus4 via F3 och G3 före upplösning med E4 i C. En hållen tvåtonsklang F2 + Ab3 ger påtaglig F-moll-kontrast mot F2 + A3, om den faktiskt hörs på riktiga TIA-högtalare. Detta måste bedömas auditivt i emulator/fysisk hårdvara, inte bara av frekvensnummer.

**Exempel från arkiverad frekvenstabell:** F2 AUDC1/AUDF23, fysisk NTSC uppskattning **87.222 Hz**; A3 AUDC12/AUDF23 **218.054 Hz**; Ab3 AUDC12/AUDF24 **209.332 Hz**. Skillnaden i uppskattad Hz för tersbyte **8.722 Hz**. Med äkta TIA-AUDC-ljud kan pulskaraktär och övertoner ändra den hörda harmoniska funktionen, även om frekvenstabellen är källbunden. Oregistrerade noter får inte interpoleras som på ett MIDI-instrument.

### Originalets 16 takter

| Takt | Harmonik | CH0 på fyra slag | Föreslagen CH1-färg, 2 korta anslag |
|---:|---|---|---|
| 01 | Fadd9 | F2 F2 C3 F2 | A3, G3 |
| 02 | Dm7 | D2 D2 A2 D2 | F3, A3 |
| 03 | Fadd9 | F2 C3 F2 F2 | G3, C4 |
| 04 | Dm7 | D2 A2 D2 D2 | A3, C4 |
| 05 | Bb6 | Bb2 Bb2 F2 Bb2 | D4, G3 |
| 06 | Bb | Bb2 F2 Bb2 Bb2 | D4, F3 |
| 07 | Csus4 | C2 C2 G2 C2 | G3, C4 |
| 08 | C | C2 G2 C2 C2 | G3, C4 |
| 09 | Fadd9 | F2 F2 C3 C3 | A3, G3 |
| 10 | Dm7 | D2 D2 D2 A2 | F3, A3 |
| 11 | Fadd9 | F2 C3 F2 C3 | G3, C4 |
| 12 | Dm7 | D2 A2 D2 D2 | A3, C4 |
| 13 | Bb6 | Bb2 Bb2 F2 Bb2 | D4, G3 |
| 14 | Bb | Bb2 Bb2 Bb2 F2 | D4, F3 |
| 15 | Csus4 | C2 C2 G2 C2 | G3, C4 |
| 16 | C | C2 C2 C2 C2 | G3, C4 |

### Runtime-arbitrering utan tredje kanal

CH0 håller originalets musikaliska fas även när en händelse dämpar eller tillfälligt skriver över ljudet. CH1-prioritet: FINAL_CODA > DEATH > LOCKED_INTRUSION > RESIDUAL_INTRUSION > WIN/SETTLE > ORDINARY_ACTION. Högre prioritet avbryter föregående CH1 utan stapling; återgången sker mot **aktuellt** underliggande slag, inte samma startton som förut. Ordinära ljudeffekter måste vara korta och harmoniskt anpassade, vanligtvis 1–8 rutor (50 frames/beat), medan en lyssningsskiss kan använda längre CH1-färgtoner för att demonstrera hörbara terser. Om den harmoniska CH1-färgen stör kontrollerna har normal spelfeedback företräde.

**Fem WAV-filer** ingår med 16 taktars original, 20 sekunders final, 8 sekunders F-dur/F-moll-jämförelse, 0,6 sekunders död och 20 sekunders sekvenserade intrång. Alla har 31 360 sampel/s, 16-bit mono och två syntetiskt summerade monofoniska oscillatorer. De använder källbundna TIA-väljarvärden/frekvensestimat men är **INTE emulatorljud eller bit-exakt AUDC/LFSR/Duty**. Samtliga event har start_frame, end_frame, channel, AUDC, AUDF, AUDV, physical pitch och roll i CSV/JSON; ingen påstådd extern samplingskanal eller ljud-CPU.

## 7. DEN SPEKTAKULÄRA BEFRIELSEN – 1200-frames storyboard

Finalen startar automatiskt vid den **sista säkert avgjorda landningen på stenen** (inte FIRE). P1:s exakta terminalposition i ett riktigt spel är gameplay-state och kan inte gissas från startkartan. Våra syntetiska bilder visar en neutral scenankare; HEALTH måste hämta verkligt terminal state från en giltig input-witness. Vi placerar ugglan korrekt på stenens cell direkt i storyboard-frame0.

| Frames | Akt | Synlig bild | Ljud | Input |
|---:|---|---|---|---|
| 0–199 | I: sista landningen | U3 på grå sten; svagt silverljus koncentriskt runt cell; svart P1 reagerar utan att anfalla; första negativa öppning i översta skogskanten. | Fadd9: F2 bas / efterföljande C4/G3/A3. | RESET enbart |
| 200–399 | II: verkligheten brister | Flera lokala sömmar, sidoförskjutningar; skogen förlorar sitt PF-motiv bit för bit; svart P1 upplöses utan explosionspartiklar; U3 bevaras. | Fm: **F2 + Ab3**, moment av full tystnad i slutet. | RESET enbart |
| 400–799 | III: befrielsen | Separat presentationskernel som hypotes. Skog och labyrint upphör; första horisont dyker upp kring y64; U3 använder sina **ordinarie U3-masker** innan en härledd mindre distanssilhuett; flyger från ungefär (72,122) till (82,34). | Bb6 → Csus4/C; monofoniska två kanaler med klart formad övre fras. | RESET enbart |
| 800–1199 | IV: bortom skogen | Fågel blir mikrosilhuett, sedan en enda ljuspunkt; ljuset försvinner, horisonten avtar, sista100 rutor är stillhet. | Fadd9→F; ingen ton efter frame1100. | RESET enbart |

Vid frame1200 tillbaka till exakt titeln **MELLANRUM**, ingen poäng, ingen text om vinst eller förklarande epilog. Avslutningen är både befrielse och utplåning. Den syntetiska 160×212 GIF:en representerar 48 jämnt samplade bildpunkter med ≈417ms visning var. Fullständiga logiska 1200 bildrutors animationsdata återges genom generator/interpolation, men **inte** 1200 separat färdigrenderade PNG-filer. Hårdvarukärnan är endast en rekommenderad designhypotes, inte en assemblerad eller profilmätt implementation.

## 8. TIA-arkitektur: försök till en kvalificerbar lösning

Den frysta CONTROL-kärnan har skärm160 färgklockor ×212 målvisningslinjer inuti 262 NTSC-linjer, 6×32 cellrader, **4 oberoende PF-bitar per cell** över 16 klockor, två 16-klockors sidogutters, 10+10 kantlinjer, två spelare P0 U3 och P1 svart konstruktiv Närvaro. Den gröna/skilda grå stenen växlar COLUPF inom linjen. Den historiskt observerade långsammaste stenraden nådde **76/76 CPU-cykler**. Det finns **noll** påvisade lediga cykler på den kritiska vägen. P1:s färg svart i 0x00; TIA-ball har playfield-färg, M0 P0-färg, M1 P1-färg; inte en tredje godtycklig pixel eller nya färger. En av modellen antagen silver Bristning med enbart PF-bitmask ger inte automatiskt silver/porträtt i hårdvaran.

**Första HEALTH-gate (under förutsättning att MAIN separat aktiverar):** använd den redan genererade PF-masktabellen per farocell, med dess två 30-linjers nibblemallar, i existerande per-row-tabell utan ytterligare synlig PF-write. Om samma PF-färg gör faran för lite läsbar måste nya COLUPF-värden på exakta rasterpositioner utredas via *alternativ kernel*, inte anropas in i 76/76. Förster testning vid symmetriska W/N-kontakter, 01 och14B frame0, full och partiell P1-samposition, 10B cell34, rörlig U3 plus grå sten inom samma ruta/scanline.

**Coda:** när logik/pusselkernel är inaktiverad kan bank2 eventuellt återanvända RAM och skapa ett enklare horisont-/gradientkernel med PF eller per-scanline COLUBK. Reell F6-gateway/stack/ram/resettid måste provas. En 1200-ruters animation ≠ 1200 ROM-bildrutor. Övergången måste ske i VBLANK/overscan med tillräcklig audio/VSYNC-marginal.

### Gemensam resursbok (endast uppskattningar)

| Ny komponent | Byte, min–max (planering) | Bankmål | Risk |
|---|---:|---|---|
| Bristningens genererade 2-fas-PF-data | 384–576 | 3 eller omplacerad precompute | **384 >310** sammanhängande byte före gateway |
| Deriverad dödsmask | 30–60 | 3/2 | Spritepage, RAM och PF-prioritet |
| Intrångens mönster/fas | 50–160 | 3/2 | Alltid skydda aktiv hazard; 76/76 |
| CH0-kampanjorkestrering, Music B orörd | 130–360 | 0 | Komposition och rytm kan inte härledas ur syntetisk ton |
| CH1-val, dissonans och Fm | 90–220 | 0 | A/Ab3 uppfattas olika i riktig TIA |
| Modescheduler, kontakt och latch | 130–340 | 1 | Nya logiska steg ej godkända för native |
| Separat coda-kernel/grafik | 512–1400 | 2 | Exakt timing och banklayout okänd |
| Coda-musikregister och frasdata | 110–260 | 0/2 | Prioritetsarbitrering, tystnad och slutpunkt |

Ett rakt additionsestimat blir **1436–3376 extra ROM-byte** om ingen kod/data återanvänds. Detta är **inte verifierad nettoökning** eller ett bevis att allt passar. Historisk bank high-water/gateway: bank0 1334/4016, bank1 1104/4019, bank2 1912/3987, bank3 3674/3984, dvs som mest grova 2682/2915/2075/310 byte mellan high-water och gateways och en mängd sidjusterings- och andra okända begränsningar. Bank3 är huvudblockerare; 384B modellerad hazard-data överstiger dess sammanhängande utrymme med minst 74B före någon kod. 64B kandidatåtervinning samt upp till512B från sidlayout är *tidigare teoretiska* förslag, inte uppmätt frigjord plats. Det slopade nominella FRI-reservkravet (1248B inkl96B i bank3) är en **planeringsändring**, inte ett godkännande att skriva över okänd kod.

Naivt live-RAM-anspråk ~**7 byte** (farocell1, dödsräknare1, intrångs-ID/fas2, tail1, coda-fas16bit2), men möjlig overlay/lifetime i 128B RIOT **INTE kvalificerad**. Samma adress får inte överlappa P0/P1-radpekare, F6-trampolin, stack eller ljud-fas. Antal och timing måste kvalificeras från native-source innan integrering, inklusive kall reset, varm reset, död, kodbyte och tjugo sekunders coda.

30 historiskt dokumenterade trick har genomgåtts igen i `ORIGINALS/THIRTY_ATARI_TECHNIQUES_REEVALUATED.csv`. Endast förkompilerade PF-mallar, page-säkra 30-radstabeller, förtestad mask-positionering, befintlig färgsättning, separat coda-kernel och välavgränsad VBLANK-computation har positiv relevans. Extra missil-/bollfärger, score-mode, flicker som gameplay-markör, extra RAM, Superchip, DPC, ARM, andra mappers är fel mål.

## 9. Källmodellens egna PASS, öppna NOT_RUN och konstnärliga dom

**PASS (source-only):** exakt 15 positioner i visualisering; hazard aldrig på träd/sten i startkarta; 10B34 explicit overlay; 15 normallägesscener i 160×212+4:3; 3×2 native-nibble-formalternativ; 120/120 bitmapöverlagringsfall min213 resterande hazardpixlar; 8/8 intrusion GIF plus per-room kontrakt; 36 individuella dödsframes och efterföljande rumrestore; 48 samplade finalframes /1200-frame tidskontrakt; tvåljudskanal 16 taktars original +20sek coda +3 effektdemonstrationer; hela SHA-manifestet i paketeringen.

**INTE GENOMFÖRT:** ny ROM-assemblering, verklig Stella/Gopher-video eller screenshot, äkta TIA-AUDC waveform, fysisk 2600, 262-rasterskärm under hazard, bank3-gatewaytest, RIOT-liveness, korrekt P1/PF-prioritet på rörliga sampositioner, verkliga ackordperception, obligatorisk PUSSEL LOGIK omberäkning för 10B34, mänsklig spelares estetiska bedömning, frisläppningsgrindar.

**Kritisk konstnärlig dom:** Bristningen A har den mest egendomliga gestaltningen som är möjlig inom 4bit-cellen, men en distinkt kall färg är ännu olöst på riktig TIA. Finalens horisont är visuellt ett nytt bildspråk men dess nuvarande gradient är en *syntetisk modell*, inte en bevisad 76-cykelskärna. För att faktiskt överträffa spelets vanliga skogsscen krävs en separat presentationskernel, ljudkvalificering och mänsklig estetikgranskning. Förväxla inte dessa mockuper med en levererad färdig ROM.

## 10. Överlämning, reproduktion och beslut

Kör från extraherat paket: `python3 generate_graphics.py`, `python3 generate_audio.py`, `python3 make_report.py`, sedan `python3 validate_package.py`. Alla är källstudier; scripts är deterministiska och skriver till paketets egen mapp, inte ROM. Endast `manifest.sha256` och det kompletta ZIP:et versionslåser filerna; SHA-värden ska kontrolleras efter faktisk Google Drive- och GitHub-readback.

MAIN VIII bör acceptera detta som **source-only designöverlämning**, men kräva en separat användarbedömning av faran och musikens faktiska känsla, särskilt PF-färggaten. Innan eventuell HEALTH-aktivering krävs reviderat oberoende PUSSEL LOGIK-10B34-orakel. Därefter kan MAIN författa ett *avgränsat* genomförbarhetsprov för Bristningen och separat coda kernel. MAIN får inte göra automatisk gameplay-/skadecanon-, M8-, FRI-, cutover-, merge- eller releasepromotering av materialet.
