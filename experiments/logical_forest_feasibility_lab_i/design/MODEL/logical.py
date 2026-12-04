"""Finite configuration/flight model. 1=left gap,2=right gap; no ROM."""
from itertools import product
from collections import deque
from pathlib import Path
import json, random
ROOT=Path(__file__).resolve().parents[1]
D=((1,0),(0,1),(-1,0),(0,-1))
def load(n):return json.loads((ROOT/'ROOMS'/n).read_text())
def save(n,o):(ROOT/n).write_text(json.dumps(o,ensure_ascii=False,indent=2))
def plans(r):return product(range(3),repeat=len(r['pairs']))
def lookup(r):return {(x,y):(i,1 if x<5 else 2) for i,(l,y) in enumerate(r['pairs']) for x in (l,9-l)}
def launch(r,p):return (4,r['ty'],r['heading'],0,tuple(p))
def win(r,s):return s[:2]==(8,r['ey'])
def base(r,x,y):return not(1<=x<=8 and 1<=y<=6) or bool(r['rows'][y]&(1<<min(x,9-x)))
def edit(r,p,x,y,protected=(),locked=()):
 v=lookup(r).get((x,y))
 if not v:return None
 i,side=v;target=3-side
 if p[i]==side or i in locked:return None
 if p[i]==target and (9-x,y) in protected:return None
 return p[:i]+(0 if p[i]==target else target,)+p[i+1:]
def neighbors(r,p,protected=(),locked=()):
 for l,y in r['pairs']:
  for x in (l,9-l):
   q=edit(r,p,x,y,protected,locked)
   if q is not None:yield (x,y),q

def tick(r,s,m='R',ab='',lk=None):
 x,y,d,f,p=s;lk=lookup(r) if lk is None else lk
 order=[d,(d+1)&3,(d+3)&3,(d+2)&3]
 if m=='L' or (m=='R' and f&1):order=[d,(d+3)&3,(d+1)&3,(d+2)&3]
 if m=='rightfirst':order=[(d+1)&3,d,(d+3)&3,(d+2)&3]
 if m in ('G','A','red'):
  tx,ty=(8,r['ey']) if m=='G' else (4,r['ty'])
  if m=='red' and (x,y)==(tx,ty):return s
  order.sort(key=lambda q:abs(x+D[q][0]-tx)+abs(y+D[q][1]-ty),reverse=m=='A')
 ox,oy=x,y
 for q in order:
  nx,ny=x+D[q][0],y+D[q][1];v=lk.get((nx,ny))
  if not base(r,nx,ny) or (v is not None and p[v[0]]==v[1]):x,y,d=nx,ny,q;break
 if (x,y)==(8,r['ey']):return x,y,d,f,p
 if ab!='nopres' and r.get('presence_row')==y and oy!=y:f|=1
 e=r.get('echo')
 if e and ab!='noecho':
  if not f&2 and e['row']==y and oy!=y:f|=4
  if f&4:
   i=e['pair'];l,yy=r['pairs'][i];gap=(l if p[i]==1 else 9-l,yy)
   if not p[i] or gap not in ((ox,oy),(x,y)):
    p=p[:i]+(0,)+p[i+1:];f=(f|2)&~4
 return x,y,d,f,p

def flight(r,p,m='R',ab='',lk=None):
 lk=lookup(r) if lk is None else lk;s=launch(r,p);seen=set();path=[s]
 while not win(r,s) and s not in seen:
  seen.add(s);s=tick(r,s,m,ab,lk);path.append(s)
 return win(r,s),path

def cost(p,q):return sum(0 if a==b else 2 if a and b else 1 for a,b in zip(p,q))
def trace_edits(r,p,q):
 out=[]
 for i,(a,b) in enumerate(zip(p,q)):
  l,y=r['pairs'][i]
  if a==b:continue
  if a:out.append((9-l if a==1 else l,y))
  if b:out.append((9-l if b==1 else l,y))
 return out

def evaluate(r,m='R',ab='',details=True):
 lk=lookup(r);wins=[];paths={};allp=list(plans(r));init=(0,)*len(r['pairs']);states=bad=trans=0;physical_cache={};rr={**r,'echo':None,'presence_row':None}
 for p in allp:
  ok,path=flight(r,p,m,ab,lk)
  if ok:wins.append(p);paths[p]=path
  if not details:continue
  trans+=sum(1 for _ in neighbors(r,p))
  for s in set(path):
   if win(r,s):continue
   states+=1;key=(s[0],s[1],s[2],s[4]);v=physical_cache.get(key)
   if v is None:
    u=(s[0],s[1],s[2],0,s[4]);seen=set()
    while u[:2]!=(4,r['ty']) and u not in seen:
     seen.add(u);u=tick(rr,u,'red','nopres',lk)
    v=u[:2]==(4,r['ty']);physical_cache[key]=v
   bad+=not v
 domains=[sorted(set(p[i] for p in wins)) for i in range(len(r['pairs']))]
 z={'id':r['id'],'model':m,'ablation':ab,'pairs':len(r['pairs']),'configs':len(allp),'wins':len(wins),'rate':len(wins)/len(allp),'min_edits':min((cost(init,p) for p in wins),default=-1),'domains':domains,'essential':sum(len(v)==1 for v in domains),'nontrivial':sum(len(v)<3 for v in domains),'closed_required':sum(v==[0] for v in domains),'distinct_paths':len(set(tuple(s[:2] for s in paths[p]) for p in wins)),'min_flight':min((len(paths[p])-1 for p in wins),default=-1),'winning_plans':[list(p) for p in wins]}
 if not details:return z
 adj={p:list(neighbors(r,p)) for p in allp};assert all(edit(r,q,*a)==p for p,v in adj.items() for a,q in v)
 dist={p:0 for p in wins};q=deque(wins)
 while q:
  p=q.popleft()
  for a,v in adj[p]:
   if v not in dist:dist[v]=dist[p]+1;q.append(v)
 dep=[]
 for i in range(len(domains)):
  for j in range(i+1,len(domains)):
   rel=set((p[i],p[j]) for p in wins)
   if len(rel)<len(domains[i])*len(domains[j]):dep.append([i,j,sorted(rel)])
 best=min(wins,key=lambda p:(cost(init,p),len(paths[p]),p)) if wins else None
 alternatives=[] if best is None else [list(p) for p in wins if tuple(s[:2] for s in paths[p])!=tuple(s[:2] for s in paths[best])]
 locks=r.get('hybrid',[]);locked_dead=[]
 if locks:
  for v in product(range(3),repeat=len(locks)):
   if any(v) and not any(all(a==0 or p[i]==a for i,a in zip(locks,v)) for p in wins):locked_dead.append(list(v))
 z.update(flight_states=states,plan_edges=trans,recall_checks=states,physical_fail=bad,dead_plans=len(allp)-len(dist),dead_flight_states=0 if wins else states,max_recovery_edits=max(dist.values(),default=-1),dependencies=dep,critical=[] if best is None else [[list(a),list(q)] for a,q in adj[best] if dist.get(q,1)>0],best=None if best is None else list(best),alternative=alternatives[:2],path=None if best is None else paths[best],alt_paths=[paths[tuple(p)] for p in alternatives[:2]],hybrid_dead_partial=locked_dead)
 return z
