"""Exhaustive directed reachability on immutable fixed maps. Model, not emulator."""
import json,collections, pathlib,hashlib
R=pathlib.Path(__file__).resolve().parent
M=json.loads((R/'base/work/locked_maps.json').read_text()); O=json.loads((R/'base/test/oracle_data.json').read_text()); D=((1,0),(0,1),(-1,0),(0,-1))
def step(p,d,t):
 x,y=p%8+D[d][0],p//8+D[d][1]
 return y*8+x if 0<=x<8 and 0<=y<6 and y*8+x not in t else p
def raw(m,s,a):
 o,h,d=s; t=set(m['trees']); z=o
 if o==m['stone']:return s,False,False
 while (q:=step(z,a,t|{h}))!=z:z=q
 if z==o:return s,False,False
 touch=step(z,a,t)==h
 for i in range(4):
  nd=(d+i)%4;q=step(h,nd,t|{z})
  if q!=h:return (z,q,nd),True,touch
 return (z,h,d),True,touch
def graph(m,threshold,winfirst):
 start=(m['owl'],m['hunter'],m['heading'],0); st=[start]; ix={start:0}; E=[]; Rev=collections.defaultdict(list); SafeRev=collections.defaultdict(list); ZeroRev=collections.defaultdict(list); counts=collections.Counter(); par={}; examples={}; hazard=[]
 for i,s in enumerate(st):
  row=[]
  for a in range(4):
   z,legal,touch=raw(m,s[:3],a); reset=False; warn=s[3]; terminal=s[0]==m['stone']
   if legal:
    warn= int(touch) if threshold else 0
    reset=bool(threshold and touch and (threshold==1 or s[3]) and not(winfirst and z[0]==m['stone']))
   out=start if reset else (*z,warn)
   if out not in ix:ix[out]=len(st);st.append(out);par[ix[out]]=(i,a)
   j=ix[out];row.append((j,legal,touch,reset));Rev[j].append(i)
   if not reset:SafeRev[j].append(i)
   if not reset and not touch:ZeroRev[j].append(i)
   for k,v in [('terminal',terminal),('blocked',not legal and not terminal),('legal',legal),('contact',touch),('reset',reset),('first_warning',legal and touch and not s[3] and threshold==2 and not reset),('clear',legal and not touch and s[3]),('contact_on_goal',legal and touch and z[0]==m['stone']),('lethal_on_goal',reset and z[0]==m['stone'])]:
    if v:
     counts[k]+=1
     if k not in examples:
      path=[];cur=i
      while cur:cur,b=par[cur];path.append('ESWN'[b])
      examples[k]={'state':s,'direction':'ESWN'[a],'path':''.join(reversed(path))+'ESWN'[a],'out':out}
  E.append(row)
 goals=[i for i,s in enumerate(st) if s[0]==m['stone']]
 def distances(rev):
  ds={i:0 for i in goals};q=collections.deque(goals)
  while q:
   j=q.popleft()
   for i in rev[j]:
    if i not in ds:ds[i]=ds[j]+1;q.append(i)
  return ds
 ds=distances(Rev);safe=distances(SafeRev);zero=distances(ZeroRev)
 def witness(d,allow):
  if 0 not in d:return None
  i=0;path=[];contacts=0
  while d[i]:
   a,(j,l,t,r)=next((a,e) for a,e in enumerate(E[i]) if allow(e) and d.get(e[0],999999)==d[i]-1);path.append('ESWN'[a]);contacts+=t;i=j
  return {'path':''.join(path),'contacts':contacts}
 # minimal warnings over no-reset paths, 0-1 BFS from initial
 md={0:0};q=collections.deque([0])
 while q:
  i=q.popleft()
  for j,l,t,r in E[i]:
   if r:continue
   v=md[i]+t
   if v<md.get(j,999999):md[j]=v;(q.append if t else q.appendleft)(j)
 result={'map':m['id'],'threshold':threshold,'winfirst':winfirst,'states':len(st),'edges':4*len(st),'goals':len(goals),'optimum':ds.get(0),'no_reset_optimum':safe.get(0),'zero_contact_optimum':zero.get(0),'dead':len(st)-len(ds),'needs_reset':len(st)-len(safe),'max_no_reset_distance':max(safe.values(),default=None),'min_contacts_no_reset':min((md[g] for g in goals if g in md),default=None),'forced_reset_states':sum(all(e[3] for e in row if e[1]) and any(e[1] for e in row) for row in E),'mean_safe_legal':sum(e[1] and not e[3] for row in E for e in row)/max(1,len(st)-len(goals)),'counts':dict(counts),'no_reset_witness':witness(safe,lambda e:not e[3]),'zero_contact_witness':witness(zero,lambda e:not e[3] and not e[2]),'examples':examples}
 return result,st,E
if __name__=="__main__":
 results=[]
 for m in M:
  o=O[m['id']];assert all(raw(m,tuple(s),a)[0]==tuple(o['states'][o['edges'][i][a]]) for i,s in enumerate(o['states']) for a in range(4))
  for n,w in [(0,True),(1,False),(1,True),(2,False),(2,True)]:
   r,_,_=graph(m,n,w);results.append(r)
   if n==0:assert r['states']==len(o['states']) and r['optimum']==m['L']
   print(m['id'],n,w,r['states'],r['no_reset_optimum'],r['zero_contact_optimum'],r['needs_reset'],r['counts'].get('reset',0))
 (R/'results/damage_model.json').write_text(json.dumps(results,indent=2)+'\n')
 for n,w in [(0,True),(1,False),(1,True),(2,False),(2,True)]:
  a=[r for r in results if (r['threshold'],r['winfirst'])==(n,w)]; print('SUMMARY',n,w,'states',sum(r['states'] for r in a),'edges',sum(r['edges'] for r in a),'solvable',sum(r['no_reset_optimum'] is not None for r in a),'dead',sum(r['dead'] for r in a),'needs reset',sum(r['needs_reset'] for r in a),'zero contact maps',sum(r['zero_contact_optimum'] is not None for r in a),'reset edges',sum(r['counts'].get('reset',0) for r in a),'forced states',sum(r['forced_reset_states'] for r in a))
