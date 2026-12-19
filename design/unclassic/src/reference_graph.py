#!/usr/bin/env python3
# Independent source-only coordinate solver, A1C main.asm Command/Patrol/ShadeDone/Restart.
# Usage: python independent_graph.py extracted_III output_dir
import sys,json,pathlib,itertools,collections as C
import numpy as np
from scipy.sparse import coo_matrix,eye
from scipy.sparse.linalg import spsolve
DIR='ESWN';DV=((1,0),(0,1),(-1,0),(0,-1))
def build(m,event=True,fire=False):
 start=(m['owl'],m['hunter'],m['heading'],0,0); floor=set(range(48))-set(m['trees']); rays={}
 for p,d in itertools.product(floor,range(4)):
  x,y=p%8,p//8;dx,dy=DV[d];r=[]
  for k in range(1,8):
   a,b=x+k*dx,y+k*dy;q=b*8+a
   if not (0<=a<8 and 0<=b<6 and q in floor):break
   r.append(q)
  rays[p,d]=r
 def patrol(h,a,shield):
  for j in range(4):
   d=(a+j)%4;r=rays[h,d]
   if r and r[0]!=shield:return r[0],d
  return h,a
 def edge(s,d):
  o,h,a,c,l=s;r=rays[o,d];path=r[:r.index(h)] if h in r else r
  if not path:return s,0,0,0,0,0
  if m['hazard'] in path:return (*start[:3],0,l),2,0,0,path.index(m['hazard'])+1,0
  dest=path[-1];h2,a2=patrol(h,a,dest);de=int((h2,a2)!=patrol(h,a,-1));stop=int(h in r)
  if dest==m['stone']:return None,3,de,stop,len(path),0
  count=min(m['threshold'],c+1) if event and m['kind']==2 else 0
  trig=int(event and not l and ((m['kind']==1 and de) or (m['kind']==2 and count>=m['threshold'])))
  return (dest,h2,a2,count,int(bool(l or trig))),1,de,stop,len(path),trig
 states=[start];ix={start:0};rows=[];E=[]
 def add(s):
  if s is None:return -1
  if s not in ix:ix[s]=len(states);states.append(s)
  return ix[s]
 for s in states:
  row=[edge(s,d) for d in range(4)];rows.append(row);E.append([add(x[0]) for x in row])
  if fire:add((*start[:3],0,s[-1]))
 return states,rows,np.array(E,np.int32),np.array([[e[1] for e in r] for r in rows],np.int8),ix

def reverse(E,K,mode=0,reset=None):
 n=len(E);dist=np.full(n,-1,np.int32);first=np.full(n,-1,np.int8);rev=[[] for _ in range(n)];q=C.deque()
 for i in range(n):
  for d in range(4):
   if K[i,d]==3 and dist[i]<0:dist[i]=1;first[i]=d;q.append(i)
   elif K[i,d]==1 or (mode and K[i,d]==2):rev[E[i,d]].append((i,d))
  if mode==2:rev[reset[i]].append((i,4))
 while q:
  j=q.popleft()
  for i,d in rev[j]:
   if dist[i]<0:dist[i]=dist[j]+1;first[i]=d;q.append(i)
 return dist,first

def markov(E,K,dist,policy):
 n=len(E);multi=5 if policy=='antirepeat' else 1;I=[];J=[];V=[];rew=[];win=[]
 for i in range(n):
  safe=np.flatnonzero((K[i]==1)|(K[i]==3)).tolist();opt=[d for d in safe if K[i,d]==3 or dist[E[i,d]]==dist[i]-1]
  for last in range(multi):
   ds=list(range(4)) if policy=='uniform' else np.flatnonzero(K[i]!=0).tolist() if policy=='nonblocked' else opt[:] if policy=='planner' else safe[:]
   if multi==5 and len(ds)>1 and last in ds:ds.remove(last)
   w=g=de=0.
   for d in ds:
    p=(.2/len(safe)+(.8/len(opt) if d in opt else 0)) if policy=='noisy' else 1/len(ds);k=K[i,d];g+=p*(k!=0);de+=p*(k==2)
    if k==3:w+=p
    else:I.append(i*multi+last);J.append(int(E[i,d])*multi+(d if multi==5 else 0));V.append(p)
   rew.append([1,g,de]);win.append(w)
 T=coo_matrix((V,(I,J)),shape=(n*multi,n*multi)).tocsr();w=np.array(win);r=np.array(rew);init=4 if multi==5 else 0
 def closure(A,seeds):
  seen=set(seeds);q=C.deque(seen)
  while q:
   i=q.popleft()
   for j in A.indices[A.indptr[i]:A.indptr[i+1]]:
    if j not in seen:seen.add(j);q.append(j)
  return seen
 reach=closure(T,[init]);towin=closure(T.T.tocsr(),np.flatnonzero(w).tolist());bad=reach-towin;active=sorted(reach&towin);res={'policy_states':len(reach),'closed_no_win_reachable_states':len(bad),'expected_attempts':None,'expected_glides':None,'expected_deaths':None,'eventual_win_probability':0.}
 if init in active:
  A=eye(len(active),format='csc')-T[active,:][:,active].tocsc();pos=active.index(init);res['eventual_win_probability']=float(spsolve(A,w[active])[pos])
  if not bad:
   val=spsolve(A,r[active]);res.update(zip(['expected_attempts','expected_glides','expected_deaths'],map(float,val[pos])));res['residual']=float(np.max(np.abs(A@val-r[active])))
 v=np.zeros(T.shape[0]);v[init]=1;PT=T.T.tocsr();med=p90=None;cdf={}
 for t in range(1,10001):
  v=PT@v;p=max(0.,min(1.,1-float(v.sum())))
  if med is None and p>=.5:med=t
  if p90 is None and p>=.9:p90=t
  if t in (100,1000,10000):cdf[str(t)]=p
  if p>1-1e-12:
   for h in (100,1000,10000):
    if h>t:cdf[str(h)]=p
   break
 return dict(res,median=med,p90=p90,cdf=cdf)

def periodic(E,K):
 wins=[]
 for n in range(1,5):
  for seq in itertools.product(range(4),repeat=n):
   s=t=death=0;seen=set()
   while (s,t%n) not in seen:
    seen.add((s,t%n));d=seq[t%n];t+=1;k=K[s,d]
    if k==3:wins.append((t,''.join(DIR[d] for d in seq),death));break
    death+=int(k==2);s=E[s,d]
 return {'patterns':340,'wins':len(wins),'best':sorted(wins)[:8]}

def main(root,out):
 maps=json.load(open(root/'maps.json'));raw=np.load(root/'raw_trials_and_graphs.npz',allow_pickle=False);metrics=[];adj={};diffs=[]
 for v,rooms in maps.items():
  for m in rooms:
   key=v+'_'+m['id'];st,row,E,K,ix=build(m);d,first=reverse(E,K);ss,rs,Es,Ks,_=build(m,False);ds,_=reverse(Es,Ks);sf,rf,Ef,Kf,xf=build(m,True,True);df,_=reverse(Ef,Kf);reset=[xf[(*sf[0][:3],0,s[-1])] for s in sf];dd,_=reverse(Ef,Kf,1);dr,_=reverse(Ef,Kf,2,reset)
   a=raw['graph_'+key];ai={tuple(x[:5]):x for x in a};mm=0
   for i,s in enumerate(st):
    if s not in ai:mm+=4;continue
    x=ai[s]
    for j,e in enumerate(row[i]):
     target=None if x[5+j]<0 else tuple(a[x[5+j],:5]);old=(target,int(x[9+j]),int(x[17+j]),int(x[21+j]))
     if old!=e[:4]:mm+=1;diffs.append([key,s,j,str(e[:4]),str(old)])
   def bypass(states,k):return sum(s[-1]==0 and k[i,j]==3 for i,s in enumerate(states) for j in range(4)) if m['kind'] else 0
   path='';i=0
   while first[i]>=0:
    j=int(first[i]);path+=DIR[j]
    if K[i,j]==3:break
    i=E[i,j]
   rec={'variant':v,'room':m['id'],'states':len(st),'edges':len(st)*4,'settled_states':len(ss),'settled_dead':int((ds<0).sum()),'dead':int((d<0).sum()),'shortest':int(d[0]),'max_recovery':int(d.max()),'event_bypass':bypass(st,K),'fire_states':len(sf),'fire_dead':int((df<0).sum()),'fire_bypass':bypass(sf,Kf),'fatal_shortcut_states':int((dd<df).sum()),'fire_shortcut_states':int((dr<df).sum()),'fatal_shortcut_start':int(dd[0]),'fire_shortcut_start':int(dr[0]),'witness':path,'archive_mismatched_edges':mm,'archive_extra_states':len(set(ai)-set(st)),'blocked':int((K==0).sum()),'fatal':int((K==2).sum()),'win':int((K==3).sum())}
   for p in ['uniform','nonblocked','hazardaware','antirepeat','planner','noisy']:rec[p]=markov(E,K,d,p)
   if v=='III':rec['periodic']=periodic(E,K)
   metrics.append(rec);adj[key]={'states':st,'next':E.tolist(),'kind':K.tolist(),'distance':d.tolist(),'first_safe_action':first.tolist(),'deflection':[[e[2] for e in rr] for rr in row],'P1_stop':[[e[3] for e in rr] for rr in row],'ray_length':[[e[4] for e in rr] for rr in row],'event_trigger':[[e[5] for e in rr] for rr in row],'fire_states':sf,'fire_next':Ef.tolist(),'fire_kind':Kf.tolist(),'fire_reset':reset,'fire_safe_distance':df.tolist(),'fatal_distance':dd.tolist(),'reset_distance':dr.tolist(),'settled_states':ss,'settled_next':Es.tolist(),'settled_kind':Ks.tolist(),'settled_distance':ds.tolist()}
   print(key,len(st),rec['dead'],rec['fire_dead'],rec['event_bypass'],mm,rec['shortest'],round(rec['hazardaware']['expected_glides'] or 0,3),flush=True)
 (out/'metrics.json').write_text(json.dumps(metrics,indent=2,default=lambda x:x.item()));(out/'adjacency.json').write_text(json.dumps(adj,separators=(',',':'),default=lambda x:x.item()));(out/'graph_diffs.json').write_text(json.dumps(diffs,indent=2,default=lambda x:x.item()))
 for v in maps:
  a=[x for x in metrics if x['variant']==v];print('TOTAL',v,{k:sum(x[k] for x in a) for k in ['states','edges','dead','fire_dead','event_bypass','archive_mismatched_edges','shortest']},{p:sum(x[p]['expected_attempts'] or 0 for x in a) for p in ['uniform','nonblocked','hazardaware','planner','noisy']},flush=True)
if __name__=='__main__':main(pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2]))
