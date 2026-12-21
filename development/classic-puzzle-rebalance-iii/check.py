import os,re,sys,json,itertools
from pathlib import Path
import numpy as np
from collections import deque
sys.path.insert(0,sys.argv[1])
from independent_graph import build,reverse,DIR
room=[]
for line in Path('ORDER.txt').read_text().split('Kortaste säkra')[0].splitlines():
 if not re.match(r'^\d\d  ',line):continue
 i,o,h,a,s,b,B,*occ=line.split(); occ=list(map(lambda x:int(x,16),occ));o,h,a,s,b,B=map(int,(o,h,a,s,b,B));ts=[8*y+x for y,v in enumerate(occ) for x in range(8) if v>>x&1]
 assert len({o,h,s,b})==4 and not {o,h,s,b}&set(ts)
 m=dict(id=i,owl=o,hunter=h,heading=a,stone=s,hazard=b,budget=B,trees=ts,occ=occ,kind=0)
 st,raw,E,K,_=build(m,event=False);d,first=reverse(E,K);assert min(d)>0
 nx=np.maximum(E,0);go=np.where(K==3,1,np.where(K==1,1+d[nx],10000));opt=go==d[:,None]; seen={0}; worst=0
 for n in range(9):
  worst=max(worst,max((n+int(d[j]) for j in seen),default=0))
  seen={int(E[j,k]) for j in seen for k in range(4) if K[j,k]==1}
 choices={0};one=0;route='';j=0;deaths={}
 for n in range(int(d[0])):
  one=max(one,max(n+int(go[v,k]) for v in choices for k in range(4) if K[v,k] in (1,3)))
  choices={int(E[v,k]) for v in choices for k in range(4) if opt[v,k] and K[v,k]==1}
  k=int(first[j]);route+=DIR[k];j=int(E[j,k])
 for j,v in enumerate(st):
  for k in range(4):
   if K[j,k]==2 and 'representative' not in deaths: deaths['representative']=(v[:3],DIR[k])
 if int(i)>=4:assert B>=max(worst,one),(i,B,worst,one)
 mask=K!=0;p=mask/np.maximum(1,mask.sum(axis=1))[:,None]; win=(p*(K==3)).sum(axis=1);val=win*0
 for n in range(B):val=win+(p*(K!=3)*val[nx]).sum(axis=1)
 m.update(states=len(st),shortest=int(d[0]),route=route,prefix8=worst,single_error=one,uniform=float(val[0]),death=deaths)
 print(i,len(st),d[0],B,worst,one,f'{100*val[0]:.6f}%',route)
 room.append(m)
assert [m['shortest'] for m in room]==[3,13,14,16,18,19,20,21,23,24,25,27,28,30,32]
assert sum(m['states'] for m in room)==9996
Path('MAPS.json').write_text(json.dumps(room,indent=2))
