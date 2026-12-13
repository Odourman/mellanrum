# MELLANRUM: SKOGEN SOM LYSSNAR – PACHINKO → MAIN VIII
## FINAL INDEPENDENT ADVERSARIAL STRESS TEST – 2026-12-13
**Resultat: PACHINKO_PASS_BOUNDED.** Separat PACHINKO-konversation; ingen ny produktimplementation. Rekommendation: MAIN granskar evidens, accepterar avgränsad teknisk grind om underlaget håller; ingen merge, cutover eller release. Mänsklig acceptans och fysisk hårdvara NOT_RUN.

### 1. Bindande identitet och metod
- Arbetsorder: https://github.com/Odourman/mellanrum/blob/c5ce483d121ffa263628edcbea41ce2f7f184783/docs/MAIN_VIII_SEPARATE_VERIFICATION_INTAKE_AND_PACHINKO_ORDER_2026-12-13.md
- PR82: https://github.com/Odourman/mellanrum/pull/82 ; draft/unmerged vid intag.
- Full source HEAD: `2a4807612b193496eb534669199ce20634f63d70`.
- ROM SHA256: `82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe`, 16384 byte NTSC standard F6, git blob `d6f5b554e4a181f9ddef8cb12cd65e621d1e7224`.
- Faktisk Drive-ROM, source ZIP, dess ROM, ny DASM-build och Git-blob: identitet PASS. 12/12 aktiva assemblerkällor matchar Git-blobs. Source 25/25, RD evidence 522/522, Verification evidence 2286/2286, oracle 46/46 SHA-manifestposter; CRC PASS. `identity.json` ger filhashar. Tidigare parser tog även med manifest-*loggar*; dessa är inte manifestfiler och har avlägsnats från summeringen.
- Gemensam V1 toolchain ZIP SHA `b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b`; X11-helper SHA `9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37`, faktisk SMOKE_PASS, exit 0. Python artifact_tool-warmup varning i smoke-loggen ändrade inte slutresultat. DASM 2.20.14.1 `cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291`; officiell Stella 6.7.1 `e1f89b28a26528214f4288498811e1356459ad55498e1e0e00925e876515cee0`; Gopher 0.55.0 `9ed97d256504cf0c0052444f8f37e49ffd357ff90532b03d90d98c56a4547da5`.
- Huvudkampanjen använde separat kvalificerad libretro Stella 8.0_pre 8dd5600 build8005 SHA `2130ed1153cef66ef3f34bf9063f675f1f3342bc18320eb9ae5101743e3042df`, hämtad från exakt separat VERIFICATION-arkiv. Read-only privata observerhooks verifierar pin-layout, ROM, input, CPU-cykelperiod, stack- och RIOT-skrivningar. Inte en ersättning för hela native debuggergrinden. Naturlig titel/meny/code/replay; inga POKEs i Stella-testet. Gopher riktade POKE-witnesses klassas separat, inte naturligt nådda i just de körningarna.
- Positiv kontroll: naturligt rum01, kontakt, 36 death, återstart, RESET/FIRE, håll/släpp. Felaktigt förväntad death=35 avvisades (73 callback-rader). Gopher 10B positiv och avsiktligt felaktig kontaktoracle separat avvisad. Negativa kontroller exkluderas från huvudvolym.

### 2. Faktiskt nytt emulerat arbete
1 088 250 huvudkampanj-callbacks i 36 separata instanser. 1 088 214 fullständiga mellan-callback-intervall exakt 19 912 CPU-cykler (262*76), initialt intervall i varje instans exkluderat. 946 204 gameplaybildrutor, 15/15 rum. Inte påstående om varje enskild scanline i core.
- 314 262 rader i 15 första directed/fuzz-filer, varav 300 000 slumprader (seed 260012130+i). Harnessens formatsträng för G avbröt efter slutförd F-del; G-körningen i dessa planer utfördes inte. Alla 15 exit 2, bevarade logs och fulla frame dumps; inga slutliga hook-summeringar för dessa. Enbart verifierade råa frame-observationer räknas.
- 752 061 rader i 15 nya mixed-filer; 600 000 F + 150 000 G, seed 260014130+i respektive 260015130+i, i=0..14. Alla 15 exit0. Nytt G-steg inkluderar RESET och samtidig FIRE. Directed prefix räknat separat från PRNG-volym.
- 16 094 rader två naturliga fulla kampanjer, 316 explicit checkpoints.
- 2 037 adjacent-code, 235 invalid, 324 boundary reset, 3 092 coda-reset, 145 qualification. Coda seed 260099001. Summan stämmer mot råposter, oberoende parser `audit_traces.py` och `coverage_detail.py`.
- 752 explicita positiva checkpoints totalt (inkl. första batchens exekverade steg). 0 avvikelser i den spelinvariantgranskning som faktiskt kördes. 4 442 rörelsestarter, 2 805 säkra slut, 196/196 orakelmatchade fatala kontakter och 196/196 återstarter; 22 unika fatala övergångsnycklar, 438 unika påbörjade övergångar, 346 unika stabila observerade tillstånd. Full graf inte uttömd. 45 segrar, 2 fulla naturliga kampanjer och 2 naturliga coda-slut. 3 597 nedräkningsövergångar för coda, inkl. avsiktlig reset nära slutet. 645 664 rader utan input (fördelade, inte en sammanhängande idle-körning). 2 629 RESET-rader, varav 1 444 samtidig FIRE. Inga observerade olagliga stabila positioner, oväntade segrar, ogiltiga startkoder eller orakelavvikelser.
- 126 extra adapter-diagnostic callbacks och 73 avsiktligt underkänd negativ kontroll är inte medräknade. Gopher-volymer separat.

| Rum | Gameplay | Stabilt | Rörelsestarter | Fatala | Lokala återstarter |
|---|---:|---:|---:|---:|---:|
| 01 | 18 781 | 17 345 | 53 | 18 | 18 |
| 02 | 34 610 | 31 383 | 119 | 1 | 1 |
| 03 | 146 727 | 132 557 | 777 | 1 | 1 |
| 04 | 61 333 | 53 753 | 253 | 1 | 1 |
| 05 | 61 342 | 56 065 | 247 | 3 | 3 |
| 06 | 62 289 | 58 356 | 163 | 1 | 1 |
| 07B | 61 633 | 55 089 | 341 | 1 | 1 |
| 08 | 62 020 | 54 655 | 389 | 1 | 1 |
| 09 | 61 736 | 58 351 | 119 | 2 | 2 |
| 10B | 62 179 | 54 088 | 339 | 1 | 1 |
| 11B | 62 075 | 53 161 | 352 | 1 | 1 |
| 12 | 62 235 | 52 624 | 406 | 6 | 6 |
| 13 | 62 386 | 55 094 | 244 | 4 | 4 |
| 14B | 63 028 | 55 216 | 253 | 102 | 102 |
| 15B | 63 830 | 52 763 | 387 | 53 | 53 |

### 3. Kontroll, koder, intrång och återhämtning
14/14 riktiga koder nådda via editor och verklig input. 14 närliggande felkoder gav mode4 och error flag1; 0000/9999 avvisades. Samma rum startades om efter död med 36-frame timer. Gränsfall: FIRE kan inte kringgå fatal kontakt vid likhet; RESET/FIRE samtidigt väljer titel, hållning återaktiverar inte FIRE förrän släpp/ny tryckning. Avsiktlig reset vid slutet av coda. 45 segrar verifierade mot rätt tillstånd. Spelbarhet och alla tänkbara återhämtningsvägar är inte en matematisk universell garanti.

| Intrång | Förväntad/observerad startlängd | Observerade starter | Fullständigt observerade nedräkningar |
|---|---:|---:|---:|
| 06 | 18 | 4 | 1 |
| 08 | 24 | 4 | 2 |
| 10B | 30 | 3 | 1 |
| 11B | 36 | 4 | 4 |
| 12 | 24 | 4 | 4 |
| 13 | 42 | 3 | 3 |
| 14B | 48 | 3 | 3 |
| 15B | 36 | 4 | 4 |

6/6 tails fullständiga (2 vardera 12, 14 och 16). 7 eventnedräkningar avbröts/överlagrades, räknas inte som fullständiga. Orakel och faktisk raw RAM, inte renderingsmodell. Visuell merger Presence/Bristning är ägargodkänd, inte fel i sig. FRI utanför scope.

### 4. Native debugger, timing, RAM, stack, bank, ljud
- Mixed-hook: 747 429 FIRE och 747 429 SWCHA-avläsningar, 0 FIRE-avvikelser. 1 400 SWCHA-avvikelser matchar exakt begärda motsatta riktningsmasker 0x30 och 0xC0; separat 16-maskers adapterprov med verkliga busvärden visade normalisering före ROM (21 avsiktliga motriktade maskrader). Faktisk elektrisk samtidig motsatt riktning ej kvalificerad; normala enskilda riktningar/diagonaler och observerat RESET: PASS_BOUNDED. 752 046 reset-read, 2 571 låga, 0 avvikelser (räknaren inkluderar prefix; skiljer sig från huvudkampanjens RESET-rader).
- Mixed-hook: 13 707 368 stack-skrivningar, min SP $FB, 0 guard-skrivningar, guard-end, stack-end eller statefel efter aktivering. Rå endpointgranskning efter init: 0 guard-nonzero och 0 SP<$FB. Startup-init skriver guard i tvåkampanjsloggen när observatör aktiverats för tidigt; init skiljs från körning. 271 213 538 timer-read i mixed, min 0, detta i sig är inte underflow-bevis.
- Godkänd Gopher DEBUG: 10B fatal witness (n4, half-open5), 5 shield/uncover riktade fall, 32 samtidiga peakfall 10B/15B, 96 timeravläsningar utan underflow, 4 bankstarter, 10B death-audio witness. 1 608 nya kompletta 262-scanline samples totalt i positiva körningar (43 fatal +170 shield +1 344 peak +8 bank +43 audio). 43 separata negativa-kontrollrader ej tillgodoräknade. Fyra partiella uppstartsramar 36 scanlines ej tillgodoräknade. Gopher startbank 0,1,2,3 gav 262/262 efter initial partial och SP FF. Riktade prov är inte universell resetbevisning från varje instruktion/bankgateway.
- Gopher min observerad timer ticks: BlankWait 572, TopPrepWait 221, WaitTimer 412 (10B) och 513 (15B). Inget timerunderflow i dessa 32 peakfall. De 8 konservativa CPU-cyklerna efter första fullständiga INTIM-avläsningen är tidigare legal-state proof: 1780+4=1784, mot 1792. Inte en ny allomfattande WCET-proof, inte ledig CPU-budget och inte first-zero-margin. Core-periodtest är inte scanline-mätning. Alla 76-cykelgränser/instruktionsvägar ej på nytt uttömmande verifierade.
- Gopher TIA audio trace 43 frames i 10B directed fatal/reload: dödssignal AUDC1/AUDF1/AUDV1 =8/12/2 frames10–20, AUDV1=0 frames21–45, återstart cue frame46. Native write-observation, inte lyssning. Gopher avger NOFIRE-varning vid release; de andra faktiska kontrollerna har verifierade joystickvärden, FIRE-release från den adaptern krediteras inte. Bred audio-policy / alla eventprofiler har separat tidigare same-SHA evidens men ny fullständig ljudarbitreringsmatris NOT_RUN.
- 309 råa 160×228 PPM från faktiska Stella-core video callbacks (inklusive negativ kontroll). Ett PNG är lossless konvertering av 10B event. Inga tidigare underkända Gopher GUI-fångster återanvänds. Inte ny native Stella 6.7.1 GUI-kampanj eller mänsklig visuell acceptans.

### 5. Statusmatris
| Område | Status | Avgränsning |
|---|---|---|
| ROM/source/build/toolchain | PASS | Hashlåst, faktisk SMOKE_PASS |
| Miljonvolym | PASS | 1 088 250 nya callback-rader, 1 088 214 perioder |
| 15 rum/2 fulla kampanjer | PASS | Naturliga inputs |
| Fuzz/styrning/RESET/FIRE | PASS_BOUNDED | Normaliserade motsatta signaler ej elektrisk test |
| Koder/ogiltiga koder | PASS_BOUNDED | 14 giltiga, 16 valda ogiltiga, inte alla 10 000 |
| Fatal kontakt/lokal återhämtning | PASS_BOUNDED | 196/196, 22 unika, + native directed |
| Intrång/efterfaser | PASS_BOUNDED | 8/8 och 3/3 tidslängder, ej alla samtidiga interaktioner |
| Närvaro/Bristning | PASS_BOUNDED | Riktade shield/uncover och spelinvariant; ägaracceptans av merger respekterad |
| Idle/aktiva långprov | PASS_BOUNDED | Blandad volym, ej nytt 36k sammanhängande idle i varje rum |
| Raster | PASS_BOUNDED | 1 608 native 262, core period, ej alla individuella scanlines |
| CPU/RIOT | PASS_BOUNDED | 32/96 native, tidigare 8-cycle bound bevarad |
| F6/reset | PASS_BOUNDED | 4 startup banks; ej alla instruktioner eller elektriska resetlägen |
| RAM/stack | PASS_BOUNDED | Observerhook, endpoints, native guard, ej full liveness vid varje instruktion |
| TIA audio | PASS_BOUNDED | Fresh fatal trace, full ny policy NOT_RUN |
| Full graf/all-input/exhaustive all-state | NOT_RUN | Inte del av bevis för universell korrekthet |
| Fysisk Atari/PAL/RetroN77 och mänsklig acceptans | NOT_RUN | Separat gate |

### 6. Avvikelser och releasebedömning
Ingen oväntad produktdefekt reproducerad. Kända testverktygsavvikelser: första 15 G-delar inte körda p.g.a. formatsträng; ny 15×10k G har körts med korrigerat testskript. Coverage-aggregator först int64 JSON-serialiseringsfel, därefter korrigerad och rådata oförändrade. Opposed-direction normalisering, NOFIRE-varning och initiala frameperioder avgränsas ovan. Tidigare underkänd GUI-evidens ej krediterad. Ingen produktändring, inga nya designbeslut, ingen release/merge.

MAIN VIII bör granska PACHINKO_PASS_BOUNDED med avgränsningar; inte växla till ett oinskränkt PASS. Fortsatt RD XII MAINTENANCE_STANDBY. Mänsklig spelbarhet/konst/ljud och fysisk NTSC är separata kvarstående bedömningar.


### Publicering
- [Fullt evidensarkiv (Google Drive)](https://drive.google.com/file/d/1jufCjOCkcGni_3CtnPeDe3Ib9ntw5V39/view), 14 462 517 byte, SHA256 `33d05d1ef61ad76bdb214f8bf32eb3bf7ab7794a40b9a9f9cbf8b9b24f5b30bf`, 486/486 manifestposter verifierade lokalt; Drive metadata hash och storlek matchar.
- [Fristående rapport (Google Drive)](https://drive.google.com/file/d/1zuy7yzuAhGFwpUiQRK7Gax-hBlZWYezq/view), 11 711 byte, SHA256 `87fc06114457ff0cac6801499b428f3c9fcf8a3cae9ddfcc4197717a67e86aa7`.
