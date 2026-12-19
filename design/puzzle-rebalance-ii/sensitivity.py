#!/usr/bin/env python3
"""Model-only stress sensitivity. Contrasts never become candidate geometry."""
from evaluate import *
out=[]
for i,m in enumerate(read('results/selected.json')):
 budget=m['budget']; g=bundle(m); d=g[5]; score=[]
 for j,B in enumerate((max(1,budget-8),budget,budget+8)):
  rc,_=sim(g,B,'beam3',76022190+i*200,1024)
  sc,_=sim(g,B,'beam5',76122190+i*200,1024)
  score.append({'budget':B,'exact_uniform':exact_uniform(g,B),'beam3':rc,'beam5':sc})
 heading=[]
 for j in range(4):
  st,rows,E,K,_=graph(dict(m,heading=j),True)
  d,_=q.reverse(E,K)
  heading.append({'heading':q.DIR[j],'distance':int(d[0]),'unsafe_recovery_states':int((d<0).sum()),'states':len(st)})
 out.append({'slot':m['id'],'protected_heading':q.DIR[m['heading']],'budget':score,'diagnostic_heading_changes':heading})
write('results/sensitivity.json',out)
print('SENSITIVITY PASS',len(out),'× 3 budget shelves × 2 seeded policies;',len(out)*4,'heading cases')
