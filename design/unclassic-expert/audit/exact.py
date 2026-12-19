#!/usr/bin/env python3
"""Independent stable-input graph using stepwise cells, then cross-check earlier ray oracle."""
from pathlib import Path
from collections import Counter,deque
from itertools import product
import sys,json,hashlib,math
import numpy as np
W=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(W/'reference'))
from reference_graph import build as old_ray
S=27;H=11; DIR='ESWN'
DX=(1,0,-1,0);DY=(0,1,0,-1)
PROTECTED={p for p in range(48) if p//8==3 or max(abs(p%8-3),abs(p//8-3))<=1}|{H}
ALLOWED=set(range(48))-PROTECTED
def graph(m):
 init=(m['owl'],m['hunter'],m['heading'],0,0)
 t=set(m['trees']);g,z=m['stone'],m['hazard'];kind=m['kind'];threshold=m['threshold']
 def step(p,d,b):
  x,y=p%8+DX[d],p//8+DY[d]
  if not (0<=x<8 and 0<=y<6):return p
  q=x+8*y
  return p if q==b or q in t else q
 def patrol(h,d,blocker):
  for j in range(4):
   a=(d+j)&3;n=step(h,a,blocker)
   if n!=h:return n,a
  return h,d
 states=[init];ix={init:0};rows=[];E=[];K=[];witness=Counter();deflections=0
 for u,h,a,c,l in states:
  er=[];kr=[]
  for d in range(4):
   q=u
   while True:
    y=step(q,d,h)
    if y==q:break
    q=y
    if q==z:break
   if q==u:k=0;n=(u,h,a,c,l)
   elif q==z:k=2;n=(*init[:3],0,l)
   elif q==g:k=3;n=None;witness[DIR[d]]+=1
   else:
    j,b=patrol(h,a,q)
    df=(j,b)!=patrol(h,a,-1);deflections+=df
    cn=min(threshold,c+1) if kind==2 else 0
    trig=kind==1 and df or kind==2 and cn>=threshold
    k,n=1,(q,j,b,cn,int(bool(l or trig)))
   if n is not None and n not in ix:ix[n]=len(states);states.append(n)
   er.append(ix.get(n,-1));kr.append(k)
  E.append(er);K.append(kr)
 E=np.array(E,dtype=np.int32);K=np.array(K,dtype=np.uint8)
 ss,_,ee,kk,ii=old_ray(m,event=True)
 inv=np.array([ii[x] for x in states],dtype=np.int32)
 assert len(ss)==len(states) and np.array_equal(K,kk[inv])
 assert np.array_equal(np.where(E<0,-1,inv[np.maximum(E,0)]),ee[inv])
 back=[[] for _ in states]; D=np.full(len(states),-1,dtype=np.int32); first=np.full(len(states),-1,dtype=np.int8);q=deque()
 for u in range(len(states)):
  for d in range(4):
   if K[u,d]==1:back[E[u,d]].append((u,d))
   if K[u,d]==3 and D[u]<0:D[u]=1;first[u]=d;q.append(u)
 while q:
  v=q.popleft()
  for u,d in back[v]:
   if D[u]<0:D[u]=D[v]+1;first[u]=d;q.append(u)
 arr=np.full(len(states),-1,dtype=np.int32);arr[0]=0;q=deque([0])
 while q:
  u=q.popleft()
  for d in range(4):
   if K[u,d]!=1:continue
   v=E[u,d]
   if arr[v]<0:arr[v]=arr[u]+1;q.append(v)
 return states,E,K,D,first,arr,dict(witness),deflections
def static_p1(m,fixed):
 t=set(m['trees'])|({m['hunter']} if fixed else set());goal=m['stone'];z=m['hazard'];u=m['owl']
 a={u:0};q=deque([u])
 while q:
  v=q.popleft()
  for d in range(4):
   j,k=v%8,v//8
   while 0<=j+DX[d]<8 and 0<=k+DY[d]<6:
    n=j+DX[d]+8*(k+DY[d])
    if n in t:break
    j,k=n%8,n//8
    if n==z:break
   x=j+8*k
   if x==z:continue
   if x==goal:return a[v]+1
   if x not in a:a[x]=a[v]+1;q.append(x)
 return None
def profile(m,force_budget=False,raw=False):
 st,E,K,D,F,A,W,df=graph(m)
 d=int(D[0]); n=len(st)
 safeD=D[D>0]
 feasible=d>=1
 early=(A>=0)&(A<=max(d//2,1))&(D>0)
 q95=int(np.quantile((D+A)[early],.95,method='higher')) if np.any(early) else None
 if force_budget:
  assert feasible and (D>=1).all()
  B=max(d+max(14,math.ceil(.55*d)),int(q95)+4,int(np.quantile(safeD,.9,method='higher'))+8)
 else:B=int(m['budget'])
 # Exact charged products: blockers are identity, resets seed the same initial level.
 lo=np.zeros(n,dtype=bool);lo[0]=True
 forward=[]; win_depths={}; wins_last=0; budget_deficits=0; body=0; by_dest=Counter()
 safe=(K==1); charged=safe|(K==2)
 for depth in range(B):
  forward.append(np.packbits(lo,bitorder='little'))
  body+=int(lo.sum()); rem=B-depth
  budget_deficits+=int(np.sum(lo & ((D<0)|(D>rem))))
  wij=lo[:,None] & (K==3)
  num=int(wij.sum())
  if num:win_depths[depth+1]=num
  if rem==1:wins_last=num
  for i,q in enumerate(wij.sum(axis=0)):by_dest[DIR[i]]+=int(q)
  u=E[lo[:,None]&charged]
  nxt=np.zeros(n,dtype=bool);nxt[np.unique(u)]=True
  lo=nxt
 route='';cur=0; corridor=[]; ambiguities=0; dissonance=0; greedy_wrong=0
 min_dist=lambda p,q:abs(p%8-q%8)+abs(p//8-q//8)
 while feasible:
  j=int(F[cur]);cs=[]
  for nd in range(4):
   k=int(K[cur,nd]);v=int(E[cur,nd]);cd=1 if k==3 else int(D[v])+1 if k==1 and D[v]>0 else -1
   cs.append(cd)
  alternatives=[(nd,cd) for nd,cd in enumerate(cs) if nd!=j and cd>0]
  ambiguities+=bool(alternatives);dissonance+=any(cd>int(D[cur])+2 for _,cd in alternatives)
  gdist=0 if K[cur,j]==3 else min_dist(st[int(E[cur,j])][0],m['stone'])
  greedy_wrong+=any((0 if K[cur,nd]==3 else min_dist(st[int(E[cur,nd])][0],m['stone']))<gdist and cd>int(D[cur]) for nd,cd in alternatives)
  corridor.append(cs)
  route+=DIR[j]
  if K[cur,j]==3:break
  cur=int(E[cur,j])
 safe_choices=np.sum((K==1)|(K==3),axis=1)
 result=dict(tag=m.get('tag',m.get('id')),shortest=d,budget=B,tree_count=len(m['trees']),protected=not bool(PROTECTED&set(m['trees'])) if m['stone']==27 and m['hazard']==11 else None,
             states=n,edges=n*4,safe_start_reachable=int(np.sum(A>=0)),safe_traps=int(np.sum(D<0)),last_glide_wins=wins_last,budget_states=body,budget_states_needing_local_restart=budget_deficits,
             early_arrival_plus_recovery_p95=q95,max_recovery=int(max(safeD,default=0)),reachable_p1_poses=len(set((x[1],x[2]) for x in st)),deflections=df,safe_win_entries=W,budget_win_entries={k:v for k,v in by_dest.items() if v},
             winning_depth_min=min(win_depths,default=None),winning_depth_max=max(win_depths,default=None),actual_decision_points_on_shortest_route=ambiguities,detour_penalty_3plus_route_decisions=dissonance,misleading_goal_gradient_route_decisions=greedy_wrong,avg_safe_choice_entropy_bits=float(np.log2(np.maximum(1,safe_choices)).mean()),
             oracle_edge_agreement=True,without_p1=static_p1(m,False),fixed_p1=static_p1(m,True),no_idle_win=True)
 return result,dict(route=route,route_options= corridor),dict(states=np.array(st,dtype=np.uint8),E=E,K=K,D=D,first=F,arrival=A,charged_reach=np.array(forward))
def process(inp,out,force_budget=False,strict=False):
 obj=json.loads(Path(inp).read_text()); seq=obj['maps'] if isinstance(obj,dict) else obj
 out=Path(out);out.mkdir(parents=True,exist_ok=True)
 rep=[];secrets={};raw={}; updated=[]
 for i,m0 in enumerate(seq):
  m=m0.copy()
  if m['stone']==27 and m['hazard']==11:m.update(kind=1,threshold=1,frames=36,flags=1,tail=12)
  t,secret,blocks=profile(m,force_budget)
  if strict:
   assert t['protected'] and t['safe_traps']==0 and 1<=t['shortest']<=t['budget']<=255
   assert len(set(m['trees']))==len(m['trees']) and not set(m['trees'])&{m['hunter'],m['owl']}
  key=f'{i:03}'
  for k,v in blocks.items():raw[key+'_'+k]=v
  rep.append(t);secrets[key]={'tag':t['tag'],**secret};m.update(budget=t['budget'],shortest=t['shortest']);m.pop('route',None);m.pop('password',None)
  updated.append(m)
 print(json.dumps({'maps':len(rep),'states':sum(x['states'] for x in rep),'edges':sum(x['edges'] for x in rep),'max_shortest':max(x['shortest'] for x in rep),'min_shortest':min(x['shortest'] for x in rep),'safe_traps':sum(x['safe_traps'] for x in rep),'inside_protection':sum(x['protected'] is True for x in rep)},indent=2))
 (out/'PROFILES.json').write_text(json.dumps(rep,indent=2)+'\n')
 (out/'SOLUTIONS.json').write_text(json.dumps(secrets,indent=2)+'\n')
 (out/'MAPS.json').write_text(json.dumps(updated,indent=2)+'\n')
 np.savez_compressed(out/'RAW.npz',**raw)
if __name__=='__main__':process(sys.argv[1],sys.argv[2],len(sys.argv)>3 and sys.argv[3]=='new',len(sys.argv)>3 and sys.argv[3]=='new')
