#!/usr/bin/env python3
"""Regenerate a spoiler-separated SOURCE_ONLY review package from model evidence."""
from design import *
from html import escape
import hashlib
data=read('results/comparison.json'); choices=read('results/selected.json'); intake=read('inputs/intake.json')
sel=read('results/selection.json'); fact=ROOT/'results'
def sw(v):return f'{100*v:.1f} %'
def pack(seq):return ', '.join(f'{chr(65+q%8)}{1+q//8}' for q in seq) or '–'
def avg(rows,key):return sum(r['agent'][key]['win_rate'] for r in rows)/len(rows)
def source_line(sym):
 if sym not in intake['symbols']:return 'saknas'
 return '$'+f'{intake["symbols"][sym]:04X}'
def map_svg(m,label):
 dx=5; dy=9; step=25
 parts=[f'<svg viewBox="0 0 210 163" role="img" aria-label="{escape(label)}" xmlns="http://www.w3.org/2000/svg"><rect width="210" height="163" rx="4" fill="#121712"/>']
 type_names={m['ow'+'l']:('U','#e8f4dc'),m['hunter']:('N'+q.DIR[m['heading']],'#9cd9df'),m['stone']:('S','#ecca83'),m['hazard']:('B','#ef9888')}
 for c in range(48):
  x=dx+c%8*step;y=dy+c//8*step
  ch,fill=type_names.get(c,('▲','#a2c99a') if c in m['trees'] else ('','#75826c'))
  parts.append(f'<rect x="{x}" y="{y}" width="24" height="24" fill="#273225"/><text x="{x+12}" y="{y+17}" fill="{fill}" text-anchor="middle" font-family="DejaVu Sans" font-size="12">{ch}</text>')
 return ''.join(parts)+'</svg>'
roles=[
'Oförändrad introduktion. Provet etablerar hur glid stannar och hur Första Närvaron påverkar rörelsen.',
'Gammal 12 som tidig läsövning: två likvärdiga öppningar, följ spelplanens gränser och hitta en landning på stenen.',
'Gammal 13: första verkliga hypotesprövningen. En lockande geometrisk förkortning är farlig; det lönar sig att planera nästa frihugg.',
'Gammal 14B: skilj en bra öppning från en bra fortsättning. Flera öppningar fungerar, men lokalt målsökande räcker inte.',
'Första nya kontrasten utan P2: bryt mönstret att alltid gå direkt mot stenen; bedöm följden av en säker men dyr avvikelse.',
'Observera P1 både som stopp och som figur som kan avledas. Första slotten där den skyddade P2-händelsen kan presenteras.',
'Riktningsövning: använd en omväg för att etablera inträdeslinjen. Svaga policyers träffar kontrolleras särskilt före låsning.',
'Byt från enkel närhet till framtida landningspunkt. Slotten har kvar sin väntade, icke-dödliga P2-rytm.',
'Rum som medvetet kräver längre horisont än de närmast före. Behåll extra budget och följ upp om upplägget läses som en regel eller som gissning.',
'Riktningsprioritering under hot: lokalt rimliga genvägar får inte ersätta planering. Kräver riktat speltest om visuella heuristiker klarar rummet för lätt.',
'Första slutaktsrummet: kombinera flera säkra förberedelser; felvägen får ha en kostnad men ska inte kräva återspelning av föregående rum.',
'Variationspunkt mellan tätare resonemangspussel. Låt spelaren tillämpa inlärd geometri utan att göra rummet till ett rent andningshål.',
'Analys av startfas och positionering på den bevarade faroraden. Pröva alternativa P1-faser mot samma visade träd.',
'Sista hela prövningen före finalen: läs avledningen med ett senare landningsmål i åtanke, inte bara den närmaste fria linjen.',
'Final utan ny regel. Samma fasta kuliss, sten och Bristning som i den frysta kandidaten; ugglans/P1:s startläge varieras. Codans dynamiska färdiga P1-läge måste fortfarande jämföras native.']
keys=('id','act','kind','threshold','frames','flags','tail','password')
assert choices[0]==base[0]
for i,(a,b) in enumerate(zip(base,choices)):
 assert all(a[t]==b[t] for t in keys)
 assert len(set(b['trees']))==len(b['trees']) and len({b[k] for k in ('owl','hunter','stone','hazard')})==4 and not {b[k] for k in ('owl','hunter','stone','hazard')}&set(b['trees'])
 if 0<i<4:assert all(b[t]==base[i+10][t] for t in geo)
 if i>=4:
  assert b['stone']==a['stone'] and b['hazard']==a['hazard']
  assert (set(b['trees'])^set(a['trees']))<=set(eligible(i))
assert all(choices[14][t]==base[14][t] for t in ('trees','stone','hazard'))
n_search=sum(read(f'results/search_{i:02}.json')['unique'] for i in range(5,16))
validation=read('results/model_validation.json'); stress=read('results/sensitivity.json')
n_rej=sum(sum(v for k,v in read(f'results/search_{i:02}.json')['rejections'].items() if k!='accept') for i in range(5,16))
rows=[];details=[];sp=['# FACIT – öppna inte före blindtest','', 'Riktningsbeteckningar: E öst, S syd, W väst, N norr. Alla lösningar kommer från förslagens modell, inte från emulerad ROM.']
for i,(old,new,I,II,role) in enumerate(zip(base,choices,data['I'],data['II'],roles)):
 k=II['graph']; d=I['graph']; A=II['agent']; 
 rows.append(f"| {i+1:02} | {d['L']} → {k['L']} | {old['budget']} → {new['budget']} | {k['traps']} / {k['retreat']} | {sw(II['exact_uniform'])} | {sw(A['beam3']['win_rate'])} / {sw(A['beam5']['win_rate'])} | {sw(A['learner_4']['win_rate'])} | {len(II['periodic'])} |")
 nrows=II['by_debit']; nbad=sum(z[2] for z in nrows); nobs=sum(z[1] for z in nrows)
 rolestr=role
 details += [f"### Bana {i+1:02}","",rolestr,"",
  f"Startändring: uggla {pack([old['owl']])} → {pack([new['owl']])}, P1 {pack([old['hunter']])}/{q.DIR[old['heading']]} → {pack([new['hunter']])}/{q.DIR[new['heading']]}. Sten: {pack([new['stone']])}. Bristningen: {pack([new['hazard']])}. Träd till: {pack(sorted(set(new['trees'])-set(old['trees'])))}; bort: {pack(sorted(set(old['trees'])-set(new['trees'])))}.",
  f"Modell: {k['states_full']:,} tillstånd, {k['components']} starka komponenter, {k['shortest_traces']:,} kortaste riktningstexter, {k['traps']} betydande säkra felgrenar längs den valda optimala vägen, {k['greedy_traps']} felgrenar som kan locka geografiskt. Förbjuds P1-stopp och dokumenterade avledningar samtidigt blir kortaste vägen {k['p1_avoid'] if k['p1_avoid']>=0 else 'omöjlig'}; tas bara farocellen bort blir den {k['no_hazard'] if k['no_hazard']>=0 else 'omöjlig'}. Ablationerna är diagnostiska kontraster, inte ändringar i spelet.",
  f"Budget {new['budget']}: {new['budget']-k['L']} glid utöver optimal väg; P90 för säker väg från ett modellerat läge är {k['p90']}, max {k['max_recovery']}. Av {nobs:,} distinkta säkra (läge, använda glid)-par saknar {nbad:,} säker väg inom kvarvarande budget. Detta är täckning av möjliga lägen, inte en sannolikhet för en spelare. Vid budgetkollaps föreslås nytt försök här, inte föregående bana.",
  f"Riktat motprov: {len(II['periodic'])}/340 korta periodiska ord når stenen inom budget. Enkla agentresultat: väggföljning {sw(A['wall']['win_rate'])}, visuell heuristik {sw(A['visual']['win_rate'])}, överförd trigramstrategi {sw(A['transfer']['win_rate'])}; inlärd trestegsagent upp till fyra försök {sw(A['learner_4']['win_rate'])}.",
  f"Visuell katalog: flik {i+1:02}. Exakta felgrenar, alternativa lösningar och återhämtningsvittnen ligger i **FACIT.md**.", ""]
 st,rr,E,K,_=graph(new,False); dist,first=q.reverse(E,K)
 _,rs=route(E,K,dist,first); potential=[]
 for j,(s,a) in enumerate(rs):
  for b in range(4):
   if b==a or K[s,b] not in (1,3):continue
   if K[s,b]==3:cost=1;tail=''
   else:cost=1+int(dist[E[s,b]]);tail=route(E,K,dist,first,int(E[s,b]))[0]
   grp=('likvärdig' if cost==dist[s] else f'+{cost-dist[s]} glid')
   potential.append((cost-int(dist[s]),j,b,tail,grp,s))
 alt=sorted((x for x in potential if x[0]==0),key=lambda x:x[1]); bad=sorted((x for x in potential if x[0]>=4),reverse=True)
 sp.extend([f'## Bana {i+1:02}',f'Kortast: `{k["route"]}` ({k["L"]} glid). Föreslagen budget {new["budget"]}.',f'Landningsceller: {pack(k["canonical_cells"])}.',f'Första säkra riktning och total kortaste fortsättning: {k["first_actions"]}.'])
 for tag,lst in (('Likvärdig alternativ fortsättning',alt[:2]),('Rimlig säker felgren och återhämtning',bad[:2])):
  if not lst:sp.append(f'{tag}: ingen sådan på den redovisade rutten.')
  for reg,j,b,tail,grp,s in lst:
   full=k['route'][:j]+q.DIR[b]+tail
   sp.append(f'{tag}, drag {j+1}, uggla i {pack([st[s][0]])}: välj {q.DIR[b]} ({grp}); säker full väg från start `{full}` ({len(full)} glid), ' + ('ryms inom budget' if len(full)<=new['budget'] else 'ryms inte inom budget på denna väg')+'.')
 if II['recovery_witness']:
  x=II['recovery_witness'][0];sp.append(f'Exempel i den fullständiga budgetgrafen: efter {x[0]} använda glid kostar säkra riktningen {x[1]} ett glid och lämnar {x[3]}, men efterföljaren behöver minst {x[2]}. Katalogen gör inte anspråk på att det läget måste inträffa.')
 sp.append('')
write('results/intake_validation.json',{'first_room_data_exact':True,'slot_metadata_exact':True,'donor_geometry_exact':True,'coda_fixed_background_exact':True,'source_rom_unchanged':True,'model_only':True})
hdr=['# MELLANRUM: Puzzle Rebalance II','',
'**SOURCE_ONLY / DESIGNFÖRSLAG / ROM FRYST / EJ NATIVE- ELLER SPELTESTAD.**',
'',
f'Fryst källa `{intake["commit"]}`; ROM SHA-256 `{intake["sha256"]}` ({intake["rom_size"]:,} byte, NTSC F6). Egna avläsningar från den hashmatchade ROM:en bekräftar 15/15 kartdata och budgetar, 14/14 lösenord samt eventtabellerna. Inga ROM-byggen eller produktkodändringar gjordes i detta uppdrag.',
'',
'## Rekommendation',
'Behåll 01 exakt. Låt logiska kartorna 12, 13 och 14B bli nya 02, 03 respektive 04, med mottagarens oförändrade akt-, P2-, musik-, visuella profil- och lösenordsidentitet. Gå vidare med 05–15 som ett granskningsbart designförslag, inte ett godkännande av progressionen. När budgeten tar slut ska samma bana laddas om med full budget. Död, FIRE, sista tillåtna vinnande glid, lösenord och progression får inte få nya sidoeffekter.',
'',
'## Varför den förra kampanjen gick fort',
'Den kortaste verifierade modellvägen genom gamla 01–12 är 98 glid. Under fem minuter betyder högst ungefär 3,06 sekunder per faktiskt glid inklusive pauser och övergångar i ägarens runda, inte en uppmätt tänketid. De äldre uppskattade 4–16 sekunderna per beslutssteg var illustrativa, och den tidigare urvalsfunktionen belönade lokal och grund planeringsframgång. Detta förklarar varför mätningen kunde missa en erfaren spelares visuella läsning; det fastställer inte vilka ledtrådar ägaren faktiskt såg.',
'',
'Gamla 12 har två optimala öppningar, 14 kortaste riktningstexter och kortaste väg 13 glid både med och utan Bristningen; den testade äldre lokala agenten vann 818/1 024. Gamla 13: två kortaste texter, en alternativ första väg kostar +8, hazardablation 14→8 och lokal agent 84/1 024. Gamla 14B har tre optimala öppningar och 32 kortaste texter men lokal agent 10/1 024; faroablation ändrar inte längden 15. Det senare problemet är alltså inte en snäv öppning. Förslagen behåller denna skillnad: tydlig introduktion, sedan en lockande felväg och därefter svårare inre planering. Detta är källgranskade diagnoser, inte nya mänskliga utfall.',
'',
'## Uppmätta modellresultat',
'F = säkert alternativ som kostar minst fyra extra glid längs en vald optimal väg. R = lägen längs samma väg där varje optimal riktning tillfälligt ökar avståndet till stenen. En optimal riktningstext kan ha dolda symmetrier; F/R är inte ett antal mänskliga slutsatser. Slump-procenten är exakt inom den förenklade Markovmodellen: uniforma riktningsval med blockerade självloopar bortkonditionerade och ett glid för död eller säker rörelse. P3/P5 är hold-out-agentutfall, inte människor. 4x är högst fyra försök med inlärning; den räknas inte som första-försöksvinst.',
'',
'| Bana | Kortast I → II | Budget I → II | F / R | Slump | P3 / P5 | Inlärning 4x | Periodiska vinster /340 |','|---|---:|---:|---:|---:|---:|---:|---:|',*rows,'',
'### Aktvis jämförelse',
'| Akt | Tre drag I → II | Fem drag I → II | Visuell I → II |',
'|---|---:|---:|---:|']
for i in range(3):
 H=data['I'][5*i:5*i+5];N=data['II'][5*i:5*i+5]
 hdr.append('| '+str(i+1)+' | '+' | '.join(sw(avg(H,p))+' → '+sw(avg(N,p)) for p in ('beam3','beam5','visual'))+' |')
retries=[r['agent']['learner_4']['win_rate'] for r in data['II']]
stats=[r['graph'] for r in data['II']]
with_p=[i+1 for i,r in enumerate(data['II']) if i>0 and r['periodic']]
riskv=sorted(range(4,15),key=lambda i:data['II'][i]['agent']['beam5']['win_rate'])[:3]
revs=', '.join(f'{i+1:02} (P3 {sw(data["II"][i]["agent"]["beam3"]["win_rate"])}, P5 {sw(data["II"][i]["agent"]["beam5"]["win_rate"])})' for i in riskv)
hdr += ['',f'**Täckning:** {sum(v["states_full"] for v in stats):,} stabila modellägen och {sum(v["edges_full"] for v in stats):,} riktningskanter för förslaget. Alla 15 rum är lösbara; inga stabila säkra återvändsgränder utan budget i den använda modellen. PASS för exakt bevarad bana 01 och bevarad statisk codabakgrund. Inga idle-vinster i rörelsegrafen (ingen input → ingen vinstövergång); detta är inte ett native idle-prov. Periodisk genväg efter introduktionen: {with_p or "ingen i den testade ordlängden"}.',
f'**Risker för ojämnhet:** djupagenten har svagast kalibrering på {revs}. En aktvis trend avgör inte att varje enskilt rum fungerar. Stäm av både tid till första förståelse och om lärandet bär över till nästa bana.',
'',
'## Metod och avgränsningar',
f'Slutomgångens sökbank innehåller {n_search:,} unika geometrier totalt i rum 05–15. {n_rej:,} sorterades bort på hårda eller initiala modellgrindar. Övriga sparas, men endast stratifierade finalister undersöks med dyrare policyer. Första omgången valdes bort: rum 05 hade 26 nödvändiga glid och ett blindt stickprov gav noll vinster för P5; rum 08 släppte igenom periodiska ord. Andra omgången visade svag pacing och rörde codans bakgrund indirekt via 15. Tredje omgången avjämnades i rum 06, 09, 12 och 15 efter mätning; slutproven använder nya seeds. Avvägningarna sparas i selection.json, inklusive val som avsiktligt frångår Paretofronten. Se iterationsmapparna. Exakt lokator per design är slot och seed + id.',
f"Kontrollserien verifierade {validation['raw_rows_checked']:,} råa agentförsök mot sammanställningen. Vid exakt minsta budget vinner optimal agent i alla 15 rum; ett glid mindre räcker aldrig för agentens kortaste väg. Budgetkänslighet kördes med B−8, B och B+8: 90 policyfall × 1 024 försök och exakt slumpanalys för alla 45 rum/budgetfall. Fyra möjliga initiala P1-riktningar per rum undersöktes diagnostiskt; {sum(t['unsafe_recovery_states']>0 for h in stress for t in h['diagnostic_heading_changes'])}/60 gav tillstånd utan säker väg, vilket är en anledning att inte justera startfasen utan ny granskning. Se sensitivity.json; detta är en fasperturbation, inte ett test av realtid eller raster.",
'Den riktade grafen bygger på verkliga spelregler för riktning, glid längs celler, dödlig Bristning, P1-stopp/patrull och återställningsposition. Omvänd BFS ger avstånd, SCC ger attraktorstrukturen, optimerad rekursion räknar kortaste ord. För varje budget följer den fullständiga verifieraren säkra (läge, debiteringar)-par, inklusive sista vinnande glid. Skyddad budgettröskel 32 nås inte genom att föreslå ny straffbudget som svårighetsreglage. Frivillig FIRE används bara för att utvidga grafens tillstånd, inte som en policygenväg. Tids- eller FIRE-serier kan därför inte avskrivas som möjliga ROM-genvägar innan en separat native implementering finns. Tidsupplösta P2- och FIRE-kombinationer, raster- och scanlinekrav är inte simulerade; legacy-eventlatch är en diskret proxy och får inte ersätta native replay.',
'Policyer: uniform, anti-repeat, mål, väggföljning, statisk visuell landningsheuristik, djup 1/3/5 med cell- och dragminne, inlärning över försök, överförd trigram från förra banans lösningsmotiv, optimal. Hypotesproxy är (återbesök × riktning) och betydande säkra felgrenar, inte en full människomodell. Parvisa jämförelser delar utvärderingsseed för respektive rum och strategi. Wilson 95 % redovisas per policy och rum i JSON; gäller bara de definierade försöken. Noll observerade vinster är inte bevis för nollsannolikhet. Olösta inom simulerad horisont markeras i rådata.',
'Pareto: fler fällor/retreat och bättre P1-betydelse kontra lägre enkel-agentvinst, bibehållen djupagentvinst och återhämtning. Front och alternativa kandidat-ID:n sparas per rum. En genomskinlig urvalsheuristik föredrar sedan lagom längd, varierad geometri och försiktig planerarprogression; den påstås inte vara ett objektivt balansbetyg. SAT/MCTS/entropi skulle inte tillföra ett bevis i denna lilla fullständiga graf och användes därför inte som dekorativa mått.',
'',
'## Teknisk risk och framtida kvalificering',
f'- **Bank 1:** MapOwl {source_line("MapOwl")}, MapShade {source_line("MapShade")}, MapDir {source_line("MapDir")}, MapStone {source_line("MapStone")}, Occ {source_line("Occ")}, HazardCell {source_line("HazardCell")}, BudgetLoTable {source_line("BudgetLoTable")}; samtliga föreslagna 8×6-geometrier representeras i befintliga fasta tabellbredder. För 05–15 hålls sten/farocell fasta. Samma-rum-omstart kräver framtida kodändring kring BudgetReload {source_line("BudgetReload")}, inte rumsdata; befintlig StartRoom laddar budget och återställer cue/tillstånd. En lokal gren-/storleksidé är inte en cykelmätning.',
f'- **Bank 3:** PFLeft1Lo {source_line("PFLeft1Lo")}, HazardRows {source_line("HazardRows")}, HazardX {source_line("HazardX")}, HazardStone {source_line("HazardStone")}, StoneRowsG1 {source_line("StoneRowsG1")}. För 05–14 tillåts endast ordinära, befintliga trädmallar, och slot 13–15:s alternativa rasterrader måste speglas där de redan matchar. Donorerna 12/14B har hazardklass för sen ingång, 13 delar farorad med sten. 02–04 måste därför förena donorform med mottagarens konstnärliga profil genom synkroniserade datareferenser och framtida native rasterprov; rätt bankstorlek räcker inte för att bevisa timing.',
f"- **Bankbudget, avgränsad datarevision:** {validation['bank1_candidate_data_touches']} befintliga tabellplatser i bank 1 och högst {validation['bank3_candidate_data_touches_upper_for_listed_tables']} listade platser i bank 3 behöver skrivas om eller granskas; det är inte nya byte. Bank 3-siffran inkluderar reservräkning för alla tre donorkartors sten/faroväljare, inte en uppmätt diff. Framtida byte-, cykel- och bankgränser måste mätas för omstartskoden och renderer.",
'- **Bank 0/2 och RAM:** inget nytt permanent utrymme föreslås. Föreslagen datalayout utökar inte tabellernas längd. Datarepresenterbarhet är inte ett bevis för noll nettobyte efter assembler, RAM-liveness eller maximala rastervägar.',
'- **Coda:** tidig coda visar föregående rums geometri och renderlägen. 15 har identisk fast sten/Bristning/träd och därför ingen föreslagen förändring av dess statiska fond. P1:s slutposition eller animation kan skilja sig genom ändrade startlägen och val; fånga matchande codasektioner i framtida native prov innan godkännande.',
'- **Risk: regelgränser:** prova nollbudget med samtidig död, FIRE, P2, RESET, lösenord, vinst eller sista glid; säkra att död fortsatt håller återstående glid, att samma-rum-omstart verkligen fyller budgeten, samt att inget P2-ljud eller väntesekvens oavsiktligt blir en lösningsförutsättning.',
'- **Risk: konst och läsbarhet:** nya gamla donorkartor ändrar tidiga rums komposition. Modellen bedömer symbolernas logiska lägen, inte faktiskt TIA-utseende. Ingen ny artwork eller färgsättning är auktoriserad.',
'- **Risk: fortsatt agentgap:** registrera nya blindtest på riktig kandidat när separat implementation är auktoriserad. Be om tid till första formulerade hypotes, omförsök, budgetkollapser, felaktiga mentala modeller och vilka rum som känns för lika. Rapportera första genomspelningen utan facit separerad från en andra runda. Rum 02–04, språnget vid 05 och sista 15 har högsta prioritet.',
'',
'## Källor och reproduktion',
'- [Version och leverans I](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7854558026) · [ägarens beslutsnotering](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7869798180) · [tidigare balansrapport](https://github.com/Odourman/mellanrum/blob/ecf627d3e1ce0574cac4b3a222dc79c9bb8679f2/development/puzzle-rebalance-i/results/PUSSEL_OCH_GLIDBUDGET.md).',
'- [Drive-original, fryst ROM](https://drive.google.com/file/d/1qdCumKnFF9zCVwiVGvxihSuoa4wbr20S/view) · [oberoende historisk modellkälla](https://drive.google.com/file/d/1yMwichNDGGgAylfusCYnYB784By9tRGy/view) · [historisk PACHINKO PR82](https://drive.google.com/file/d/1zuy7yzuAhGFwpUiQRK7Gax-hBlZWYezq/view). Historiskt tekniskt godkännande överförs inte.',
'- [AGENTS och källhierarki](https://github.com/Odourman/mellanrum/blob/ecf627d3e1ce0574cac4b3a222dc79c9bb8679f2/AGENTS.md). Projektets huvudgrens CURRENT_PROJECT_STATE är historisk navigation; den exakta kandidatleveransen och det senare ägarbeslutet styr här.',
'- Python + NumPy + SciPy; se REPRODUCERA.md och de separata graferna, seedloggarna och agenttabellerna. En oberoende PACHINKO-fas har inte startats.',
'', '## Rumskort','',*details]
(ROOT/'ANALYS.md').write_text('\n'.join(hdr)+'\n')
(ROOT/'FACIT.md').write_text('\n'.join(sp)+'\n')
head='''<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>MELLANRUM · Rumskatalog II</title><style>body{background:#121712;color:#e3e6dc;font:16px system-ui;max-width:1000px;margin:auto;padding:20px}a{color:#f3cf86}h1{color:#f4dfb2}section{border-top:1px solid #57614f;padding:14px 0}.panels{display:flex;gap:12px;flex-wrap:wrap}figure{margin:0;max-width:min(48%,440px);width:100%}svg{display:block;width:100%}figcaption{color:#ddd3ab;font-size:14px;padding:4px}small{color:#c6c8b7}nav a{display:inline-block;padding:6px}aside{background:#222a20;padding:12px} @media print {body{background:white;color:black}section{break-inside:avoid}h1,figcaption,small{color:#333}a{color:#333}}</style><h1>MELLANRUM · Puzzle Rebalance II</h1><p>Spoilerfri rumskatalog. <strong>Designmodeller, inte Atari-skärmbilder.</strong> Inga rutter, optimala riktningar eller lösenord visas.</p><aside>U = uggla · N + riktning = Första Närvaron · S = sten · B = Bristningen · ▲ = träd. Kartorna visar logiska celler, inte slutlig grafik eller P2:s presentation.</aside><nav>'''
body=[head,' '.join(f'<a href="#r{i:02}">{i:02}</a>' for i in range(1,16)),'</nav>']
for i,(a,b) in enumerate(zip(base,choices),1):
 def panel(m,label):return f'<figure><figcaption>{escape(label)}</figcaption>{map_svg(m,label)}</figure>'
 donor=f' · kartgrund från {b["donor"]}' if 'donor' in b else ''
 body += [f'<section id="r{i:02}"><h2>Bana {i:02} <small>Akt {b["act"]}{donor}</small></h2><div class="panels">'+panel(a,'Fryst Puzzle Rebalance I')+panel(b,'Designförslag II')+f'</div><p>Glidbudget: {a["budget"]} → {b["budget"]}.</p></section>']
(ROOT/'RUMSKATALOG.html').write_text('\n'.join(body+['</html>'])+'\n')
print('REPORT OK',n_search,sum(v['states_full'] for v in stats),revs)
