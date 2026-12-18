#!/usr/bin/env python3
"""Frozen-ROM map intake plus deterministic candidate screening, not native evidence.
python screen.py FROZEN_BUILD1 DESIGN_III_DIR INDEPENDENT_DIR OUTDIR [mutations_per_room]
The independent model is loaded from the archived, manifest-verified original.
"""
import collections as C, hashlib, importlib.util, json, pathlib as P, random, re, sys
import numpy as np
build, design, independent, out=map(P.Path,sys.argv[1:5])
limit=int(sys.argv[5]) if len(sys.argv)>5 else 1600
out.mkdir(parents=True,exist_ok=True)
rom=(build/'candidate.bin').read_bytes()
assert hashlib.sha256(rom).hexdigest()=='bdb2815763295a46c2459c43e4e605f6de803c78ebf2bddd31cfd35f94672a7b'
symbols={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s', (build/'candidate.sym').read_text(), re.M)}
def data(bank,k,n):
    i=bank*4096+symbols[k]-0xf000
    return rom[i:i+n]
def read(p):return json.loads(p.read_text())
def write(p,v):(out/p).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
spec=importlib.util.spec_from_file_location('independent_graph',independent/'independent_graph.py')
q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
fields={'owl':'MapOwl','hunter':'MapShade','heading':'MapDir','stone':'MapStone','hazard':'HazardCell','kind':'EventKind','threshold':'EventThreshold','frames':'EventFrames','flags':'EventFlags','tail':'EventTail'}
maps=read(design/'maps.json')['III']; oracle=read(independent/'adjacency.json')
budgets=[a+256*b for a,b in zip(data(1,'BudgetLoTable',15),data(1,'BudgetHiTable',15))]
assert len(maps)==len(budgets)==15
for i,m in enumerate(maps):
    assert all(m[k]==data(1,v,15)[i] for k,v in fields.items()),m
    j=data(1,'MapOcc',15)[i];occ=data(1,'Occ',90)[j:j+6]
    assert m['trees']==[j for j in range(48) if occ[j//8] & (1<<(j%8))],m
    if i:assert m['password']==f"{data(1,'CodeHi',14)[i-1]:02x}{data(1,'CodeLo',14)[i-1]:02x}"
    a=oracle['III_'+m['id']]
    ss,rr,E,K,_=q.build(m)
    assert [list(s) for s in ss]==a['states'] and E.tolist()==a['next'] and K.tolist()==a['kind'],m['id']
    d,_=q.reverse(E,K); assert d.tolist()==a['distance']
    print('BASE',m['id'],len(ss),int(d[0]),budgets[i],flush=True)
write('baseline.json',[dict(m,budget=b) for m,b in zip(maps,budgets)])
def measure(m):
    st,rows,E,K,_=q.build(m,event=True,fire=True)
    d,first=q.reverse(E,K)
    if d[0]<0:return 'unsolvable',None
    if (d<0).any():return 'dead_end',None
    if m['kind'] and any(not s[-1] and 3 in K[i] for i,s in enumerate(st)):return 'event_bypass',None
    idx=0; path=''; flat=[]; n=0; roots=[]; j=0
    while True:
        step=int(first[idx]);path+=q.DIR[step];edge=rows[idx][step]
        good=sum(v in (1,3) for v in K[idx]);n+=good>1
        flat.append([st[idx][0],step,*edge[2:]])
        j+=edge[4]
        if K[idx,step]==3:break
        idx=int(E[idx,step])
    for step in range(4):
        k=K[0,step]
        if k==1:roots.append(1+int(d[E[0,step]]))
        elif k==3:roots.append(1)
    return 'ok',dict(L=int(d[0]),state_count=len(st),max_recovery=int(d.max()),p90_recovery=float(np.percentile(d,90)),path=path,decision_points=n,deflections=sum(z[2] for z in flat[:-1]),p1_stops=sum(z[3] for z in flat),cells=j,initial_safe=len(roots),initial_fatal=int((K[0]==2).sum()),first_branch_lengths=roots)
def screening(i,m):
    rng=random.Random(711329+i)
    targets=[2,4,5,6,7,8,9,10,10,11,12,13,14,15,16]
    target=targets[i]; old=set(m['trees'])
    fixed={m['stone'],m['hazard']}
    # Keep kernel-selected rows untouched; preserve outer border and unique FRY-alternate silhouettes.
    alt={12:96,13:102,14:108}.get(i)
    pf=[data(3,k,114) for k in ('PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo')]
    eligible=[c for c in range(48) if c//8 not in (0,5,m['stone']//8,m['hazard']//8) and (alt is None or pf[(c%8)//2][alt+c//8]==pf[(c%8)//2][i*6+c//8])]
    _,base=measure(m); assert base
    best=[]; rejected=C.Counter(); seen=set()
    for attempt in range(limit):
        trees=old.symmetric_difference(rng.sample(eligible,min(len(eligible),rng.choices((0,1,2,3,4),(1,4,4,2,1))[0])))
        floor=list(set(range(48))-trees-fixed)
        o=m['owl'] if m['owl'] in floor and rng.random()<.25 else rng.choice(floor)
        h=m['hunter'] if m['hunter'] in floor and m['hunter']!=o and rng.random()<.30 else rng.choice([c for c in floor if c!=o])
        head=rng.randrange(4)
        key=(o,h,head,tuple(sorted(trees)))
        if key in seen or key==(m['owl'],m['hunter'],m['heading'],tuple(m['trees'])): continue
        seen.add(key)
        new=dict(m,owl=o,hunter=h,heading=head,trees=list(key[3]))
        why,d=measure(new)
        if not d:rejected[why]+=1;continue
        if d['initial_fatal'] and i<3:rejected['intro_fatal']+=1;continue
        if not target-2<=d['L']<=target+3 or d['L']<2:rejected['distance_band']+=1;continue
        # A directional tape changed meaningfully; diversify decisions and P1 agency, not repetitions.
        if d['path']==base['path']:rejected['same_route']+=1;continue
        s=-4*abs(d['L']-target)+.6*len(trees^old)+.48*d['decision_points']+.8*min(3,d['p1_stops'])+.6*min(3,d['deflections'])-.22*max(0,d['max_recovery']-target-5)-.035*d['cells']
        if i==0:s-=.02*d['state_count']+.5*d['initial_safe']
        best.append((round(s,4),attempt,new,d))
    best.sort(reverse=True)
    print('SEARCH',m['id'],len(seen),dict(rejected),'accepted',len(best), 'best',best[0][3] if best else None,flush=True)
    return dict(room=m['id'],attempted=limit,unique=len(seen),rejected=dict(rejected),qualifying=len(best),baseline=base,top=[dict(rank_score=s,attempt=a,map=k,metrics=d) for s,a,k,d in best[:12]])
res=[]
for i,m in enumerate(maps):
    res.append(screening(i,m))
    write('screening.json',res)
