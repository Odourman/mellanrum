# MAIN IX – FINAL PUZZLE REVISION / SOURCE_ONLY
2026-12-14 | GAME DESIGN / PUSSELDESIGN | MELLANRUM: SKOGEN SOM LYSSNAR

## Beslut och rekommendation
DESIGN_READY_FOR_HUMAN_REVIEW. Åtta startrevisioner, sju rum behålls. Prioritering: avsiktlig variation, fler konsekvensbärande val, inte maximal speltid. Ingen ROM-implementation, produktintegration, merge eller release. A1C är orörd. Ägaren måste godkänna designen innan separat ROM-order. Att hela grafen är återhämtningsbar är inte ett bevis om mänsklig svårighetsgrad eller native timing.

## Auktoritet och versionsbindning
Issue #87 och användarens nya source-only-mandat styr. Exakt källcommit `37d611642f0f6aff39724f3028f91d7220c7ca31`, ROM 16384 byte, NTSC F6, SHA256 `74a2f4a2cfee616debcfbe57ecb72aea5944d0a249cf9c3e26c0d89885de7390`. ROM hämtad från Drive och hashkontrollerad. Baseline tabeller dekodade från faktiska bytes, jämförda med källtabeller och 10B34-oraklet. Orakel-ZIP SHA256 `58d98ef91393e4475c6efafb329de735ef40afbdcec37852fd2eeffe79ac8002`. PR82 draft/unmerged på live HEAD `2a4807612b193496eb534669199ce20634f63d70` är historisk referens, inte A1C. AGENTS, beslut/status/register kontrollerade som navigering. Ingen Memory som canon.

- [Bindande order](https://github.com/Odourman/mellanrum/blob/4e9d465ebf18d5e4dd2ef3e53657ea5eaa6c620b/docs/MAIN_IX_FINAL_PUZZLE_REVISION_ORDER_2026-12-14.md)
- [A1C source](https://github.com/Odourman/mellanrum/tree/37d611642f0f6aff39724f3028f91d7220c7ca31/experiments/health_xiv_a_seam01_20261214/candidate)
- [A1C ROM](https://drive.google.com/file/d/1yMkU4To9xSckcR5GMcc8S3WzCqxfyVxB/view)
- [10B34-orakel](https://drive.google.com/file/d/1bCYBaxUm_pcZWzod6-9Re3I-h6F_HY78/view)
- [MAIN VIII researchorder](https://github.com/Odourman/mellanrum/blob/1fb43f17b7c02442c41c6fb7d5d9842980f13fb5/docs/MAIN_VIII_PRESENCE_REVISION_DESIGN_FEASIBILITY_ORDER_2026-12-13.md)
- [XV-B ledger](https://github.com/Odourman/mellanrum/blob/0dc138c6466cdc7e9dd95ef2d1abb2d1b49d0bc9/reports/health_xv_b_bank2_20261214/RESOURCE_LEDGER.json) och [MAIN IX intake](https://github.com/Odourman/mellanrum/issues/86#issuecomment-7711250761).

## Spelmodell
Tillstånd (uggla, P1, heading) på 8×6. Ugglan glider tills kant/träd/nuvarande P1. Bristningens cell är fatal vid första inträde, även vid passage; P1 får stå på faran och skärma den. Stenen kräver slutlig landning; passering räcker inte. Efter säker glidning rör sig P1 exakt ett steg, med medurs fallback, aldrig in i ugglans nya cell. Deflektion jämför P1-pose mot patrull utan ugglan. Blockerad/idle input flyttar inget. Ingen slump, tidspress, poäng, vapen eller ny mekanik. Grafen har terminal vinst, fatal kontakt som separat utfall; inga döds-/resetkanter används i reverserad återhämtningsgraf. Alla fyra riktningar prövas från varje nåbart tillstånd. Full ray bevaras även vid fatal; kontakt före patrull. Kortaste säkra väg med omvänd BFS; räknar alla kortaste vägar; 0/1-minkostnad för P1-stopp/deflektion över ALLA vinnande vägar. Avledning före vinst är separat från sista rörelsen. Eventgrafen förstärks med (räknare,latch); fatal-reset och baseline FIRE tillåts endast för framåtnåbarhet. Alla händelsevägar med latch osatt till vinst kontrollerade. Timingmodell separat från native.

## Konstnärlig princip
Den konstruktiva Närvaron skall ibland vara hinder, ibland den förutsättning som gör landning möjlig. Ugglan kan inte bestämma exakt var den stannar. Att tillfälligt gå bort från stenen, läsa skogens negativa ytor och orsaka avledning gör problemet till indirekt handling i stället för normal nyckel/lås-design. Akt I introducerar och kombinerar; akt II fördjupar kausalitet, passage kontra landning och minskar tom pendling; akt III låter intrång och flera beroenden kulminera. Behåll statiska terrängsilhuetter, grå sten, U3, två Närvaror, Bristningen C, UP-Ccompact, SEAM01/02/03, DYAD11 960 tuples, befintliga faser/musik/avslutning. Ingen ny rendering/ljud. Tidigare estetisk forskning används som riktning, inte som verifierad mänsklig effekt. Ingen ny grafisk eller auditiv uppfinning i detta uppdrag.

## Jämförelse
| Mått | A1C | Förslag |
|---|---:|---:|
| Kortaste kampanj i giltiga drag |133|133|
| Nåbara poses inklusive terminaler |11786|11769|
| Fyra riktade utfall per pose |47144|47076|
| Säkert nåbara återvändsgränder |0|0|
| Nåbara eventförstärkta tillstånd |13044|13035|
| Event bypass i åtta trigger-rum |0|0|
| Säkra öppningsval (summa) |35|45|
| Fatala öppningsval (summa) |3|2|
| Icke-deflekterande pendelreturer på deterministisk kortaste väg |11|3|
| Referensvägsdrag med flera säkra val |121|126|
| Referensvägsdrag med endast ett optimalt val |108|113|
| Summa minsta P1-stopp över alla vinnande vägar |18|20|
| Summa minsta avledningar före vinst |11|12|
| Värsta återhämtning, något rum |27|27|
| Fatala utfall |1064|1067|
| Stenpassager utan vinst |1644|1641|
| P1 skärmar annars korsad farocell |18|18|
| Rum lösbara utan P1 |0|0|

Kortaste drag per akt är 18/45/70; bevaras. Förbättringen är främst strukturell, inte ett bevis om högre svårighetsgrad. Pendelretur betyder att ugglan återvänder till positionen två drag tidigare utan deflektion i något av de två dragen; P1-tillstånd kan ändå ha ändrats. Det är en proxy för repetitivitet, inte ett bevis att draget är betydelselöst. 114 riktade säkra kanter deltar i tvådragscykler i vardera kampanj. Dessa är tillåtna, men ingen tvingas stanna där. Samma max återhämtning per rum. 02 har trots enkel öppning en 26-drag lång värsta återhämtning; den risken för nybörjare kvarstår. 08 förlorar två öppningar men vinner obligatorisk avledning och två stopp; 15 har kvar två pendelreturer för att skydda final. Ingen geometrioptimering utöver startsökning: detta kan lämna kvalitetsvinster otestade. Alternativa designer och rådata finns i kandidattabellerna.

| Rum | A1C start → förslag | L | A1C pendel → förslag | Rekommendation |
|---|---|---:|---:|---|
|01|[0, 4, 0] → [0, 4, 0]|1|0→0|Behåll|
|02|[0, 14, 2] → [0, 14, 2]|2|0→0|Behåll|
|03|[14, 28, 3] → [14, 28, 3]|4|0→0|Behåll|
|04|[0, 4, 0] → [40, 47, 0]|5|0→0|Revidera|
|05|[7, 3, 3] → [12, 3, 3]|6|0→0|Revidera|
|06|[15, 7, 1] → [11, 7, 1]|7|0→0|Revidera|
|07B|[28, 5, 2] → [28, 5, 2]|8|0→0|Behåll|
|08|[38, 28, 0] → [47, 28, 0]|9|1→1|Revidera|
|09|[31, 39, 0] → [18, 42, 0]|10|1→0|Revidera|
|10B|[2, 37, 3] → [4, 28, 3]|11|5→0|Revidera|
|11B|[17, 16, 2] → [17, 16, 2]|12|0→0|Behåll|
|12|[26, 0, 1] → [26, 0, 1]|13|0→0|Behåll|
|13|[12, 23, 3] → [17, 19, 3]|14|2→0|Revidera|
|14B|[5, 44, 3] → [10, 40, 0]|15|0→0|Revidera|
|15B|[26, 45, 3] → [26, 45, 3]|16|2→2|Behåll|

## Hastighet och tidigare 12-regelstudie
A1C återanalys av 12 logiska varianter, 431736 riktade utfall. Resultaten reproducerar MAIN VIII:s tidigare studie. Fast tvåsteg och adaptiva dubbelsteg kan skapa säkra återvändsgränder; behåll ett steg. Grafisk animation (4 horisontella/8 vertikala bildrutor inom 11-fas) är en separat dimension. Ett förslag om kortare visuell förflyttning eller ändrad interpolation måste separat kvalificeras mot SEAM och tajmning, rekommenderas inte här. Ingen rörelse- eller eventhastighet ändras.

| Regel | Lösbara rum | Alla säkra återhämtningsbara rum | Döda tillstånd |
|---|---:|---:|---:|
|1|15|15|0|
|2|7|5|2381|
|3|13|10|1066|
|4|6|5|1660|
|ge2|14|12|898|
|ge3|15|12|140|
|ge4|15|13|142|
|ge5|15|12|136|
|le1|15|14|28|
|le2|14|10|300|
|horizontal|15|12|6|
|vertical|15|14|244|

## Startsökning och kvalificering
64 832 tillåtna startkombinationer på befintlig geometri i 12 rum (01/02/15 undantagna för introduktion/final), 58 022 uppfyller säker återhämtning; 46 813 passerar screening för gamla händelser. Kandidater rankas med heuristik, kortaste väg, minsta P1-beroende, öppningar, pendling, farlig öppning och förändringskostnad; ingen ansats till global estetisk optimalitet. Utvalda 15 slutkartor analyseras på nytt från exakt start, inklusive eventgraf. 47 144 av 47 144 baselinekanter jämförda mot tidigare orakel på tillstånd, riktad typ, ray, deflektion, kontakt och distans. Python-graf och separat JS-transkription: 94 220/94 220 kanter överens; 93 588 icke-terminala frame-edge prov, 2 131 fatala, 36 185 blockerade, 55 272 säkra, 266 route-omissions, 1 080 000 idleframes, 240 rumsvinster (alla 15 suffixer per kampanj), 28 kodinmatningar, 210 kodvisningar, 30 codor, 8 FIRE/RESET-fall och två ogiltiga koder. Browser Chromium 144.0.7559.96: keyboard, pointer, kod 9271, kodvisning 1908, kampanjbyte, debug, noll externa requests/fel. `file://` blockerades av miljöpolicy; exakt HTML laddades med set_content. Ingen mänsklig blindtest eller native verifiering. Frame-modellen approximerar presentation, inte TIA, musikfas eller full 6507-instruktionsspår. Idle 36k per room per variant; blockerade drag och utelämnade drag vinner inte. Alla bevis och reproducerbara vägar finns i JSON/CSV. 8 gamla events: 06 deflect18/tail12; 08 tredje settle24/tail14; 10B deflect30/tail16; 11B deflect36 lock; 12 fjärde settle24 lock; 13/14B/15B deflect42/48/36 lock. Ingen eventbypass; grafen behandlar lock som ändlig inputspärr, inte väntetid som lösning. Sustained Presence fortsätter i presentation enligt extraherade tabeller; ingen ny logik. Death36 kvar, eventlatch kvar efter faktisk död. Coda 1200f och reveal30f kvar. FRI skyddad i ROM, ej separat HTML-läge.

## Kontrollpolicy (separat uttryckligt designbeslut)
A1C fresh FIRE startar om rummet (även under flight och lock före kontakt); föreslaget FIRE är no-op vad gäller omstart, men ordinarie frame-tick fortgår. Specifikation: befintlig JMP Restart i FreshFire spelgren föreslås rikta till Tick; lockgren till LockCount. Samma instruktionslängd, ingen ny RAM eller branch-layout; bevara RESET/menu/kod/next, fatal prioritetsordning, death36 och eventlatch. Detta är inte implementerad kod. Godkänn eller avvisa separat från kartorna. Kartorna fungerar även med A1C FIRE. Lösenord oförändrade: 1908 1392 2719 9038 9180 9702 2091 3809 1820 3082 8290 8029 2930 9271.

## Resursbudget
14 befintliga tabellbytes ersätts (MapOwl/MapShade/MapDir), exakt fysisk byteadress och gamla/nya värden i resource_ledger.json. 3 ytterligare operandbytes för föreslagen kontrollpolicy. Nettonytt ROM 0; permanent RAM 0; nya bankväxlingar 0; ingen kartgeometri eller rendererkod ändras. Bank0 skyddad 331; bank1 339 kvalificerad reserv, max256 ny och83 hold; bank2 815 sammanhängande FC64–FF92 plus13 disjunkt, max751 ny och64 hold (595 vid FD00 page-alignment); bank3 4 hold. Alla lämnas oanvända. Native timing NOT_RUN: inga nya VBLANK/top/visible instruktioner eller gateways planerade; overscan +8 är mål, inte uppmätt. FreshFire→Tick kan göra ett annat arbete på samma frame än A1C restart, och lock→LockCount behöver jämföras med existerande path. Kvalificera konservativa post-INTIM-marginaler 16/34/29→16/34/≥21 och 262/76 innan acceptans. Ingen ny ROM, assemblertest eller emulatorkörning i uppdraget.

## Teknisk överlämning och framtida acceptans
1. MAIN och ägare granskar HTML blindtest i båda lägen. Logga första lösning, återhämtningar, antal meningsfulla beslut, observerad P1-hjälp, upplevd repetition och förståelse av faran. Utvärdera 02:s återhämtning, 08:s koncentrerade öppning, 10B:s förbättring, 13/14B, 15B. Om samma problem upplevs: öppna separat designrevision för geometri, inte ändra motor reflexmässigt.
2. Vid separat auktorisation: exakt A1C source/ROM verify, patch endast allowlist i resource_ledger.json. Förslagets JSON är normerande, inga andra positioner eller lösenord. DASM native med aktuell godkänd gemensam toolchain och faktisk SMOKE_PASS. Bytejämförelse mot A1C för samtliga banker, bevara musik/renderer/coda/FRI, exakt 16384. Om assembler förskjuter andra bytes: stoppa och utred.
3. Native positiva traces från alla nya starter och alla 14 lösenord, negativa critical omission, alla fyra riktningar per nåbar state, idle 36000 per rum, fatal landing/pass, skärmning, passage över sten, P1 deflektion, event trigger och latch, lock/reveal/reset/FIRE-ändring. Inmatning med riktiga kontroller, inte debug direkt till vinst. Samma rumsspecifikationer och JS/Python-orakel. Grafens tillståndsinjektion är inte bevis för native reachable controls.
4. Förändrade spelvägar innebär nya positioner, tidpunkter och P1/uggla i bild. Skydda C, UP-Ccompact, A1C seam-beteende, DYAD11, absoluta händelselängder. Jämför samma positioner, rätt fas och samma semantiska events, inte okritiskt gammal bildsekvens. Slutrum 15B orört; matcha terminal pose och motsvarande musik-/framefas vid coda, skydda hela befintliga coda-program. Frame-/bus-/RAM-liveness och 262/76 på nya vägar. Tidigare 69/1184 NOT_RUN; full Stella all-TIA och fysisk bus INCONCLUSIVE. Ny oberoende Verification och Pachinko först efter separat fryst ny kandidat. Fysisk/human acceptans NOT_RUN. Ingen merge/release.

## Reproduktion
Se README, MANIFEST.sha256, JSON/CSV, model.js, analyze.py, search_starts.py, qualify.py, test_model.js, browser_test.py. HTML är självständig, inga bibliotek/nätverk behövs. Käll-ROM och tidigare orakel hämtas från de angivna länkarna, ej inpackade. Begränsning: ingen fullständig simulering av native TIA/timing eller oberoende verifiering; modelldata avsiktligt särskiljda från produktbevis. 
