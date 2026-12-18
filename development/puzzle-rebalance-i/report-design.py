#!/usr/bin/env python3
"""Generate a model-and-native comparison with explicit playtime assumptions."""
import importlib.util,json,pathlib,sys,numpy as np
P=pathlib.Path
root,ind,baseline,candidate,out=map(P,sys.argv[1:])
def load(p):return json.loads(p.read_text())
spec=importlib.util.spec_from_file_location('graph',ind/'independent_graph.py');q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
old=load(root/'baseline.json');new=load(root/'selected.json');ag=load(root/'agent-report.json')
bv=load(baseline/'campaign.json');nv=load(candidate/'campaign.json')
def obs(m):
 ss,row,E,K,_=q.build(m,event=True,fire=True);d,_=q.reverse(E,K)
 assert not (d<0).any()
 alt=[]
 for a in range(4):
  k=K[0,a]
  if k==1:alt.append([q.DIR[a],int(d[E[0,a]])+1])
  elif k==3:alt.append([q.DIR[a],1])
 ways=[0]*len(ss)
 for i in np.argsort(d):
  ways[i]=sum(1 if K[i,a]==3 and d[i]==1 else ways[E[i,a]] if K[i,a]==1 and d[E[i,a]]==d[i]-1 else 0 for a in range(4))
 nohaz=q.build(dict(m,hazard=-1),event=True,fire=True);dr,_=q.reverse(nohaz[2],nohaz[3])
 return {'safe_states':len(ss),'tested_edges':len(ss)*4,'optimal_alternatives':ways[0],'safe_first_moves':alt,'shortest':int(d[0]),'recovery_p90':float(np.percentile(d,90)),'worst_recovery':int(d.max()),'shortest_without_hazard':int(dr[0]),'event_bypass_edges':sum(int(np.count_nonzero(K[i]==3)) for i,s in enumerate(ss) if not s[-1]) if m['kind'] else None,'safe_dead_ends':int((d<0).sum()),'fatal_edges':int((K==2).sum()),'blocked_edges':int((K==0).sum())}
def cell(v):return f'{chr(65+v%8)}{1+v//8}'
p=lambda d:f'{100*d:.1f} %'
header=['# MELLANRUM: 15 omarbetade kampanjpussel','','Budgetarna är individuella: kortaste säkra lösning, återhämtning och planerings-/utforskningsmarginal. De behåller den första tröskeln på 32 nåbar. Gamla kartor och revisioner är frysta.','', '| Rum | Glidbudget förr → nu | Kortaste säkra förr → nu | Slump förr → nu | Planerare nu | Återhämtning P90 |','|---|---:|---:|---:|---:|---:|']
details=['','## Individuella pussel','']
allstats=[]
for i,(a,b,aa) in enumerate(zip(old,new,ag)):
 m=obs(b);original=obs(a);base_rt=bv['rooms'][i];rt=nv['rooms'][i]
 geo=[sorted(set(b['trees'])-set(a['trees'])),sorted(set(a['trees'])-set(b['trees']))]
 seconds=(rt['win_frame']-rt['start_frame'])/60
 thinking=([4,8] if i<5 else [6,12] if i<10 else [8,16])
 estimate=[round(seconds+m['shortest']*d) for d in thinking]
 header.append(f"| {b['id']} | {a['budget']} → {b['budget']} | {original['shortest']} → {m['shortest']} | {p(aa['baseline_agents']['uniform']['rate'])} → {p(aa['new_agents']['uniform']['rate'])} | {p(aa['new_agents']['planner3']['rate'])} | {m['recovery_p90']:g} |")
 def ls(xs):return ', '.join(map(cell,xs)) or 'inga'
 details += [f"### Rum {b['id']} (akt {b['act']})",'',
  f"Ugglan börjar på {cell(b['owl'])}; P1 på {cell(b['hunter'])}, riktad {q.DIR[b['heading']]}. Stenen {cell(b['stone'])}; Bristningen {cell(b['hazard'])}. Tillagda träd: {ls(geo[0])}. Borttagna träd: {ls(geo[1])}.",
  f"Faktisk lösning {rt['directions']} ({seconds:.1f} s med controller-tapens pauser). Rutten har {aa['selected_model']['p1_stops']} stopp mot P1, {aa['selected_model']['deflections']} avledningar före mål och {aa['selected_model']['decision_points']} punkter med flera säkra riktningar. Modell utan Bristningen: {m['shortest_without_hazard']} glid.",
  f"{m['safe_states']:,} modellerade tillstånd mot tidigare {original['safe_states']:,}; varje säkert nåbart tillstånd kan nå målet utan död/omstart. {m['optimal_alternatives']} optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): "+', '.join(f'{d}:{n}' for d,n in m['safe_first_moves'])+f". Återhämtning: 90:e percentil {m['recovery_p90']:g}, sämsta {m['worst_recovery']}. Budgeten lämnar {b['budget']-m['shortest']} glid utöver kortaste vägen.",
  "Agentvinster inom budget, 1 024 försök per strategi: "+', '.join(f"{pol} {s['won']}/1024" for pol,s in aa['new_agents'].items())+'.',
  f"Illustrativt tempo: {estimate[0]}–{estimate[1]} s efter att spelaren börjat förstå rummet, med {thinking[0]}–{thinking[1]} s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.",'']
 allstats.append({**m,'room':b['id'],'prior':original,'native_seconds':seconds,'illustrative_seconds':estimate})
tail=['## Avvägningar','',
      'Akt I introducerar styrning och P1 med korta lösningar, utan instruktionstext. Akt II växlar mellan återhämtningssvängar, positionering och timing. Akt III håller de kortaste lösningarna till 12–16 glid. Svårigheten varierar även inom en akt: rum 10 är ett språng för de enkla agentstrategierna; rum 12 är en mer läsbar paus. Mänskligt speltest återstår.',
      'Teoretisk säker återhämtning bortser enligt mandatet från glidbudgeten; faktisk budget kan medföra avsiktlig kollaps till föregående färska rum. Uniform och anti-repeat väljer riktning utan kartanalys; local undviker synliga hinder/fara och försöker nya positioner; goal_chasing jagar närhet; planner3 ser tre säkra glid framåt och provar mindre besökta tillstånd; optimal följer hela grafen. P2 kan skjuta upp ett drag men är ingen logisk livsfara. Räknade vinster gäller givna agentpolicyer, inte slumpmässiga människor.','']
out.write_text('\n'.join(header+details+tail))
(out.parent/'room-metrics.json').write_text(json.dumps(allstats,indent=2,default=lambda x:x.item())+'\n')
