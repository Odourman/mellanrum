"""Quantify whether completely removing P1 changes the shortest glide graph."""
import json,collections as C
from pathlib import Path
w=Path(__file__).resolve().parents[1]/'results'
M=json.loads((w/'maps.json').read_text())
out=[]
for m in M:
 tree=set(m['trees'])
 start=m['owl'];goal=m['stone'];danger=m['hazard'];q=C.deque([(start,0)]);seen={start};n=None
 while q:
  u,d=q.popleft()
  if u==goal:n=d;break
  for dx,dy in ((1,0),(0,1),(-1,0),(0,-1)):
   x,y=u%8,u//8
   while 0<=x+dx<8 and 0<=y+dy<6 and (y+dy)*8+x+dx not in tree:
    x,y=x+dx,y+dy
    if y*8+x==danger:break
   v=y*8+x
   if v not in seen and v!=danger:seen.add(v);q.append((v,d+1))
 out.append({'tag':m['tag'],'no_p1_L':n,'with_p1_L':m['shortest']})
print(C.Counter('no_solution_without_P1' if x['no_p1_L'] is None else 'different_shortest' if x['no_p1_L']!=x['with_p1_L'] else 'same_shortest' for x in out))
(w/'ablation.json').write_text(json.dumps(out,indent=2)+'\n')
