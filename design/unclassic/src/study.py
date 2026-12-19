"""Finite-state host study for UNCLASSIC. Not ROM or emulator code."""
import os,itertools,sys,csv,json,math,random,hashlib,collections as C
from pathlib import Path
import numpy as np
from reference_graph import build,reverse
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'results'
TIERS=[(5,9),(10,13),(14,17),(18,23)]
DIR='ESWN'; GOAL=27; HAZ=11
def mk(row):
 return dict(id=int(row['id']),owl=int(row['owl']),hunter=int(row['p1']),heading=int(row['heading']),stone=GOAL,hazard=HAZ,trees=[x for x in range(48) if int(row['mask'],16)>>x&1],kind=0,threshold=0,frames=0,flags=0)
def graph(m):
 st,rows,E,K,_=build(m,event=False);d,first=reverse(E,K);return st,rows,E,K,d,first
def brief(m,g):
 st,rows,E,K,d,first=g; route=[];j=0
 while d[j]>0:
  q=int(first[j]);route.append(DIR[q]);j=int(E[j,q])
  if j<0:break
 safe=np.count_nonzero(K==1)
 detour=sum(0 if k not in (1,3) else int(k!=3 and d[int(E[0,i])]+1>d[0]) for i,k in enumerate(K[0]))
 return dict(shortest=int(d[0]), states=len(st),edges=int(K.size),fatal=int(np.count_nonzero(K==2)),blocked=int(np.count_nonzero(K==0)),safe_edges=int(safe),max_recovery=int(max(d)),safe_traps=int(np.count_nonzero(d<0)),route=''.join(route),start_detours=detour,start_nonblocked=int(np.count_nonzero(K[0])),deflections_on_edges=int(sum(r[2] for rr in rows for r in rr)))
def accept(m,g,lo,hi):
 st,rows,E,K,d,first=g
 return lo<=d[0]<=hi and np.min(d)>=1 and np.any(K==2) and len(st)>=100 and np.count_nonzero(K[0]>=1)>=2 and int(max(d))<=62
def without_p1(m):
 q=C.deque([m['owl']]); seen={m['owl']}; cells=set(m['trees'])
 while q:
  u=q.popleft()
  if u==GOAL:return True
  for dx,dy in ((1,0),(0,1),(-1,0),(0,-1)):
   x,y=u%8,u//8
   while 0<=x+dx<8 and 0<=y+dy<6 and (y+dy)*8+x+dx not in cells:
    x,y=x+dx,y+dy
    if y*8+x==HAZ:break
   v=y*8+x
   if v not in seen and v!=HAZ:seen.add(v);q.append(v)
 return False
rows=list(csv.DictReader((OUT/'search.csv').open()))
pool=[r for r in rows if int(r['safe_trap_states'])==0 and int(r['fatal_edges'])>0 and (int(r['owl']) not in [11,27]) and int(r['safe_states'])>=100]
prng=random.Random(660276);used=set(); bases=[];maps=[]; tries=0
for tier,(lo,hi) in enumerate(TIERS):
 cand=[r for r in pool if lo<=int(r['shortest'])<=hi]
 prng.shuffle(cand)
 # Prefer varied geometry and more observed P1 dependence, not merely long route.
 cand.sort(key=lambda c:(int(c['nonfatal_without_p1'])<0,abs(int(c['shortest'])-(lo+hi)/2),prng.random()))
 count=0
 for row in cand:
  if (int(row['nonfatal_without_p1'])>=0)!=(count<(2,1,0,0)[tier]):continue
  b=mk(row);bt=frozenset(b['trees'])
  if bt in used or any(len(bt^frozenset(x['trees']))<5 for x in bases):continue
  g=graph(b)
  assert len(g[0])==int(row['safe_states']) and g[-2][0]==int(row['shortest']) and int(np.count_nonzero(g[-2]<0))==int(row['safe_trap_states'])
  if not accept(b,g,lo,hi):continue
  opts=[(u,v) for u in b['trees'] for v in range(48) if v not in bt|{b['owl'],b['hunter'],GOAL,HAZ}]
  prng.shuffle(opts); variants=[(b,g,None)]
  picked_out=set();picked_in=set()
  for u,v in opts[:100]:
   if u in picked_out or v in picked_in: continue
   tr=(bt-{u})|{v}
   if tr in used:continue
   n=dict(b,trees=sorted(tr));gn=graph(n);tries+=1
   if accept(n,gn,lo,hi) and without_p1(n)==(count<(2,1,0,0)[tier]):
    variants.append((n,gn,[u,v]));picked_out.add(u);picked_in.add(v)
   if len(variants)==4:break
  if len(variants)<4:continue
  bases.append(b)
  for variant,(m,gg,delta) in enumerate(variants):
   ng=brief(m,gg);tag=f'T{tier+1}-F{count+1:02}-V{variant}'
   budget=max(48,3*ng['shortest'],ng['max_recovery']+12)
   maps.append(dict(m,tag=tag,tier=tier+1,family=count+1,variant=variant,delta=delta,budget=budget,**ng))
   used.add(frozenset(m['trees']))
  count+=1
  if count==8:break
 assert count==8,(tier,count)
 print('Tier',tier+1,'families',count,'total mutation model checks',tries,flush=True)
(OUT/'maps.json').write_text(json.dumps(maps,indent=2)+'\n')
assert len(used)==128
atlas=bytearray()
for i in range(0,len(maps),4):
 b=maps[i];atlas.extend(sum(1<<(c%8) for c in b['trees'] if c//8==r) for r in range(6))
 v=b['owl'] | b['hunter']<<6 | b['heading']<<12
 atlas.extend(v.to_bytes(2,'little'))
 for j in range(1,4):
  u,v=maps[i+j]['delta']
  atlas.extend((u|v<<6).to_bytes(2,'little'))
assert len(atlas)==448
for k,m in enumerate(maps):
 a=atlas[(k//4)*14:(k//4+1)*14];r=set(u for u in range(48) if a[u//8] & 1<<(u%8))
 v=int.from_bytes(a[6:8],'little');assert (v&63,v>>6&63,v>>12)==(m['owl'],m['hunter'],m['heading'])
 if k%4:
  x=int.from_bytes(a[6+2*(k%4):8+2*(k%4)],'little');r=(r-{x&63})|{x>>6}
 assert r==set(m['trees'])
(OUT/'atlas.hex').write_text('\n'.join(atlas[i:i+14].hex() for i in range(0,len(atlas),14))+'\n')
(OUT/'selection.json').write_text(json.dumps(dict(width=8,height=6,goal=GOAL,hazard=HAZ,search_seeds={'uniform64':'0x9fe7867da3be711d','mutation_selection':660276},historic_reference='5f34151',atlas_bytes=len(atlas),atlas_sha=hashlib.sha256(atlas).hexdigest(),screened=len(rows),safe_candidate_count=len(pool),variants_attempted=tries),indent=2)+'\n')
