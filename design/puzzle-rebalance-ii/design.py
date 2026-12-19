#!/usr/bin/env python3
"""MODEL ONLY. Frozen source input, no program ROM construction or mutation."""
import sys,json,math,random,itertools,collections as C,concurrent.futures as F
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
sys.path.insert(0,str(Path(__file__).parent/'inputs'))
import independent_graph as q
ROOT=Path(__file__).resolve().parent
def read(n):return json.loads((ROOT/n).read_text())
def write(n,x):(ROOT/n).write_text(json.dumps(x,indent=2,ensure_ascii=False,default=lambda y:y.item())+'\n')
base=read('inputs/rebalance1.json'); tables=read('inputs/intake.json')['playfield']
geo=('owl','hunter','heading','stone','hazard','trees')
def graph(m,full=False):return q.build(m,event=full,fire=full)
def route(E,K,d,first,start=0):
 s=start;path=[];seen=[]
 while d[s]>0:
  a=int(first[s]);path.append(q.DIR[a]); seen.append((s,a))
  if K[s,a]==3:return ''.join(path),seen
  s=int(E[s,a])
 return '',[]
def metrics(m,full=False):
 st,row,E,K,_=graph(m,full); d,first=q.reverse(E,K)
 if min(d)<0:return None
 n=len(st); d0=int(d[0]); path,r=route(E,K,d,first)
 mask=K==1; win=K==3; safe=mask|win
 if full and m['kind'] and any(not s[-1] and np.any(win[i]) for i,s in enumerate(st)):return None
 nx=np.maximum(0,E); ds=np.where(win,1,np.where(mask,1+d[nx],10000)); pos=np.array([s[0] for s in st])
 def xyz(p):return p%8,p//8
 gx,gy=xyz(m['stone'])
 man=np.abs(pos%8-gx)+np.abs(pos//8-gy)
 opt=safe&(ds==d[:,None])
 retreat=0; traps=0; greedy=0; regrets=[]; away=0; forks=[]
 for j,(s,a) in enumerate(r):
  al=np.flatnonzero(safe[s]); rg=[(int(ds[s,b]-d[s]),int(b)) for b in al if b!=a]
  ret=K[s,a]!=3 and man[nx[s,a]]>man[s]
  away+=ret;retreat+=bool(np.all(~opt[s] | ((~win[s]) & (man[nx[s]]>man[s]))))
  if rg:
   worst,b=max(rg);traps+=worst>=4;regrets.append(worst)
   greedy+=bool(worst>=4 and man[nx[s,b]]<man[s])
   if worst>=4:forks.append([j+1,q.DIR[a],q.DIR[b],worst])
 p1stop=sum(row[s][a][3] for s,a in r); p1def=sum(row[s][a][2] for s,a in r)
 # Distance under diagnostic removal of outcomes that use P1 as stopper or shield.
 K2=K.copy()
 for s,rr in enumerate(row):
  for a,e in enumerate(rr):
   if e[2] or e[3]:K2[s,a]=0
 nop1=int(q.reverse(E,K2)[0][0])
 if not full:
  return dict(L=d0,states=n,retreat=retreat,traps=traps,greedy_traps=greedy,avg_regret=round(sum(regrets)/max(1,len(regrets)),3),p1stop=p1stop,p1def=p1def,p1_essential=nop1<0,p1_avoid=nop1,max_recovery=int(max(d)),p90=int(np.ceil(np.quantile(d,.9))),away=away,route=path,forks=forks)
 out=metrics(m,False)
 ways=[0]*n
 for s in np.argsort(d):
  ways[s]=sum(int(win[s,a]) or ways[int(E[s,a])] for a in range(4) if opt[s,a])
 u,v=np.where(mask); g=coo_matrix((np.ones(len(u)),(u,E[u,v])),shape=(n,n)).tocsr()
 k,lab=connected_components(g,directed=True,connection='strong')
 h=graph(dict(m,hazard=-1),False)
 from_start=np.full(n,10000);from_start[0]=0;todo=C.deque([0])
 while todo:
  s=todo.popleft()
  for a in np.flatnonzero(mask[s]):
   j=int(E[s,a])
   if from_start[j]>from_start[s]+1:from_start[j]=from_start[s]+1;todo.append(j)
 finite=from_start<10000
 use=np.array([from_start[s]+d[s] for s in np.flatnonzero(finite)])
 out.update(states_full=n,edges_full=n*4,safe_edges=int(mask.sum()),fatal_edges=int((K==2).sum()),shortest_traces=ways[0],components=k,largest_component=int(np.bincount(lab).max()),no_hazard=int(q.reverse(h[2],h[3])[0][0]),first_actions={q.DIR[a]:int(ds[0,a]) for a in np.flatnonzero(safe[0])},budget_min_over_shortest_visit=int(use.max()),canonical_cells=[st[s][0] for s,a in r]+[m['stone']],min_dist=d.tolist())
 return out
def eligible(i):
 m=base[i];allowed=[]
 if i==14:return [] # coda reuses this fixed background, stone and hazard
 for c in range(48):
  r,k=c//8,(c%8)//2
  if r in (0,5,m['stone']//8,m['hazard']//8):continue
  t=list(tables.values())[k]['bytes'];a=t[i*6+r]
  if i>=12 and t[96+(i-12)*6+r]!=a:continue
  if a not in ((0,29,58,87) if k%2==0 else (0,32,64,96)):continue
  allowed.append(c)
 return allowed
def qualify(i,m,k):
 if not k:return 'unsafe_dead_end_or_no_win'
 if k['L'] < (13 if i<6 else 15 if i<10 else 16):return 'short_route'
 if k['L']>31:return 'too_long'
 if k['max_recovery']-k['L']>20:return 'costly_recovery'
 # Retain exact event/underlying spatial mechanic scope and avoid uniform complexity.
 if k['traps']< (2 if i<8 else 3):return 'few_meaningful_forks'
 return 'accept'
def search(i,n):
 rng=random.Random(920261219+i*104729);m=base[i]; old=set(m['trees']);allow=eligible(i); seen=set();reasons=C.Counter();qual=[]
 pop=[(0,m)]
 for step in range(n):
  src=rng.choice(pop)[1] if rng.random()<.54 else m
  ts=set(src['trees'])
  if allow:
   nmut=rng.choices([0,1,2,3],[2,5,4,1])[0]
   ts^=set(rng.sample(allow,min(nmut,len(allow))))
  if len(ts^old)>min(7,len(allow)):continue
  floor=sorted(set(range(48))-ts-{m['stone'],m['hazard']})
  o=src['owl'] if src['owl'] in floor and rng.random()<.55 else rng.choice(floor)
  h=src['hunter'] if src['hunter'] in floor and src['hunter']!=o and rng.random()<.6 else rng.choice([c for c in floor if c!=o])
  a=src['heading'] if rng.random()<.48 else rng.randrange(4)
  key=(o,h,a,tuple(sorted(ts)))
  if key in seen:continue
  seen.add(key);m2=dict(m,owl=o,hunter=h,heading=a,trees=list(key[3]))
  k=metrics(m2); why=qualify(i,m2,k);reasons[why]+=1
  if k:
   # Search fitness only, the published selection uses Pareto trade-offs.
   fit=1.6*min(k['traps'],10)+2*k['retreat']+1.2*k['greedy_traps']+2*k['p1_essential']+.5*k['p1def']-.33*max(0,k['L']-(15+(i-4)//2))-.2*max(k['p90']-17,0)
   if len(pop)<24 or fit>min(x[0] for x in pop):
    pop.append((fit,m2));pop=sorted(pop,key=lambda x:-x[0])[:24]
   if why=='accept':qual.append({'id':step,'map':m2,'static':k,'search_priority':round(fit,4)})
 qual.sort(key=lambda x:-x['search_priority'])
 # Archive every accepted finalist; sample early diverse graph families before expensive probes.
 out=dict(slot=m['id'],seed=920261219+i*104729,attempted=n,unique=len(seen),rejections=dict(reasons),allowed=allow,candidates=qual)
 write(f'results/search_{i+1:02}.json',out); print(i+1,len(seen),reasons, 'best',qual[0]['static'] if qual else '-',flush=True)
 return out
if __name__=='__main__':
 t=int(sys.argv[1]) if len(sys.argv)>1 else 1400
 with F.ProcessPoolExecutor(max_workers=8) as p:list(p.map(search,range(4,15),[t]*11))
