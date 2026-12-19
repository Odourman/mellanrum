#!/usr/bin/env python3
"""Finite horizon policies, Pareto selection and reproducible adversarial controls."""
from design import *
from itertools import product
POL=('uniform','anti_repeat','goal','wall','visual','beam1','beam3','beam5','learner','transfer','optimal')
def ci(w,n):
 p=w/n;z=1.95996398454;v=1+z*z/n;c=(p+z*z/(2*n))/v;x=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/v
 return [round(max(0,c-x),6),round(min(1,c+x),6)]
def bundle(m):
 st,rows,E,K,_=graph(m,True);d,first=q.reverse(E,K);N=np.maximum(0,E);p=np.array([s[0] for s in st]);goal=m['stone']
 man=lambda pos:np.abs(pos%8-goal%8)+np.abs(pos//8-goal//8)
 dist=man(p[N]); safe=K==1;win=K==3; reach=(K!=0)
 # Bounded deterministic lookahead with current P1 trajectory; no access to true d.
 v=np.where(win,-90,np.where(safe,dist,60.)).astype(float); hs={1:v}
 for depth in range(2,6):
  v=np.where(win,-90,np.where(safe,1+v.min(axis=1)[N],60.))
  if depth in (3,5):hs[depth]=v
 cost=np.where(win,1,np.where(safe,1+d[N],10000))
 # Static geometry heuristic: loss if player's projected landing has no clear direction toward goal.
 at=p[N];straight=(at%8==goal%8)|(at//8==goal//8)
 visual=np.where(win,-90,np.where(safe,dist-1.6*straight,60))
 return st,E,K,N,p,d,first,reach,hs,dist,visual,cost
def exact_uniform(g,B):
 st,E,K,N,*_=g
 mask=K!=0;p=mask/np.maximum(1,mask.sum(axis=1))[:,None]; win=(p*(K==3)).sum(axis=1)
 for b in range(1,B+1):
  val=win if b==1 else win+((p*(K!=3))*val[N]).sum(axis=1)
 return float(val[0])
def period(g,B,max_period=4):
 _,E,K,*_=g;good=[];fatal=0
 for n in range(1,max_period+1):
  for seq in product(range(4),repeat=n):
   s=de=dead=0;seen=set()
   for t in range(B*n+1):
    phase=t%n
    if (s,phase) in seen:break
    seen.add((s,phase));a=seq[phase];k=K[s,a];de+=int(k!=0);dead+=int(k==2)
    if k==3:good.append(dict(sequence=''.join(q.DIR[x] for x in seq),glides=de,deaths=dead));break
    if de>=B:break
    s=int(E[s,a])
 return sorted(good,key=lambda x:(x['glides'],x['sequence']))
def sim(g,B,policy,seed,n=512,attempts=1,motif=()):
 st,E,K,N,p,d,first,reach,hs,dist,visual,cost=g
 rng=np.random.default_rng(seed)
 state=np.zeros(n,dtype='i4'); debit=state.copy(); restarts=state.copy(); deaths=state.copy(); wasted=state.copy(); total=state.copy()
 won=np.zeros(n,bool); active=np.ones(n,bool); maxdef=state.copy(); firstwins=np.zeros(n,bool)
 vis=np.zeros((n,48),dtype='i2');vis[:,p[0]]=1; actmem=np.zeros((n,48,4),dtype='i2')
 old=np.full(n,4,dtype='i1'); shifts=np.arange(4)[None,:]
 for t in range(attempts*(3*B+15)):
  ix=np.flatnonzero(active)
  if not len(ix):break
  j=state[ix]; nn=len(ix); r=rng.random((nn,4))*.20
  destinations=p[N[j]]; pk=K[j]
  used=debit[ix]
  novelty=vis[ix[:,None],destinations]
  mem=actmem[ix[:,None],p[j,None],shifts]
  if policy=='uniform':v=r+100*reach[j]
  elif policy=='anti_repeat':v=r+100*reach[j]-1.2*(shifts==old[ix,None])
  elif policy=='goal':v=r-dist[j]+100*reach[j]-.8*novelty
  elif policy=='wall':v=r+100*reach[j]-((shifts-old[ix,None]-1)%4)
  elif policy=='visual':v=r-visual[j]-.32*novelty
  elif policy in ('beam1','beam3','beam5'):v=r-hs[int(policy[-1])][j]-.45*novelty-1.8*mem
  elif policy=='learner':v=r-hs[3][j]-.46*novelty-1.7*mem
  elif policy=='transfer':v=r-hs[1][j]-.38*novelty-1.1*mem
  if policy=='transfer' and motif:
   pat=np.array(motif)[used%len(motif)]
   v+=4*(shifts==pat[:,None])
  a=first[j] if policy=='optimal' else np.argmax(v,axis=1)
  k=K[j,a]; nx=N[j,a]; charge=k!=0; new=used+charge;win=k==3
  bad=(~win)&(new>=B)
  actmem[ix,p[j],a]+=1
  debit[ix]=new; total[ix]+=charge; deaths[ix]+=k==2; wasted[ix]+=k==0;old[ix]=a
  maxdef[ix]=np.maximum(maxdef[ix],np.where(k==1,np.maximum(0,d[nx]-(B-new)),0))
  wins=ix[win];won[wins]=True;firstwins[wins]=restarts[wins]==0
  exp=ix[bad];restarts[exp]+=1
  state[ix]=nx;state[exp]=0;debit[exp]=0;old[exp]=4
  vis[ix,p[state[ix]]]+=1
  if policy!='learner':vis[exp]=0;vis[exp,p[0]]=1;actmem[exp]=0
  active[wins]=False; active[exp[restarts[exp]>=attempts]]=False
 w=int(won.sum());z=dict(n=n,wins=w,win_rate=w/n,wilson_95=ci(w,n),first_wins=int(firstwins.sum()),
  observed_restarts=int(restarts.sum()),censored=int(active.sum()),seed=seed,attempt_limit=attempts)
 if w:z.update(winner_glides_p50_p90=np.quantile(total[won],[.5,.9]).tolist())
 z.update(debit_recovery_deficit_p90=float(np.quantile(maxdef,.9)),deaths=int(deaths.sum()))
 raw=np.stack([won,firstwins,total,deaths,restarts,wasted,maxdef,active],1).astype('i4')
 return z,raw
def budget(k):
 return max(40,k['L']+k['p90']+12,k['budget_min_over_shortest_visit']+6)
def objectives(x):
 k=x['detail'];p=x['probe'];return (k['traps'],k['retreat'],int(k['p1_essential']),-p['visual']['win_rate'],-p['beam3']['win_rate'],-k['p90'],p['beam5']['win_rate'])
def dominates(a,b):
 x,y=objectives(a),objectives(b);return min(i-j for i,j in zip(x,y))>=0 and x!=y
def pick(i):
 src=read(f'results/search_{i+1:02}.json');raw=src['candidates'];short=[]
 # Stratify by shortest length and screen semantic variety, not top search score alone.
 bands=[(13,16),(17,19),(20,22),(23,25),(26,28),(29,31)]
 def repetitions(t):
  return max((n for n in range(2,len(t)+1) if any(len(set(t[j:j+n:2]))==1 and len(set(t[j+1:j+n:2]))==1 for j in range(len(t)-n+1))),default=1)
 for lo,hi in bands:
  pool=[x for x in raw if lo<=x['static']['L']<=hi]
  spread=sorted(pool,key=lambda x:(repetitions(x['static']['route'])>5, -(x['static']['traps']+2*x['static']['retreat']+x['static']['p1def']-.3*x['static']['p90'])))
  for x in spread[:23]:
   if any(x['static']['route']==a['static']['route'] for a in short):continue
   short.append(x)

 if not short:raise ValueError(f'No eligible design in slot {i+1}')
 cases=[]
 for x in short:
  m=x['map'];k=metrics(m,True)
  if k is None:continue
  k.pop('min_dist');B=budget(k);g=bundle(m)
  short_patterns=period(g,B,4)
  pr={p:sim(g,B,p,801901+i*10000+x['id']+37*j,160)[0] for j,p in enumerate(('visual','beam3','beam5'))}
  uniform=exact_uniform(g,B)
  cases.append({**x,'uniform':uniform,'detail':k,'budget':B,'probe':pr,'short_period_wins':len(short_patterns),'periodic_glide_min':min([z['glides'] for z in short_patterns],default=None),'repetition':repetitions(k['route'])})
 if not cases:raise ValueError(f'No full-event-valid design in slot {i+1}')
 strict=[a for a in cases if not a['short_period_wins'] and a['probe']['beam5']['win_rate']>=.11 and a['repetition']<=7]
 more=strict or [a for a in cases if not a['short_period_wins'] and a['probe']['beam5']['win_rate']>=.06] or [a for a in cases if not a['short_period_wins']] or cases
 pf=[a for a in more if not any(dominates(b,a) for b in more)]
 # Keep non-dominated alternatives per length stratum so an early short layout
 # is not filtered out by a long layout which beats it on raw fork count alone.
 for lo,hi in bands:
  b=[a for a in more if lo<=a['detail']['L']<=hi]
  pf += [a for a in b if a not in pf and not any(dominates(j,a) for j in b)]
 write(f'results/finalists_{i+1:02}.json',{'cases':cases,'pareto':[x['id'] for x in pf],'strict_count':len(strict)})

 return pf
def campaign():
 with F.ProcessPoolExecutor(max_workers=8) as p: ps=list(p.map(pick,range(4,15)))
 selected=[dict(base[0])]
 for i,j in enumerate((11,12,13),1):
  selected.append({**base[i],**{k:base[j][k] for k in geo},'donor':base[j]['id']})
 final_choices=[]; prev=0
 selected_best=[]
 for s,front in enumerate(ps,4):
  # Phase profiles deliberately alternate emphasis, while weak-agent resistance
  # rises by act. Sufficient deeper-policy success beats paradoxically opaque mazes.
  w=((2,0),(0,3),(3,1),(1,3),(3,0),(1,2),(2,3),(0,3),(3,1),(2,0),(2,2))[s-4]
  target=(.50,.45,.42,.50,.40,.34,.29,.48,.26,.22,.21)[s-4]
  length=(17,17,18,19,19,20,20,17,22,22,23)[s-4]
  def score(x):
   k=x['detail'];p=x['probe'];v=p['visual']['win_rate'];b=p['beam3']['win_rate'];deep=p['beam5']['win_rate']
   simil=max((len(set(k['route'][j:j+4] for j in range(len(k['route'])-3))&z) for z in selected_best),default=0)
   return -20*max(0,x['uniform']-(.11 if s<10 else .05))+.55*min(k['traps'],12)+.28*w[0]*min(k['retreat'],8)+.35*w[1]*k['p1_essential']+.45*min(k['greedy_traps'],4)-12*v-43*abs(b-target)+3*deep-1.6*abs(k['L']-length)-.12*k['p90']-.30*simil-.45*max(0,x['repetition']-4)-2*x['short_period_wins']

  best=max(front,key=score);initial=best['id']
  # Explicit documented human-facing trade-offs after comparing iteration 3.
  overrides={6:(284,'Smoother early room; depth-five gets above its previous 14% wall.'),
             9:(192,'Restore useful depth-three planning, without visual short-cut.'),
             12:(1509,'Prefer a more learnable deeper policy and slightly shorter budget.'),
             15:(306,'Keep the coda background; emphasize a stronger shallow-to-deep contrast.')}
  why=None
  if s+1 in overrides:
   forced,why=overrides[s+1]
   candidate=next(x for x in read(f'results/finalists_{s+1:02}.json')['cases'] if x['id']==forced)
   assert not candidate['short_period_wins']
   best=candidate
  m=best['map'];final_choices.append(dict(slot=m['id'],selection=best['id'],initial=initial,reason=why,pareto_member=any(best['id']==x['id'] for x in front),score=score(best),options=len(front),probe=best['probe'],short_period_wins=best['short_period_wins']))
  selected_best.append(set(best['detail']['route'][j:j+4] for j in range(len(best['detail']['route'])-3)))
  selected.append(dict(m,budget=best['budget'],design_id=best['id']))
 for i in (1,2,3):
  k=metrics(selected[i],True);assert k
  selected[i]['budget']=max(budget(k),base[(11,12,13)[i-1]]['budget'])
 assert selected[0]==base[0]
 write('results/selected.json',selected);write('results/selection.json',final_choices)
def one(job):
 group,i,m,old_motif=job
 k=metrics(m,True);assert k is not None
 nd=k.pop('min_dist');g=bundle(m); B=m['budget']
 d=g[5];st,E,K,*_=g
 # Complete bounded safe-only exploration, with intentional final debit winning.
 live={0}; cnt=[];ex=set();trans={}
 for spent in range(B):
  left=B-spent;cnt.append([spent,len(live),sum(d[s]>left for s in live)]);ex|={s for s in live if d[s]>left}
  for s in live:
   for a in range(4):
    if K[s,a]==1:
     v=int(E[s,a])
     if d[v]>left-1 and s not in trans:trans[s]=[spent,q.DIR[a],int(d[v]),left-1]
  live={int(E[s,a]) for s in live for a in range(4) if K[s,a]==1}
 stat=dict(graph=k,exact_uniform=exact_uniform(g,B),periodic=period(g,B),budget=B,by_debit=cnt,distinct_midbudget_unsafe_positions=len(ex),recovery_witness=list(trans.values())[:8])
 sims={};raw={}
 for j,p in enumerate(POL):
  ss,rr=sim(g,B,p,49640120+i*1000+j,1024,motif=old_motif);sims[p]=ss;raw[p]=rr
 for j,p in enumerate(('learner','beam3','transfer')):
  ss,rr=sim(g,B,p,65917690+i*1000+j,1024,attempts=4,motif=old_motif);sims[p+'_4']=ss;raw[p+'_4']=rr
 stat['agent']=sims
 print(group,i+1,k['L'],B,k['traps'],k['retreat'],k['p1_essential'],round(stat['exact_uniform'],3),len(stat['periodic']),[round(sims[p]['win_rate'],3) for p in ('visual','beam3','beam5','learner_4')],flush=True)
 if group=='II':
  st,rows,E,K,_=graph(m,True);np.savez_compressed(ROOT/f'results/graph_{i+1:02}.npz',states=np.array(st,'i2'),successor=E,kind=K,distance=nd,annotations=np.array([[z[2:] for z in r] for r in rows],'i2'))
 return group,i,stat,raw
def finish():
 if not (ROOT/'results/selected.json').exists():campaign()
 new=read('results/selected.json');prior={'I':base,'II':new}
 # Transfer the previous room's *measured* best three/four-input direction motif.
 jobs=[]
 for g,ms in prior.items():
  traj=[]
  for i,m in enumerate(ms):
   prev=[]
   if traj:
    pr=traj[-1];prev=[q.DIR.index(c) for c in max(C.Counter(pr[j:j+3] for j in range(len(pr)-2)).items(),key=lambda z:z[1])[0]]
   jobs.append((g,i,m,prev));traj.append(metrics(m)['route'])
 raw={};out={'I':[None]*15,'II':[None]*15}
 with F.ProcessPoolExecutor(max_workers=8) as p:
  for g,i,v,r in p.map(one,jobs):
   out[g][i]=v;raw.update({f'{g}_{i+1:02}_{k}':x for k,x in r.items()})
 write('results/comparison.json',out);np.savez_compressed(ROOT/'results/raw_agent_trials.npz',**raw)
if __name__=='__main__':finish()
