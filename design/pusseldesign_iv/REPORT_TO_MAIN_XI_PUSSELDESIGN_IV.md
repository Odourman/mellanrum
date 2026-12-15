# MELLANRUM – PUSSELDESIGN IV
## INVISIBLE DEADLINE & BACKWARD EXPULSION
2026-12-15 | SOURCE_ONLY | DESIGN_PROPOSAL_WITH_LIMITATIONS | OWNER_ACCEPTANCE_PENDING

### Mandat och identitet
Bindande order: https://github.com/Odourman/mellanrum/issues/87#issuecomment-7748650664. Lästa AGENTS och aktuella avsnitt i DECISIONS, CURRENT_PROJECT_STATE, SOURCE_REGISTRY samt tidigare oberoende PUSSEL LOGIK (#7716044653, #7716159712), HEALTH XVII och VST. Arbetsorder har företräde inom detta avgränsade försök; Revision III förblir vald canon tills nytt ägarbeslut. Ingen produktändring, ROM, build, emulator, merge, release eller senare fas. PR82 draft 2a4807612b193496eb534669199ce20634f63d70, PR88 draft 89772b524f2920eff055fe9b687c61e409ff5da5 vid läsning.

Faktiska nedladdade arkiv, SHA256 och ZIP CRC kontrollerade:
- Revision III: f1b4f6d3fdac6d6219f49cdb77f9eb70084d0dc0; ZIP 6426416 B, 48f56ec184c3ed65426c41553d9804dd3f23ba0e98a37601d91b1cd58c01cd2b; 37/37 manifest. Drive https://drive.google.com/file/d/1BrWMvJib91RFLRO6QzzQMgO1VmgO8fvo/view
- VST B3ELF: 94472733 B, ccc6cf0e2c61acddac7d7badf9c0e4c26bdad5445f844003d6cddf7a5ac5ef68. Drive https://drive.google.com/drive/folders/1tGGR9_3Pf5NbFaqe4CSqtWnHwZ26qRBV
- HEALTH XVII source: 291895 B, 79a7bd55cd08803386a2d637f0f3955db5fd677dd0065bcb2ff606f507ff0bbf; faktiska frysta B3ELF-ROM-bytes SHA256 8eb22ad887a73e3bb844cc5e916793b270a59e4588e4a03743fd5b74a302c1dd. Drive https://drive.google.com/drive/folders/1FeQ7uP-In_a4UediCacmjt0TrJgT-wdu. GitHub HEALTH-rapportref gav 404; actual Drive source och handoff användes. Ingen full oberoende audit ZIP nedladdad i IV.

### Rekommendation
Första kandidat: bakåt ett rum vid tidsutgång, bevarad budget vid Bristningens död, fresh canonical start och full tidsbudget i mottagarrummet. Rum 01 startas om i sig självt. Rum 15B skickar till 14B, inte coda. Ingen förflyttning av kartobjekt. Inga frivilliga FIRE-omstarter. RESET är fortfarande fysisk omstart till titel. Lösenord fungerar som tidigare, med ny budget; ett känt bypass som inte får döljas. Ingen förändring av lösenord föreslås. Ingen timer eller siffra i spelarläget, ej heller på lösenordsskärmen. Klocka löper i play inklusive glidning, lock, held/blocked och aktuell FIRE-modal; paus under terminal dödsanimation, utkastning, reveal/code mellan rum, titel, coda. Modal nekas under P2/lock/flight; om P2 börjar under modal, stäng den utan att frysa tiden; ny neutral och FIRE behövs. Mixed FIRE ignoreras som riktning. Verklig landning på stenen på sista tick vinner; verklig dödskontakt samma tick har företräde och utkastning sker efter dödsanimation om budgeten är slut; glidning som inte har avslutats avbryts. Ny 48f P2-kollaps vid utgång är inte Bristning, ger ingen död. P2 får inga logiska faroceller.

### Individuella tidsbudgetar
60 nominal frames/s, inte mätning av faktisk oscillator. Huvudförslaget är 75 % av generös kalibreringsbudget. Kalibreringen tar 99,5-percentilen över fyra simulerade aktörsmodeller, avrundad uppåt till 30s med golv 180s (300s i 02/04/15B). Val av 75 %, golv, tankefördelningar och varningsmönster är mina designhypoteser, inte canon eller mänsklig acceptans.

|Rum|Huvudtid (s)|Frames|Generös (s)|Min glid|Max återhämtning|Varningar: återstår (s)|
|---|---:|---:|---:|---:|---:|---|
|01|135|8100|180|1|1|47.25, 25.98, 12.75, 5.18, 1.55|
|02|1350|81000|1800|2|26|90.00, 49.50, 24.30, 9.90, 2.97|
|03|607.5|36450|810|4|14|90.00, 49.50, 24.30, 9.90, 2.97|
|04|540|32400|720|5|25|90.00, 49.50, 24.30, 9.90, 2.97|
|05|765|45900|1020|6|18|90.00, 49.50, 24.30, 9.90, 2.97|
|06|315|18900|420|7|22|90.00, 49.50, 24.30, 9.90, 2.97|
|07B|472.5|28350|630|10|18|90.00, 49.50, 24.30, 9.90, 2.97|
|08|315|18900|420|9|13|90.00, 49.50, 24.30, 9.90, 2.97|
|09|1080|64800|1440|10|16|90.00, 49.50, 24.30, 9.90, 2.97|
|10B|1125|67500|1500|12|19|90.00, 49.50, 24.30, 9.90, 2.97|
|11B|630|37800|840|12|17|90.00, 49.50, 24.30, 9.90, 2.97|
|12|630|37800|840|13|19|90.00, 49.50, 24.30, 9.90, 2.97|
|13|1237.5|74250|1650|16|24|90.00, 49.50, 24.30, 9.90, 2.97|
|14B|855|51300|1140|15|25|90.00, 49.50, 24.30, 9.90, 2.97|
|15B|1575|94500|2100|16|27|90.00, 49.50, 24.30, 9.90, 2.97|

Varningsfönster: L=min(5400 frames, floor(0.35*budget)), start vid återstående floor(L*q) för q=1, .55, .27, .11, .033. Varje varning 24f (0.4s), max fem, högst 120f per försök. Inga ständiga kosmetiska varningar; behåll gamla händelsers logiska lock men pröva ny schematisk P2-overlay som enda synliga tidsbrist. Ingen ny lock eller artificiell väntan. Högsta teoretiska duty cycle 1.48 % i 01 och 0.127 % i 15B vid hela budgeten. Faktisk visuell TIA-fidelitet, audiovisuell cue-arbitration och perceptuell tillräcklighet måste granskas separat; HTML approximerar den starka FRACTURE + FRY-grupperosionen, har inte native grafik eller musik. Gamla cue- och musikregler är skyddade för framtida native prövning, inte omskrivna här.

### Matematik och observationer
Exakta III-grafer återanvända, inga kartändringar. Omvänd BFS över säker graf matchar arkivets samtliga 12384 tillstånd och 49536 riktade kommandon. 138 minsta glidningar, maximal återhämtning 27, blockerad = självövergång, Bristning = latch-bevarande reset. Tidslös lösbarhet gäller topologin, inte godtyckliga kvarvarande tidsbudgetar. recovery_slack.csv visar andel och antal tillstånd med otillräcklig budget vid 0/4/8 sekunders extra beslutstid. Tidsgräns inför en avsiktlig ny risk, inte ett grafbevis om garanterad tidslösning.

Historiskt rum02: exakt reproduktion 512/512 rader per policy från gamla arkivets funktion och seed. Utan timer 6741.898 medel kommandon (329 censurerade), 75s reset 229.8125 (0 censurerade), 16 glidbudget 49.4805 (0). Reproducerad gammal kalibreringsregel från tidigare rådata: FAIL i 02/03/09/10B/15B. Inte omkörning av hela historiska studiearkivet.

VST: faktiska 262-scanline trace-rader. Matchade 202 av 202 identifierade säkra glidningar (183 säkra ej terminala, 19 vinster) mot III slutposition och rörelsetid; två modellframes extra för release/press. 1 fatal trace inte säker-matchad. VST totalt rapporterade 226 accepterade; detta är bounded jämförelse, inte all trace-verifikation. Normal speltid definieras pre/post mode=0, raster262, inga death/contact/won-rader. Published phase>=64 i full guided route upptar 52.4–74.4 % i 03–15B; 01/02 0. Medianepisoder 32–48f, max48f. Held och target_fire jämförs separat; VST-01 har faktisk modal P2-frysning. Published phase är proxy för presentation (renderlag möjlig), inte pixelklassificering eller exakt ljudmätning. Guidade speltider är inte mänskliga tanketider. Föreslagen duty cycle är avsevärt lägre än native observerad. Se native_* CSV.

### Simuleringar
122880 kalibreringsförsök (15 rum × 4 aktörer × 2048), 12288 kompletta kampanjförsök (8 policies × 12 aktörer × 128 seeds), samt 1536 historiska omkörningar. Kalibrering använder samma arkivgraf/kostnad med syntetisk tanketid, inklusive långa pauser, brus och lärande. Kampanj simulering med faktisk progression/bakåt, ny visit count, separata per-room counters, historikaktör, intentional_death, timeout_seek, forced_oscillation. Inga rumssummor ersätter kampanj. Cap 6h (1296000 frames) och 100000 kommandon, redovisa censurerade som sådana, inte permanent omöjlighet. Parade seeds per agent men divergerande slumpströmmar vid olika händelser. 128 kampanjer per kombination: första försök med 512 avbröts efter tre policies, därefter fullständig omkörning 128 med korrigerad cap/latch. Inga automatiska mänskliga slutsatser. Modal/RESET/coda/passwords är separata deterministiska modelltester och policyanalys, ej Monte Carlo; automatisk fortsatt kampanj efter 30f reveal, även sista vinsten +30f (coda-tid ej modellerad i kampanj). Upprepade expiry-måttet räknar återfall i samma rum, inte nödvändigtvis direkt pendling; forced_oscillation testar avsiktlig fastlåsning mellan 01/02. En ny expulsion kan också skapa naturlig replaykostnad.

|Policy|Långsam klar/128|Långsam ≥1 utkastning|Lärande klar/128|Lärande ≥1 utkastning|Hazardaware klar/128|Intentional death klar/128|Nonblocked klar/128|Uniform klar/128|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|untimed|128|0.0%|128|0.0%|15|29|26|9|
|same_room_reset|128|3.1%|128|10.9%|31|30|27|11|
|backward_preserve|128|3.1%|128|10.9%|15|11|6|0|
|backward_death_refresh|128|3.1%|128|10.9%|15|30|33|10|
|backward_75pct|128|25.0%|128|33.6%|13|6|3|1|
|backward_125pct|128|0.8%|128|3.9%|21|11|9|5|
|backward_50pct_floor|128|74.2%|128|86.7%|3|1|0|0|
|backward_40pct_floor|128|91.4%|128|96.1%|1|2|0|0|

Huvudförslag: 128/128 för oracle, noisy_regular, slow_purposeful, learner. Långsam median 59.59 min och lärande 67.65 min; minst en utkastning 25.0 % respektive 33.6 %, i genomsnitt 0.297 respektive 0.414 replay. 128/128 Wilson 95 % CI ca 97.1–100 %. Uniform 1/128, nonblocked 3/128, hazardaware 13/128 (untimed 15/128, same-room 31/128). Intentional death 6/128 mot 29/128 untimed. Vid full generös backward preserve 11/128 intentional_death, death refresh 30/128: budgetpåfyllning genom död är exploaterbar. History aware klarar 128/128 även huvudförslag med 59.4 % minst en expiry; ingen garanti att varje agent försämras. Forced oscillation 0/128, medel 15 replay: möjlig avsiktlig pendling, inte automatisk idle-vinst. Naturlig pendling begränsas av mycket generösa budgets men kan inte matematiskt elimineras utan ytterligare regel. Huvudförslag 75 % ger påtaglig men inte dominerande risk i modellerna. 100 % ger betydligt färre utkastningar, lämplig alternativkandidat vid användarprov. 50/40 % ger stor risk för långsam aktör, rekommenderas inte. Ingen universell anti-slumpgaranti; exakta agentresultat, p90, CI, censur, omspel, död och max room i campaign_summary.csv och rådata. En människa kan vara både snabbare och mycket långsammare än modellerna.

### Prototyp
MELLANRUM_IV_PLAYER.html = separat spelarsida, ingen timer/analyst DOM, all 15 rooms. MELLANRUM_IV_ANALYST.html = separate policy/budget/rum/test demonstrations. Båda fristående HTML utan nätverksberoende, tangentbord och touch. Analytikervyn erbjuder 75/100/125 % och policy, inte alla 50/40 experiment. Rumshopp i analyst är testfunktion, inte produktregel. JavaScript-källan kan naturligtvis inspekteras av spelaren, avsikten är osynlig UI, inte hemlig data. Modelltest 71/71, Chromium 18/18 kontroller med exakta HTML-bytes inlästa via set_content (file:// blockerades av miljöpolicy), verkliga tangenttryck, modal, demoutkastning och gränsfall, inga JS errors eller HTTP requests. Inte oberoende specialistverifikation. Fullt mänskligt spel, native video/audio, fysisk hårdvara NOT_RUN.

### Teknisk begränsning
Ingen RAM/ROM tilldelas. Högsta huvudbudget 94500f (full 126000f) kräver minst 17-bitars frame counter; 4f tick ger 23625 huvud, 31500 full, 16 bit men oberoende divider behövs. Inte återanvänd musicParity ($B9), den är kopplad till P2/audio och fryser i modal. $B3/$B6 codeHigh/Low och $B4/$B5 coda-variabler är möjliga overlays endast efter full livstids- och resetbevis. Ingen extra RAM. 15×2 bytes budgettabell, eventuell 150B 5×15×2 varningstabell eller beräkning; bank2 endast efter separat kvalificering. B3ELF resursbild bank0 331 skyddad, bank1 239 (156 planeringsmax), bank2 683 (606 planeringsmax), bank3 4 skyddad. +8 overscan är planeringsgräns, ingen mätt kostnad; även naive decrement/branch kan överskrida. Native timing, raster, stack, bank, audio, minnesöverlapp INCONCLUSIVE. Ingen ny emulator/ROM/build, inget nytt smoke test: toolchain används inte för SOURCE_ONLY Python/JS/HTML. VST-01 är separat blockerare, inte löst genom detta modellförslag.

### Reproduktion
Unzip III archive into III_DIR and VST timeline archive into VST_DIR. Python 3 + numpy,numba,pandas; Node; Playwright Chromium. In this directory:
```
python study_iv.py III_DIR
python additional_checks.py III_DIR
python native_analysis.py III_DIR VST_DIR
python build_prototype.py III_DIR
node test_model.js
python browser_test.py
sha256sum -c MANIFEST.sha256
```
Re-running simulation may take minutes. iv_raw.npz includes seeds, calibration rows [frames, attempts, win], campaign raw [completed, elapsed_frames, commands, deaths, expiry, replays, wins, max_room, repeat_expiry_same_room, final_room] and per-room matrices. See script for exact distributions. The manifest checks delivered files before regenerating (browser screenshots may differ with viewport timing). All raw data, source, table, models, bounded browser tests included. No hidden product patch.

### Next gate
MAIN review, owner chooses 75/100% or new calibration after human playtest, decide remaining edge rules, then separately authorize PUSSEL LOGIK and HEALTH if needed. No later implementation automatically. The proposed timer has NOT been adopted as canon. Historical 69/1184 NOT_RUN and native full Stella/exhaustive dummy bus INCONCLUSIVE remain.
