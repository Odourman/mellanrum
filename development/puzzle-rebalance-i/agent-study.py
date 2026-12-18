#!/usr/bin/env python3
"""Model-only agents and per-room budget calibration; no claim about human ranking."""
import collections as C,importlib.util,json,pathlib as P,sys
import numpy as np
orig,work=map(P.Path,sys.argv[1:3])
spec=importlib.util.spec_from_file_location('graph',orig/'independent_graph.py');q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
N=1024
POLICIES=('uniform','anti_repeat','local','goal_chasing','planner3','optimal')
def manhattan(a,b):return abs(a%8-b%8)+abs(a//8-b//8)
def strategy(m,seed):
 st,rows,E,K,_=q.build(m,event=True)
 dist,best=q.reverse(E,K)
 assert not (dist<0).any()
 targets=np.array([[m['stone'] if e[0] is None else e[0][0] for e in row] for row in rows]);targetdist=np.vectorize(manhattan)(targets,m['stone'])
 pose=np.array([s[0] for s in st]);goal=K==3;safe=(K==1)|goal
 # Fixed tree/hazard and visible P1 predicted 3 turns with no exact recovery-map access.
 sc=np.where(goal,-100,np.where(safe,targetdist,100)).astype(float)
 horizon=sc.copy()
 for _ in range(2):
  horizon=np.where(goal,-100,np.where(safe,1+np.min(horizon,axis=1)[np.maximum(0,E)],100))
 return st,E,K,dist,best,sc,horizon,pose,safe
def trial(graph,policy,seed,max_debit):
 st,E,K,dist,best,sc,horizon,pose,safe=graph
 rng=np.random.default_rng(seed)
 state=np.zeros(N,dtype=np.int32);debit=np.zeros(N,dtype=np.int16);deaths=np.zeros(N,dtype=np.int16)
 attempts=np.zeros(N,dtype=np.int16);finished=np.zeros(N,dtype=bool);active=np.ones(N,dtype=bool); seen=np.zeros((N,48),dtype=np.int16)
 seen[:,pose[0]]=1;last=np.full(N,4,dtype=np.int8); targets=pose[np.maximum(0,E)]
 visits=np.zeros((N,len(st),4),dtype=np.uint8) if policy=='planner3' else None
 for _ in range(max_debit*7+32):
  idx=np.flatnonzero(active)
  if not idx.size:break
  j=state[idx]; n=len(idx); choices=rng.random((n,4))
  if policy=='anti_repeat': choices+=1*(np.arange(4)[None,:]!=last[idx,None])
  if policy=='local': choices+=np.where(safe[j],0,-1024)-2*seen[idx[:,None],targets[j]]+1000*(K[j]==3)
  if policy=='goal_chasing': choices-=sc[j]
  if policy=='planner3': choices-=horizon[j]+.6*seen[idx[:,None],targets[j]]+3*visits[idx,j]
  action=best[j] if policy=='optimal' else choices.argmax(axis=1)
  if visits is not None:visits[idx,j,action]+=1
  k=K[j,action];debit[idx]+=k!=0;deaths[idx]+=k==2;attempts[idx]+=1;last[idx]=action
  win=k==3;finished[idx[win]]=True;notw=idx[~win]
  state[notw]=E[j[~win],action[~win]];seen[notw,pose[state[notw]]]+=1
  active[idx[win|(debit[idx]>=max_debit)]]=False
 return debit,finished,deaths,attempts
def summarize(raw,b):
 d,w,h,a=raw;win=w&(d<=b)
 return {'won':int(win.sum()),'trials':N,'rate':round(float(win.mean()),5),'winner_glides_q50_q90':list(map(int,np.percentile(d[win],[50,90]))) if win.any() else None,'glides_cap':b}
def policy_batch(m,i,b):
 g=strategy(m,i);return {p:summarize(trial(g,p,214935+100*i+j,b),b) for j,p in enumerate(POLICIES)}
base=json.loads((work/'baseline.json').read_text()); screens=json.loads((work/'screening.json').read_text())
assert len(screens)==15
selected=[]; report=[]
for i,item in enumerate(screens):
    ranks=[]
    for j,c in enumerate(item['top'][:12]):
     m=c['map'];d=c['metrics'];g=strategy(m,i);L=d['L']
     b=max(33,L+d['max_recovery']+max(2,7-i//3),L+int(np.ceil(d['p90_recovery']))+max(3,29-2*i))
     # Measured exploration reserve; only modestly expand using limited planner wins.
     probe=trial(g,'planner3',643246+i*17+j,b+8);cost,win,*_=probe
     if np.count_nonzero(win)>=32:b=max(b,min(b+6,int(np.percentile(cost[win],70))+2))
     uni=summarize(trial(g,'uniform',98317+i,b),b)['rate']
     anti=summarize(trial(g,'anti_repeat',43117+i,b),b)['rate']
     local=summarize(trial(g,'local',94304+i,b),b)['rate']
     plan=summarize(probe,b)['rate']
     # Early puzzles readable; later optimize deliberate advantage without reward for longer tape.
     score=.72*c['rank_score']-(1+i/3)*(uni+anti)+3.6*plan+1.8*local
     if 1<=i<=3:score+=3*min(.6,local)
     if i>=9 and plan<.25:score-=2*(.25-plan)/.25
     if len(set(d['path']))<3:score-=1
     if i<5 and any(ch*4 in d['path'] for ch in 'ESWN'):score-=1.5
     if i==3:score-=3*max(0,uni-.32)
     if i==0:score+=8*(L==3)
     if i<5 and selected:score -=2*max(0,selected[-1]['shortest']-L+1)
     ranks.append((score,j,m,b,d,{'uniform':uni,'anti_repeat':anti,'local':local,'planner3':plan}))
    assert ranks,item['room']
    score,j,m,b,d,pre=max(ranks)
    m=dict(m,budget=b,shortest=d['L'])
    selected.append(m)
    print(m['id'],m['budget'],d['path'],d['L'],pre,flush=True)
    report.append({'id':m['id'],'tested_finalists':[{'screen_rank':j0+1,'score':s,'budget':budget,'screen_agents':p} for s,j0,m0,budget,d0,p in ranks], 'chosen_screen_rank':j+1,'baseline_budget':base[i]['budget'],'new_budget':b,'baseline_model':item['baseline'],'selected_model':d,'baseline_agents':policy_batch(base[i],i,base[i]['budget']),'new_agents':policy_batch(m,i,b)})
    (work/'agent-report.partial.json').write_text(json.dumps(report,indent=2)+'\n')
(work/'selected.json').write_text(json.dumps(selected,indent=2)+'\n')
(work/'agent-report.json').write_text(json.dumps(report,indent=2)+'\n')
