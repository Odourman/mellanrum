"""Physical one-opening model. Tick abstraction: at most one action before each movement;
origin protection conservatively retained through the tick; no joystick schedule guarantee."""
from pathlib import Path
import json,collections,dataclasses
D=((1,0),(0,1),(-1,0),(0,-1)); WAIT=(-1,-1); STONE=(-2,-2)
ROOT=Path(__file__).resolve().parent
rooms=json.loads((ROOT/'rooms.json').read_text())
def base_tree(r,x,y):return not (1<=x<=8 and 1<=y<=6) or bool(r['rows'][y] & (1<<min(x,9-x)))
def key(x,y):return y*16+x
def passable(r,x,y,o):return 1<=x<=8 and 1<=y<=6 and (not base_tree(r,x,y) or key(x,y)==o)
def initial(r):return (1,r['sy'],r['heading'],r['polarity'],-1,0,0 if r['presence'] else 2)
def stone(r):return 4,r['ty']
def exit(r):return 8,r['ey']
def won(r,s):return s[:2]==exit(r)
def actions(r):return [WAIT,STONE]+[(x,y) for y in range(1,7) for x in range(1,9) if base_tree(r,x,y)]
def transition(r,s,a):
 x,y,d,p,o,t,n=s; events=[]; old=key(x,y)
 if a==STONE:p^=1;events.append('stone')
 elif a!=WAIT:
  ax,ay=a
  if not base_tree(r,ax,ay) or a in (s[:2],stone(r),exit(r)) or key(ax,ay)==o or o==old:return None,('denied',)
  target=key(9-ax,ay)
  if target==o:o=-1;t=0;events.append('close')
  else:o=target;t=r['echo'];events.append('open')
 if n==1:p^=1;n=2;events.append('presence_flip')
 tx,ty=exit(r) if p else stone(r);dist=abs(x-tx)+abs(y-ty)
 dirs=[(d+i)%4 for i in (0,1,3,2)]
 if dist==0 and not p:dirs=[];events.append('hold')
 else:dirs.sort(key=lambda q:abs(x+D[q][0]-tx)+abs(y+D[q][1]-ty)-dist)
 for q in dirs:
  nx,ny=x+D[q][0],y+D[q][1]
  if passable(r,nx,ny,o):x,y,d=nx,ny,q;events.append('move');break
 if (x,y)==exit(r):return (x,y,d,p,o,t,n),tuple(events+['win'])
 if n==0 and (x,y)==stone(r):n=1;events.append('presence_warning')
 if o!=-1 and r['echo']:
  t=max(0,t-1)
  if t==0 and o not in (old,key(x,y)):o=-1;events.append('regrow')
 assert passable(r,x,y,o)
 return (x,y,d,p,o,t,n),tuple(events)
def graph(r):
 s=initial(r);g={};rev={};q=collections.deque([s]);seen={s};goals=[];e=0
 assert all(not base_tree(r,*c) for c in (s[:2],stone(r),exit(r)))
 aa=actions(r)
 while q:
  u=q.popleft();g[u]=[]
  if won(r,u):goals.append(u);continue
  for a in aa:
   v,ev=transition(r,u,a);e+=1
   if v is None:continue
   g[u].append((a,v,ev));rev.setdefault(v,[]).append(u)
   if v not in seen:seen.add(v);q.append(v)
 ds={v:0 for v in goals};q=collections.deque(goals)
 while q:
  for u in rev.get(q.popleft(),[]):
   if u not in ds:ds[u]=1+min(ds[v] for a,v,ev in g[u] if v in ds);q.append(u)
 return s,g,ds,e
def witness(r,g,s,ban=lambda a:False):
 q=collections.deque([s]);p={s:None}
 while q:
  u=q.popleft()
  if won(r,u):
   z=[]
   while p[u] is not None:
    v,a,ev=p[u];z.append({'before':v,'action':a,'after':u,'events':ev});u=v
   return z[::-1]
  for a,v,ev in g[u]:
   if v not in p and not ban(a):p[v]=(u,a,ev);q.append(v)
 return None
def audit(r):
 s,g,ds,e=graph(r);w=witness(r,g,s);idle={};u=s
 while u not in idle and not won(r,u):idle[u]=True;u,_=transition(r,u,WAIT)
 alt=None
 for z in w or []:
  if z['action'] not in (WAIT,STONE):
   alt=witness(r,g,s,lambda a:a==z['action'])
   if alt:break
 critical=None
 for z in w or []:
  u=z['before'];opts=[(a,v,ev) for a,v,ev in g[u] if v in ds and ds[v]>=ds[u] and v!=u]
  if opts:
   a,v,ev=opts[0];critical={'before':u,'action':a,'after':v,'recovery':witness(r,g,v)};break
 return dict(id=r['id'],states=len(g),edges=e,dead=len(g)-len(ds),solved=w is not None,shortest=len(w or []),idle_win=won(r,u),tree_required=witness(r,g,s,lambda a:a not in (STONE,WAIT)) is None,stone_required=witness(r,g,s,lambda a:a==STONE) is None,left_required=witness(r,g,s,lambda a:a[0]>4) is None,right_required=witness(r,g,s,lambda a:0<a[0]<=4) is None,witness=w,alternative=alt,critical=critical)
if __name__=='__main__':
 results=[]
 for r in rooms:
  z=audit(r);results.append(z);print({k:v for k,v in z.items() if k not in ('witness','alternative','critical')},flush=True)
 (ROOT/'audit.json').write_text(json.dumps(results,indent=2))
