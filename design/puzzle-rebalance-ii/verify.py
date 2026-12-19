#!/usr/bin/env python3
"""Functional design-model checks and non-build static data-pointer assessment."""
from evaluate import *
from hashlib import sha256
x=read('results/comparison.json');new=read('results/selected.json')
assert new[0]==base[0] and x['I'][0]==x['II'][0]
assert len(new)==15
assert {i:a['donor'] for i,a in enumerate(new) if 'donor' in a}=={1:'12',2:'13',3:'14B'}
B1=set();B3=set();parts=[]
for i,(a,b,stats) in enumerate(zip(base,new,x['II'])):
 g=bundle(b);st,E,K,N,p,d,first,*_=g
 L=int(d[0]);f=stats['graph']
 assert L==f['L'] and min(d)>=0 and int(exact_uniform(g,L-1)==0)
 assert stats['agent']['optimal']['wins']==1024
 assert stats['agent']['optimal']['first_wins']==1024
 rc,raw=sim(g,L,'optimal',112,32);assert rc['wins']==32 and np.all(raw[:,2]==L)
 rc,_=sim(g,L-1,'optimal',113,32);assert rc['wins']==0 and rc['observed_restarts']==32
 seq,sides=route(E,K,d,first)
 assert len(seq)==L and all(K[s,z]==1 for s,z in sides[:-1]) and K[sides[-1]]==3
 assert all(K[s,a]==0 and E[s,a]==s for s,a in zip(*np.where(K==0)))
 if i:assert not stats['periodic'],i
 if b.get('kind'):assert not any(not ss[-1] and np.any(K[j,:]==3) for j,ss in enumerate(st))
 oldi=len(B1),len(B3)
 for k,t in {'owl':'MapOwl','hunter':'MapShade','heading':'MapDir','stone':'MapStone','hazard':'HazardCell'}.items():
  if a[k]!=b[k]:B1.add((t,i))
 if a['budget']%256!=b['budget']%256:B1.add(('BudgetLoTable',i))
 if a['budget']//256!=b['budget']//256:B1.add(('BudgetHiTable',i))
 for r in range(6):
  for mat in (a,b):
   assert all(0<=v<48 for v in mat['trees'])
  if {v for v in a['trees'] if v//8==r}!={v for v in b['trees'] if v//8==r}:B1.add(('Occ',i*6+r))
 for p0,(k,t) in enumerate(tables.items()):
  z=t['bytes']
  if i in (1,2,3):
   j=i+10
   for r in range(6):
    if z[i*6+r]!=z[j*6+r]:B3.add((k,i*6+r))
   continue
  for r in range(6):
   q=8*r+2*p0
   ba=set(a['trees']);bb=set(b['trees'])
   if not {q,q+1}&(ba^bb):continue
   offsets=(0,29,58,87) if p0%2==0 else (0,32,64,96)
   was=offsets[(q in ba)+2*(q+1 in ba)]
   now=offsets[(q in bb)+2*(q+1 in bb)]
   assert z[i*6+r]==was and now+29<256
   B3.add((k,i*6+r))
   if i>=12:
    where=96+(i-12)*6+r
    assert z[where]==was
    B3.add((k,where))
 if i in (1,2,3):
  # Conservatively count all row-selector fields touched, not guaranteed diff.
  for k in ('HazardRows','HazardX','HazardStone','StoneRowsG1','StoneKernelLo','StoneKernelHi','StoneUsesGrayX'):B3.add((k,i))
assert new[14]['trees']==base[14]['trees']
cnum=stats # all assertions passed
raw=np.load(ROOT/'results/raw_agent_trials.npz')
assert len(raw.files)==30*(len(POL)+3)
for tag in ('I','II'):
 for i,s in enumerate(x[tag],1):
  for p,t in s['agent'].items():
   a=raw[f'{tag}_{i:02}_{p}'];assert a.shape==(1024,8) and int(a[:,0].sum())==t['wins'] and int(a[:,1].sum())==t['first_wins']
res={'rom_unchanged_sha256':read('inputs/intake.json')['sha256'],'rooms':15,'raw_rows_checked':len(raw.files)*1024,'optimal_boundary_pass':15,'short_period_wins_outside_tutorial':0,'bank1_candidate_data_touches':len(B1),'bank3_candidate_data_touches_upper_for_listed_tables':len(B3),'bank1':sorted(B1),'bank3':sorted(B3),'scope':'Physical BYTE addresses not applied. Counts only existing listed data slots; stone/hazard selector work on transplanted slots and some pointer classes require native later. Budget reload changes code excluded.'}
write('results/model_validation.json',res)
print('MODEL REGRESSION PASS:',res['rooms'],'rooms;',res['raw_rows_checked'],'raw rows;',len(B1),len(B3),'candidate bank1/bank3 slots (static)')
