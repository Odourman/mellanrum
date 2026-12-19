#!/usr/bin/env python3
"""Exact minimum immediate reversals over any safe winning path, for each charge horizon."""
from pathlib import Path
import json
import numpy as np
from strategy import build,reverse
w=Path(__file__).resolve().parent
M=json.loads((w.parent/'design'/'FINAL_SELECTION.json').read_text())
out=[]
for m in M:
 S,R,E,K,_=build(m,event=True);dist,_=reverse(E,K);B=m['budget'];Z=len(S); inf=1000
 val=np.full((Z,5),inf,dtype=np.int16);table=[]
 rows=np.arange(Z)
 T=np.maximum(E,0)
 for n in range(1,B+1):
  scores=np.stack([val[T[:,k],k] for k in range(4)],1)
  scores=np.where(K==3,0,np.where(K==1,scores,inf))
  val=np.stack([np.min(scores.astype(np.int16)+np.array([int(p<4 and ((p+2)&3)==k) for k in range(4)],dtype=np.int16),axis=1) for p in range(5)],1)
  table.append(int(val[0,4]))
 d=int(dist[0]);y=table[-1]
 assert table[d-1]<inf and all(x==inf for x in table[:d-1]) and y<=table[d-1]
 out.append(dict(tag=m['tag'],tier=m['tier'],shortest=d,budget=B,reversals_on_shortest=table[d-1],min_reversals_within_actual_budget=y,shortest_winning_length_allowing_min_reversals=table.index(y)+1,tradeoff=[[n+1,t] for n,t in enumerate(table) if n>=d-1 and (n==d-1 or t<table[n-1])]))
(w/'final'/'REVERSAL_BUDGET.json').write_text(json.dumps(out,indent=2)+'\n')
for x in sorted(out,key=lambda a:-a['min_reversals_within_actual_budget'])[:12]:print(x)
