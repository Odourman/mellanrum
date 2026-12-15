# MELLANRUM · GRAPHICS/AUDIO IV R2 — source-only skisser

Källidentitet: runtime `6732ce51169404105368a0c6a81c7a73544c22a1`, DF SHA256 `a9ec383118fb2e178417de5a9e95f2ab68d9f4453f397c3f675f0e475e6b4284`. Adresser ur arkiverad DF-listning; inga assembleranrop, binärpatchar, native-körningar eller allokeringar. Ranges nedan är alternativa planeringsadresser, inte en ändrad ROM. WCET är INCONCLUSIVE. F6 banknummer 0–3.

## Bank 3: EARTH och coda

Godkänt original B_EARTH exakt som R1; inga konstnärliga ändringar. Se EARTH_LOCKED.json och packed_page_and_pointer_oracle.json. F3-sidans nio 30-bytefönster delar endast identiska rader. Föreslagen packning F300 blank, F31D tree first, F33A tree second, F357 two trees, F374 EARTH normal first, F38B clip head, F3A2 clip body, F3C0 coda old reverse second, F3DD fragment. 251 upptagna bytes, fem kvar i samma sida, ingen page cross. F4:s reverse-målbitar ändras endast enligt tidigare B; alla original sparas. Normal pointer-tabeller 72 ompekningar. Två gamla normalfönster ej valda av någon av 114 poster i respektive normal low-tabell; full statisk operandgranskning och rasterprov måste föregå implementation. Coda map14 använder enbart F4:00/C0 för left2; kopia av exakt original i F3:00/C0. Bank3 F0A7: tidigare `4C C7 F0`, föreslaget `4C F7 F2`; i F2F7–F2FD (7 av 9 befintliga align-nollor): `A9 F3 85 D3 4C C7 F0`. +8c på codans tidiga VBLANK; oförändrad kernel och senare LiberationKernel. 720 PF-läsningar exakt; inga nya TIA-skrivningar eller globalt CTRLPF-byte. Paddingens exekverings-/data-ägarskap behöver kvalificeras. Inget bank3-reservuttag.

## Bank 2: befintlig vinge och win clipping

Faktiskt DF `F076..F089`: `A9 00 A6 88 E0 01 D0 0C A5 8E 4A 4A 29 03 C9 03 D0 02 A9 01`. `AND #3` följs av `CMP #3` som inte ändrar A; grenen för 0/1/2 behåller A. DF ritar mask 0,1,2,1 (vardera 4f). Tidigare order och R1 återgav felaktigt 0,0,0,1. Ägarens senaste instruktion att behålla faktiska befintliga animationen prioriteras i modell; MAIN bör notera motstridigheten, inte uppfinna ny cykel.

Föreslagen samma-längdskiss F076..F089:
```
F076 A9 00  lda #0
F078 A6 A6  ldx title
F07A D0 1D  bne F099
F07C A5 8E  lda frame
F07E 4A     lsr
F07F 4A     lsr
F080 29 03  and #3
F082 C9 03  cmp #3
F084 D0 04  bne F08A
F086 A9 01  lda #1
F088 D0 00  bne F08A
```
BNE +0 är tagen när A=1 och går till nästa instruktion. F08A–F098 befintlig titel/death-dispatch oförändrad. F099 `PrepFree` första 3 av 5 tidigare FF -> JMP FC64. F09E och senare orörda. För title2/7 och andra icke-play modes, skickas A=0 till OwlDeathReady, befintlig DF använder busy=0 på dessa nåbara vägar. Det behöver assertas på alla nåbara övergångar i senare HEALTH, särskilt reset/reveal/coda. Death select/shear/hidden använder sina egna masker, ingen ändring av deras data.

```
FC64  cpx #5
FC66  beq FC6B
FC68  jmp F0B0     ; OwlDeathReady, A=0
FC6B  ldy winView  ; $A7, 1..30
FC6D  lda FC8E,y   ; WinHi
FC70  sta optr+1   ; $9C
FC72  lda #0
FC74  sta OwlRows+0 ; $C4
FC76  sta OwlRows+1
FC78  sta OwlRows+2
FC7A  sta OwlRows+3
FC7C  sta OwlRows+4
FC7E  sta OwlRows+5
FC80  lda renderOwl ; $97, settled cell y*8+x
FC82  lsr
FC83  lsr
FC84  lsr
FC85  tax
FC86  lda FCAD,y   ; WinLo
FC89  sta OwlRows,x
FC8B  jmp F0D7     ; shade prep; no gameplay writes
FC8E..FCAC WinHi, 31 bytes; FCAD..FCCB WinLo, 31 bytes
```
WinHi/Lo från JSON: index 30..23 = F720, 22..15=F38B, 14..7=F3A2, 6..1=F700 blank. Samma high-byte och low=0 ger 30 blanka rader både F3 och F7. 1080 läswindowchecks. Exakt 42B helper + 62B tabeller = 104B i bank2 planeringsområde FC64..FCCB, inga nya permanent-RAM, ingen extra JSR, ingen ny stack/bankhop. 3B av PrepFree återanvänds. F3-sidan innehåller samma 30-bytefönster. Skyddad coda: title2 går ej in i WinClip; 15B direkt BeginCoda utan ny 30f-intervall. Vid behov måste en separat konstnärlig kompromiss för 15B uttryckligen auktoriseras.

Cykelräkning för lokal phase gate (inkl branch till F08A; inga page crossings): gamla moving 23/24c, nya 21/25c (-2/+1); gamla settled eller busy2 10c, nya 21/25c (+11/+15). Win aligned väg F076→F0D7 gamla ca136c (inkl JSR/RTS FillAligned), ny 68c; handräknat delta -68c, ej WCET. Icke-play title2/7 +2c till F0B0, tidig coda därutöver +8c i bank3. Historiskt begränsad VBLANK-margin16c (ej alla tillstånd) lämnar bara 1c i sämsta lokala wing-fall, coda +10c lämnar6c i jämförbart fall; ingen fit-garanti. Alla synliga writes behålls, bankhop 0 extra. Måste mätas samtliga skyddade state/position/page paths på separat auktoriserad HEALTH.

## P2 — exakta tabeller och prioritet

A: 72 bank1 PresenceBG och 119 bank0 BreathCode substitutioner, inga nya bytes, befintliga faser/masker. B: 72 PresenceBG + 333 PresenceRoom och 116 BreathCode substitutioner; befintlig p>=C0 aktivering av BorderEffects/UnseenActive i redan aktivt P2; samma eventFlags, effectTimer, lås och alt-map-gate. B också bank0 F5C9 `BD 3D FD` -> `4C E7 F5` (JMP BreathTry), för att även aktiv P2 under melodins noter får prova befintlig breath-slot. Alla zero-slots kvar. p<64 går via oförändrad BCC ScoreWriteMelody F610. X=numDigit kvar. Bass/kanal0 oförändrad. Death/cue/nonzero event profile går före ScoreMelody; om en eventprofil lämnar rösten ledig får fallback nu avsiktligt ändras endast under aktiv P2. Inga nya ljudkanaler. A har gamla melodigaten och uppvisar 0 breath-frames i hypotetiska korta 03–10B. B lämnar mycket mindre sådant tomrum men är mer ingripande i melodin. Ägarval A/B väntar. B är källmässigt starkare för önskad upplevelse, inte objektförflyttning. B:s avkortade kodväg får inte omallokeras om A väljs. Faser i JSON; exakta registervärden i CSV; ljudmodell är tvåkanalig oscillatorapproximation, inte riktig TIA vågform. Ingen ny timer eller latch. Source timing: B byter en 4c LDA abs,x och efterföljande gate mot 3c JMP; i de aktiva vägar som redan nådde BreathTry kortare; för tidigare melody fallback måste den extra BreathTry-vägen budgeteras (inkl event/lock). Sammanlagd overscan-värsta väg ej stängd.

## FIRE modal — konkret villkorad skiss, ej godkänd UX

Läsning av rumskod via title6 med won=0, i kontrast till befintlig next-code title6/won=1. Slot 1..14 använder index slot-1; slot0 blockeras i föreslagen native väg (HTML visar förklarande INGEN KOD, uttrycklig modellavvikelse). Ingen corner-HUD. Fresh edge, armed, joystick neutral, busy=0, death/contact/effect=0, eventFlags&6=0, won=0; kontroller efter ordinarie prioritetsteg. Paus börjar efter ordinarie Logic-entrytick (frame och eventuellt age har då redan tickat som vanligt). Om en icke-låsande effekt just räknat ned till0 är tillståndet redan säkert; om MAIN kräver block hela expiry-frame behövs separat latch. Ingen P1 step, ny glidning, omstart eller progression via modal. Physical RESET kontrolleras tidigare och har fortsatt prioritet. Held/repeated/mixed press ger ingen kö; på release armed=0 och joyprev=senast lästa riktning. Återställning först neutral/released. Render- och audio-scratch får återberäknas; skyddade gameplay-bytes ändras inte. 

Bank1 gamla F167 `4C 2E F3` -> JMP FE60; FE60 skiss (44B; kontrollera exakt branchdisplacement vid framtida auktoriserad assembly):
```
ModalEnter:
 lda busy
 bne BusyTick
 lda deathTimer
 ora contactTimer
 ora effectTimer
 ora won
 bne Stay
 lda eventFlags
 and #6
 bne Stay
 lda injoy
 cmp #$f0
 bne Stay
 lda slot
 beq Stay
 lda #6
 sta title
 lda #0
 sta armed
Stay: jmp ReturnRender ; F465
BusyTick: jmp $F336 ; Tick: DEC phase, no duplicate title/busy check
```
Handräknat 44B (38B före Stay, 3+3), busy path 9c vs tidigare 10c till F336. Eligible settled entry 51c handräknat vs tidigare 14c till ReturnRender; ovillkorlig overscan-fit saknas. F07E `C9 05 D0 19` -> JMP modal nongame + NOP. Efterföljande original F082 win countdown och F09B armed orörda. FE8C (nästa adress efter ModalEnter; planerad placering utan page cross):
```
ModalNonGame:
 cmp #5
 bne Other
 jmp $F082
Other:
 cmp #6
 bne Normal
 lda won
 bne Normal
 dec frame ; undo INC only for modal frames, not ordinary game entry
 lda fireprev
 bne Hold
 lda #0
 sta title
 sta armed
 lda injoy
 sta joyprev
Hold: jmp ReturnRender
Normal: jmp $F09B
```
37B, title5 path +6c, win-next and other nonmodal mode dispatch extra cycles; game path bypassar. MusicParity fryst under title6 (befintlig Logic endast tickar age vid title0), release återgår utan ny spelrörelse. Frame undo under hold och release; ljudet återupptas på release-frame (första återupptagna audio tick, inte en ny gameplaytick), inte sample-exakt fas. Model contract snapshots tas efter ordinarie ingångstick; den ursprungliga tickens sound state bevaras på modal entry. Alla timers måste kontrolleras även vid 0→50 normalisering av musicRem.

Bank2 F203 `A9 18 85 A2` -> JMP FCCC + NOP. Skiss 14B FCCC..FCD9: `LDA #24; STA textMode; LDX slot; LDA won; BNE Direct; DEX; Direct: JMP F209`. Hoppar original LDX F207 eftersom redan valt index. BandTable[24:30]=30,0,0,255,0,0; varken cursor/error-band eller editor. 14 koder oförändrade, 01 ingen påhittad kod. +13c current code, +12c nästa kod. Textmode VTimers=43 vs play28, 192 vs208 visible; det är redan existerande text kernel, men mode switching samt verklig INTIM-gräns måste kvalificeras.

Bank0 för exakt logical audio freeze: **beroende på B-val** kan 27 frilagda bytes i gamla gate F5CC..F5E6 användas. F003..F006 `A5 BA D0 04` -> `4C CC F5 EA`; nedan komplett 27B handskiss:
```
F5CC A5 A6     lda title
F5CE C9 06     cmp #6
F5D0 D0 0B     bne F5DD
F5D2 A5 87     lda won
F5D4 D0 07     bne F5DD
F5D6 85 19     sta AUDV0   ; A=0
F5D8 85 1A     sta AUDV1
F5DA 4C 94 F0  jmp MusicReturn
F5DD A5 BA     lda musicRem
F5DF D0 03     bne F5E4
F5E1 4C 07 F0  jmp F007   ; old initialize 50
F5E4 4C 0B F0  jmp BeatReady
```
Inga nya bank0 bytes när B väljs; vid A finns inte detta område och alternativ kräver separat tillstånd för skyddad reserv eller annan lokal optimering. `musicRem`, `musicPage`, `sound`, `sfxID` bevaras i hold även rem=0, inte oscillatorfas. Ordinary music gate added ca14c (mer title6/won1); över +8c planning, dvs **BLOCKER** för kombinerad rekommendation; även B:s extra breath-path måste ingå i full WCET. F6 hopp oförändrade, nya JMP inom respektive bank, ingen ny JSR, inga nya permanenta RAM-bytes. Lös inte budgeten genom att dölja pausen eller ändra gameplay timing. Alternativ: separat förenklad code overlay utan audio freeze är avvikande UX och måste godkännas, inte valt här.

## RAM-liveness (per fas, full $80..$FF partition)

| Bytes | Ägare i spel | Modal/text och återgång |
|---|---|---|
|80–85|owl, shade, heading, stone, map, slot|bevaras; modal index slot-1, aldrig LoadRoom|
|86|Green|dead efter kernel, ny GameMap beräknar|
|87–89|won,busy,phase|bevaras, won0 modal skiljer won1|
|8A–8B|fireprev,joyprev|inputprotokoll, rearm ej gameplay|
|8C–8D|moveDir,animDir|bevaras|
|8E|frame|Logic INC, modal DEC; resume definierat|
|8F–96|candidate/blocker/origin/attempt/occIndex/harmonicBeat/oldShade/oldHeading|Logic scratch, 8F/91/94 skrivs PresencePublish, 90 audioBass; oldShade/Heading bara vid ny Command; ingen live flygning vid entry|
|97–99|renderOwl/Shade/Heading|bevaras; nya prep-beräkningar|
|9A|row|kernel scratch|
|9B–9F|optr/hptr/pfindex|digits 4 (5 reserverade), återbyggs nästa game prep/bank3|
|A0–A4|owly/shadey/ox/hx/injoy|textIndex/Phase/Mode/Row/Fmt; injoy läses om varje SampleInput, inte kvarstående joystick|
|A5|sound|bevaras av gate, first resume tick avsiktlig|
|A6|title|0↔6/won0; existing title6/won1 skyddad|
|A7–AA|attemptMask/winView, codaStage, Gray, rowsLeft|won0/settled: A7/A8 inte live i modal; text rowsLeft AA; GamePrep/Map återinitialiserar|
|AB–B0|death/contact/effect/eventFlags/eventCount/deflect|bevaras; inga editor/cursor/error-band i code text|
|B1|armed|0 på entry/release, neutral rearm|
|B2–B6|rayTime/menuChoice, codeHigh, codaLo/Hi, codeLow|bevaras; ej live rayTime vid settled, ej editor|
|B7|prevFire|SampleInput kopierar föregående, inte köad command|
|B8–BB|musicPage/Parity/Rem/sfxID|bevaras medan hold; logical audio resume, ej wave phase|
|BC|phaseMax|bevaras|
|BD–BF|posCell/Dir/Elapsed; numLo/Hi/Digit; MotionPtr/TopLMask|Logic→PresencePublish→Prep/Text→Audio scratch, Code read fyller BCD, GamePrep börjar om, NewScore laddar numDigit|
|C0–FB|renderer, 4x text arrays (C0–C4, CF–D3, DE–E2, ED–F1), zero-page pointers, row masks|text writes exakt dessa 20 bytes; next GamePrep/Bank3 recompute; alla övriga register-write paths måste kontrolleras, inga extra buffers|
|FC–FF|stackområde (kan gå längre ned)|inga nya pushes eller JSR; gammal TextScreen/UnpackCode-call bibehållen; native SP/collision NOT_RUN|

Källanalys, inte bit-exakt proof: vid granskning av alias måste även Bank2 PrepFrame/Bank3 TextBand, Logic→Music order och alla skyddade modal boundary paths granskas. Den abstrakta testmodellen kontrollerar fryst snapshot efter entrytick, inte en 6507-instruktionssimulator.
