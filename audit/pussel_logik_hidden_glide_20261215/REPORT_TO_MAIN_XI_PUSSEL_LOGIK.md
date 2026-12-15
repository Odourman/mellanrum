# MELLANRUM – PUSSEL LOGIK
## INDEPENDENT HIDDEN GLIDE BUDGET AUDIT – 2026-12-15

**SOURCE_ONLY / INDEPENDENT_GRAPH_AND_MODEL_TRANSITIONS_PASS / RAW_RESULTS_REPRODUCED_BOUNDED / P2_VISIBLE_EXPOSURE_RISK_CONFIRMED / RETAIN_EXPLORE75_PROVISIONAL / HUMAN_AND_NATIVE_INCONCLUSIVE / NO_LATER_PHASE.**

### 1. Mandat, status, källidentitet
Bindande arbetsorder: https://github.com/Odourman/mellanrum/issues/87#issuecomment-7751778038. Ägarbeslut efter MAIN XI intake #7751595718. Lästa AGENTS, DECISIONS, CURRENT_PROJECT_STATE, SOURCE_REGISTRY och Issue87 (58 kommentarer, sist #7751778038 vid kontroll). Project Sources R2 från 14 dec endast navigering; tidigare ägarval untimed III gäller fryst runtime, Explore75 är nu en PRELIMINÄR designbas för oberoende granskning, inte slutlig canon. PUSSEL LOGIK är oberoende granskare, inte designförfattare eller utvecklare. Ingen produktändring, ny karta, ROM, build, emulator, HEALTH XVIII, RD XIII, Verification/Pachinko, merge/release. VST-01 separat öppen grind, oförändrad.

Exakt designcommit 76754a4a078463606a80189d905cbb3805a043d8, Drive ZIP 1qmfe5ofsoyqvWLirI1iX4CqpEnMEG-d5 7 508 183 B SHA256 ef02dd704c9bac41dccdaddbd54bfd476462d4a060bfa66f338b74fea24de716. Faktiska bytes nedladdade, CRC 38/38 ZIP-poster, 37/37 manifest. Faktiska nio GitHub-delar hämtade med fetch_file/base64; sammanfogade bytes 7 508 183, SHA256 identisk med Drive-original (JS SHA256 KAT abc PASS); samtliga nio individuella SHA256 matchar motsvarande Drive-delar och Git blob SHA1. Se provenance.json. SHA256 är identitetsbevis, inte byte-jämförelse över samma processminne. De tre separata GitHub-blob-ID:n för report/player/analyst matchar lokalt uträknade Git blob SHA1; separata Drive-filmetadata SHA256 matchar arkivpayloads. Aktuellt HTML default är Explore90, både player och analyst. Explore75 vald explicit i alla egna glidmodelltester; ingen ändring av prototyper.

Tidigare III commit f1b4f6d3fdac6d6219f49cdb77f9eb70084d0dc0, Drive ZIP 6 426 416 B SHA256 48f56ec184c3ed65426c41553d9804dd3f23ba0e98a37601d91b1cd58c01cd2b, CRC PASS, 37/37 manifest. IV commit 08c30ad3e9b65255e63dacd5bd160795ef430268 ZIP 1 453 591 B SHA256 b45c8bbc8c07fc964b8d2b9fc6dc91dc886a0a5eb06ae558f2b5cec4722f44be CRC PASS 27/27 manifest. GLIDE, IV och III maps.json['III']/geometry_maps.json identiska; båda GLIDE HTML:s 15 inline MAPS exakt samma. model.js byteidentisk i alla tre arkiv, SHA256 44205b6c2eb7cdaefe88b342033acd68f9257fa8f517d83bf736d7adcb5f4024. Tidigare IV och III:s GitHub-delar ej separat nedladdade denna gång; deras Drive bytes/manifest kontrollerade mot arbetsordern. PR82 draft/unmerged head 2a4807612b193496eb534669199ce20634f63d70, PR88 draft/unmerged head 89772b524f2920eff055fe9b687c61e409ff5da5 bekräftade live.

Fryst runtime referens DF 6732ce51169404105368a0c6a81c7a73544c22a1 ROM a9ec383118fb2e178417de5a9e95f2ab68d9f4453f397c3f675f0e475e6b4284; B3ELF ROM 8eb22ad887a73e3bb844cc5e916793b270a59e4588e4a03743fd5b74a302c1dd, 16384B F6. B3ELF_VST_EVIDENCE.zip faktiska 94 472 733 B SHA256 ccc6cf0e2c61acddac7d7badf9c0e4c26bdad5445f844003d6cddf7a5ac5ef68, 380 ZIP entries CRC PASS; VST rapport läst, ej ny native-exekvering eller ny komplett råbus-revision. VST-01: verkligt FIRE modal avbryter P2 i rum03 vid callback421, age2, phase $52; 64 callback motprov, 37 tidigare förekomster, separat HEALTH XVII #7748362892. Modell-P2 här är en ny föreslagen budgetvarning, inte bevis på att VST-01 åtgärdats.

### 2. Oberoende graf och budgetvillkor
Egen koordinatmodell med 8×6 golvmängd, ray, hazardkontakt, clockwise P1, deflection, P1-stop, eventcount/latch och death-preserve. Inte importerat leverantörens graph eller solver. BFS framåt över femkomponentsstate, omvänd BFS från säkra vinstkanter. Jämförde varje tillstånd och utfall med fryst III-array via tillståndsnycklar, inte enbart totalsummor. Eget oracle matchar 12 384/12 384 stater och 49 536/49 536 utfall inklusive destination, kind, framekostnad, deflection, P1-stop; 0 mismatch, 0 topologisk softlock. Minsta kampanj 138 accepterade glidningar, maximal säker återhämtning 27. En första egen framecost-hypotes +1 på ny gammal lock gav mismatch; korrigerades till den faktiskt frysta locklängden, därefter matchade både oberoende graf och alla direkta JS-frameprov. Ingen produktändring.

|Kvar|Tillstånd utan säker väg inom budget|Andel av 12384|
|---:|---:|---:|
|32|0|0.00%|
|16|2225|17.97%|
|8|8577|69.26%|
|2|12036|97.19%|

Detta är budgetvillkor, inte ett bevis på att spelaren alltid kan undvika utkastning. Ägarens nya designval tillåter villkorad återhämtning. Full budget räcker för minst en säker väg från varje tillstånd. Alla 15 rum och exakta tabeller reproducerade från kalibreringsrådata. Explore75 [64,768,128,168,224,96,96,72,304,1176,144,128,280,208,2848] sum6704; Explore90 sum9600; onebyte sum2603. `graph_results.csv` per rum, `independent_graph.npz` egna state/edge/kind/frame/distance-orakler.

### 3. Rådata, reproduktion och agentskillnader
Hela GLIDE campaign_raw/sensitivity_raw lästa och reducerade oberoende: 55 296 rader (432×128; 30 464+24 832), 28 672 dual cap (1296000 modellframes/100000 kommandon), 26 624 command cap (100000 kommandon; 10^15 framecap). 14 kampanjkolumner, 12 per-room kolumner. Kontroller: accepterade<=kommandon, caps, completion/finalroom, sju per-room-summor exakt; rå/CSV 12+ sammanfattningsfält matchar, 288 parade jämförelser matchar. Leverantörens `selected` i paired_comparison är Explore90, inte ägarens senare Explore75; egna rapporten använder explicit Explore75. 4 608/4 608 rå IV referensrader exakt samma i gemensamma tio kolumner. Fulla gamla timer-referensen inte ny kalibrering. Censor före avslutad transition kan räkna ett accepterat drag; det är medveten capsemantik. Samma rum/death-refresh använder historisk byte-tabell, inte samma Explore75/90-tabell; ingen felaktig kausal jämförelse.

491 520 enkelrumsförsök (307200 holdout +122880 ny calibration +61440 validation), äldre IV 122880 separat. Seedmatriser matchar exakt. 5 censurerade holdout-försök i history-aware 15B (sista grupp), övriga 0. Alla 15 wide/error/Explore75/Explore90-kvantiler rekonstruerade med föreskrivna marginaler och avrundning, 15/15 tabeller matchar. History 35% oracle och annars minst besökt säker granne är inte en människa; den använder exakt distance och säkerhetsinfo, tie break första riktningen. Tidigare holdout återanvänds till q75/q90-kalibrering, inte oberoende validering av just dessa kvantiler. Separata kampanjseeds och våra nya seeds kontrollerar generalisering inom samma syntetiska modell.

Egen Numba-runner på eget graf-oracle, fristående från leverantörens simulator: 2 112 parade kampanjförsök (16 seeds per 132 kombinationer, 11 profiler, 6 policies, 2 caps) matchade 2 112/2 112 exakt alla 14 kolumner. Ytterligare 4 224 nya kampanjer (32 seeds per kombination, seed 1700000+policy_index*10000+trial). 17 280/17 280 enkelrumsförsök (128 per 135 grupper) seed-replay exakt alla fyra kolumner. All egen kampanjrådata och summary finns i arkivet; enkelrumsreplay per grupp finns, enskilda sample-rader kan återgenereras exakt med script/seed. Full oberoende omkörning av ALLA 55 296/491 520 är NOT_RUN; råreduktion full, seed-replay avgränsad enligt order. De fem övriga profilerna i leverantörens totalt16 ingår i full råreduktion men inte vår nya seed-replay (antirepeat, timeout_seek, forced_oscillation, password_reset_02/15). Naturlig password-bypass separat kontrollerad.

|Policy|Uniform/nonblocked/hazardaware/intentional death, dual respektive cmd|History-aware win (dual)|History-any-expiry|Mean expiry|Mean replay|
|---|---|---:|---:|---:|---:|
|Untimed|9/65;26/114;15/90;29/121|128|0|0|0|
|Timer75|1/2;3/19;13/94;6/26|128|76|1.117|1.117|
|Timer100|0/7;6/42;15/114;11/39|128|från rå CSV|från rå CSV|från rå CSV|
|Explore75|0/0 samtliga|128|115|2.969|3.484|
|Explore90|0/0 samtliga|128|87|1.078|1.148|
|Onebyte|0/0 samtliga|127|128|20.117|23.438|

Varje utfall av128. 0/128 är inte omöjlighet, Wilson 95% övre gräns ca 2.91% för given modell/cap. Nya seeds: Explore75, alla fyra random/death profiler 0/32 under båda caps; history 32/32 vinst, 31/32 minst en expiry, mean2.96875. Explore75 oracle/noisy/slow/fallible_slow 128/128 vinst, 0/128 expiry, 0/128 varningströskel; learner 128/128, 1/128 expiry, 7/128 varningströskel; fallible learner 128/128, 3/128 expiry, 14/128 varningströskel (Explore90 1/128, onebyte25/128 expiry). History-aware 125/128 varningströskel i Explore75 mot107/128 Explore90 och128/128 onebyte. Median modellminuter history Explore75 56.900, Explore90 58.316, byte89.049; inte faktiska speltider. Explore75 gör aktiv utforskning kostsam men markant mindre än byte. Fresh replay av tidigare klarade rum är en konkret kostnad, inte artificiell väntetid. Naturlig pendling inte utesluten. P1/stone/rörelse oförändrade. Se per-room crossing/replay/expiry och alla råkolumner i respektive fil.

RESET+känt lösenord är verklig refill/bakåtbypass. Naturligt test rum02 med 2 kvar -> RESET -> titel/menu/1908 via riktiga modellinputs -> samma rum med768. Av ägaren uttryckligen accepterad begränsning, inte exploit-frihet. Dödsfall bevarar budget men kan ge bättre startpose; ingen gratis återställning av budget. Avsiktliga oscillationer och lösenordsstrategier är jämförande modeller; 15B-tvådragsreset negativ kontroll bevisar inget om andra resetstrategier.

### 4. Direkta modellprover och transaktionsordning
72/72 första oberoende tests (audit_state.js): alla15 full load, 15×360000 idle frames, 15/15 sista legal win via syntetiskt budgetstartvärde, held/mixed, 14/14 full password inputs, integer 257->256->255 och 1->0 separat, RESET i åtta sub/modes, natural 01 warningmask. Ingen native low-byte borrow test; detta är JS integer. Första FIRE denial i room01 ensamt svagt eftersom ingen kod finns; kompletterat med faktisk password-capable rum02 och sju pending/legacy-fall.

Exhaustive JS driver testade separat varje state/edge från oberoende graf (state-injected pose/count/latch, full budget, faktisk tick/settle). 49 536/49 536 destination/kind, charge, remaining, latch, win/death och frame count match; 0 mismatch. Detta är explicit state injection och modell, inte native controller-reached bevis. Därtill 30 naturligt nåbara, exakta fullbudgetrutter från fresh load utan injection: för ALLA15, vinst på sista legal glidning samt fatal på sista legal glidning. Oberoende DP konstruerade accepted-length paths, JS-driver körde varje neutral/cardinal och settle. Alla30 PASS; death-preserve, 01->01, 15B->14B, färsk budget/latch och korrekt final win före expiry. Extra faktisk FIRE release/repress under varning rum02 PASS (31 totalt i long_state). Full titel->meny->15 rum->14 reveal/code transitions->1200 coda->titel PASS, 138 glidningar, 0 död/expiry. Ytterligare sju fulla natural pending/legacy FIRE cases, deny/held/rearm PASS. Totalt 9 extra transitions inklusive password bypass.

Inte full browser-render/real keyboard audit, inga native input timing eller cycle claims. Modellens `if(false&&g.effect>0...)` döljer gamla visual overlay i båda HTML; ordinarie TIA-musik saknas; protected event lock kvar i modell, presentation inte kvalificerad. FIRE wrapper i play avvisar blandad input och modal vid pending/cue/lock/flight/death; nonplay title/menu/code är ärvd bas, inte full native permutationsproof. Korrekt state ordering bevisar inte P2:s läsbarhet.

### 5. P2 – oberoende motbevis och risknivå
**P2-01: HIGH för avsedd varningsfunktion / konkret modellrisk, inte ny dödlig mekanik.** Room01, full Explore75 budget64. Acceptera S, vänta till idle, neutral, S igen. Samma naturliga kontrollsekvens 64 gånger från fresh load, inga injicerade tillstånd. Alla64 dödliga, fyra triggers och fyra starts exakt vid rem32/16/8/2, startmodellframe1601/2401/2801/3101. Var och en har ENDAST 2 modellframes med warningAge>=0, 30 hidden (6.25% av nominal32f). Efter sista dödsanimation expel korrekt och 01 fresh64. Vid 60Hz är två frames nominellt 33ms, men detta är inte faktisk pixel-/ljudmätning eller mänsklig perception. 33 accepterade S räcker för första varningsmotexemplet; full64 demonstrerar alla fyra. `tick` fortsätter decrement cueLeft under fatal/death medan `warningAge` blir -1, och HTML render loop kan processa flera ticks innan en render; alltså 2 aktiva flags garanterar inte ens 2 visuella bildvisningar. Avsiktlig extremsekvens, inte uppskattad frekvens för normala spelare. Bristningens prioritet är avsiktlig; problemet är att 'cue start' kan betyda nästan ingen exponering av den enda budgetvarningen.

**P2-02: MEDIUM, verifierad fördröjning men ej topologisk blockerare.** Exakt full-budget path (ingen injection) med första gamla event samma glidning som rem32. Room06: threshold frame2298, old effect frame2329, cue start2350 med rem31, delay 52 frames/1 accepted; 10B: threshold24183, event24206, cue24231 rem31, 48 frames/1 accepted. Room11B/12/13/14B/15B gamla locks delay 75/59/81/71/59 frames men 0 accepted delay, rem32 vid onset. Room08 exakt första event på rem32 ej nåbar i independent accepted-length DP med latch/count (inte generellt otestad room08). Första varningens onset i dessa fall lämnar >=31, bättre än worst safe27. Analytisk bounded slutsats för exakt modell: ett gammalt kosmetiskt effect kan skjuta upp start till nästa nonterminal accepted glide, då tail12/14/16 är kortare än minsta flight19, eller fatal clears innan idle. Locks blockerar accept till avslut. Därför första cue start vid rem32 eller31 om fortsatt spel utan vinst/reset; ingen invariant om mänsklig observation. Min gap mellan senare trösklar är6 accepted glides; 32f envelope kan inte normalt ligga aktiv över sex separata flights med min19f. Inga påståenden om universal native timing, inga fullständiga frame/input-history exhaustive scheduler-prover. En eventuell pending drop vid terminal vinst är avsiktligt tillåten.

Raw 2880 warning traces (960 per duration), 32f: 3535 crossings,3488 starts,47 drops; 109234 active flags,2295 hidden flags; max sampled accepted delay1. Viktig ny råreduktion: alla47 drops i vinnande trials, 0 i expiring trials; 41 zero-exposure trials alla vinster i rum01. Min sammanlagd sampled exposure på en expiring visit 68f, men vår naturliga snabbfatal motsekvens visar 8f totalt, alltså leverantörens seedade stressundersökning missar värre fall. Ingen pending kvar vid terminal. Underlagets warning_fast har syntetiskt satt remaining33 och reachable pose; vår witness börjar med full budget. Vi drar inte slutsatsen att samtliga expiring visits har minst 68f eller att varning alltid syns 32f. Omission av start före expiry ej funnen i denna model, visuell utelämning/förkortning bekräftad. Perceptuell tillräcklighet INCONCLUSIVE. Även vid vinst kan varning utebli enligt godkänd prioritet; det är inte ett fel.

**P2-03: MEDIUM konstnärlig risk / owner choice.** Explore75 första budgetvarningen i 02 först efter736 av768 (4.17% kvar); 10B efter1144 av1176 (2.72% kvar); 15B efter2816 av2848 (1.12% kvar). Explore90 2.31%,1.86%,0.76% kvar respektive; byte 12.55% kvar i alla tre. Fyra av sex målmedvetna profiler i 128-seed kampanjer upplever aldrig ENS tröskelcrossing; learner bara7/128, fallible learner14/128. Detta gäller budgetvarningar, inte gamla skyddade P2-intrång. Ta inte bort befintlig visuella/ljudmässiga P2-linje för att prototypen undertrycker den. VST äldre phaseproxy och aktuell budgetcrossing är olika bevis. Ingen ny tidig ambient cue utan ägarbeslut.

Rekommendation till MAIN XI: behåll exakt Explore75 som jämförande bas, inte final implementation gate. Före teknisk auktorisation be ägare välja vilken avvägning som ska gälla vid fatal masking. Minimikrav: specificera synlig cue-exponering separat från threshold/start; tillåt inte att 32f-start räknas som 32f synlighet. Utvärdera deferred/merged kvarvarande cue-exponering på nästa kontrollbara frame medan Bristningen har fortsatt prioritet; ingen gratis refill, ingen lock, ingen synlig räknare, ingen tyst ändring av thresholds. En faktisk garanti om sammanhängande 32 synliga frames under godtycklig snabb fatal input är oförenlig med både fri rörelse och absolut fatal maskning utan ytterligare prioriteringsregel. Ägaren måste avgöra om kort/utebliven varning i det extrema fallet är acceptabel eller om en separat visual arbitration behövs. Behåll 48f kollaps som kandidat, inte native art-PASS. Ingen korrigering implementerad här. Explore90 relevant kontroll för aktiv exploration; byte ej tyst clamp (klart fler expiry/replay); elapsed timer missgynnar uttryckligen accepterad fri betänketid.

### 6. Checkmatris och gränser
|Krav|Resultat|
|---|---|
|Actual GLIDE ZIP SHA/CRC/37 manifest; 9 GitHub part payloads|PASS|
|III/IV Drive ZIP identity CRC/manifest|PASS|
|Live docs, owner order, PR82/88|PASS at intake|
|15 maps / 12384 state / 49536 outcomes / distance counts|PASS|
|49536 frozen JS state-injected transition/frame checks|PASS|
|55296 campaigns, 491520 single-room, 4608 reference, 2880 warning raw summaries|PASS bounded fields and keys|
|288 paired summary rows|PASS|
|Independent replay 2112 campaigns / 17280 single room|PASS exact columns|
|Fresh 4224 campaigns|PASS executed; empirical not proof|
|15 full-budget last win & fatal routes; all15 idle; 14 passwords; title/coda; rearm|PASS model|
|Integer budget boundaries, zero/underflow, preserved death, backward|PASS model|
|P2 first warning reaches rem31/32, old lock precedence|PASS bounded logical/model tests|
|Full 32f visible warning in all play histories|FAIL as a guarantee; natural 2f witness|
|Human perceptual warning adequacy / art|INCONCLUSIVE / NOT_RUN human|
|Earlier P2 visual/music fidelity of HTML|NOT QUALIFIED; intentional suppression confirmed|
|All input/frame scheduler histories and full independent replay of every supplier row|NOT_RUN; bounded proofs/replays only|
|Native resource/timing/RAM/borrow, physical hardware|INCONCLUSIVE / NOT_RUN|
|VST-01 correction|SEPARATE OPEN GATE; not changed|
|Final release / later phases|NOT AUTHORIZED|

Atari resource math only: max2848 requires12 bits (2 RAM bytes), exact table30B; Explore90 max4224 requires13 bits, same two bytes. Onebyte max255 and 15B table, substantial design cost. B3ELF estimated bank reserves331/239/683/4, planning ceilings156/606, no allocation; +8 overscan not permanent budget/guaranteed fit. No new ROM/build/emulator, no RAM overlay or toolchain smoke since explicit SOURCE_ONLY forbids native phase. Existing 69/1184 NOT_RUN and full bus/Stella INCONCLUSIVE remain. No independent product verification, no human accept, no merge/release. Only audit evidence is newly created.

### 7. Reproduction
Python3.13.5, NumPy2.3.5, Numba0.65.1, Node22.16.0. Place exact source ZIPs in a root, extract III/IV/GLIDE into sibling dirs, and extract this audit archive into AUDIT. Do not write to original directories. From AUDIT:
```
python audit.py /path/to/root
python audit_postprocess.py /path/to/root
python independent_campaign.py /path/to/root
python independent_calibration.py /path/to/root
python exact_routes.py
python warning_delay.py
python export_graph.py /path/to/root
node audit_state.js /path/to/root
node exhaustive_state.js /path/to/root
node long_state.js /path/to/root
node warning_delay.js /path/to/root
node transition_extra.js /path/to/root
```
`sha256sum -c MANIFEST.sha256` before regeneration. Scripts produce exact check data and JSON/CSV/NPZ; Python path defaults /mnt/data. `provenance.json` includes original archive hashes and nine actual connector part digest results. Independent campaign row CSV is full 6336 new/replayed rows; full supplier raw remains at frozen source SHA, not duplicated in audit archive. Calibration replay group counts + script deterministically regenerate individual rows. Decisions made independently: exact path-search DP, independent seed subset16 and fresh32, sample128 per calibration group, severity classifications and recommendations, not new canon. One initial graph frame hypothesis and one HTML default assertion corrected in audit harness only. No product file touched. MAIN XI receives this audit and determines next limited step; owner alone authorizes subsequent phases.
