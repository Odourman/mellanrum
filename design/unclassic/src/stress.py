"""Measured bounded host simulations and exact finite-state passes: no ROM or native test."""
import json,sys,itertools,collections as C,math,time
from pathlib import Path
import numpy as np
from reference_graph import build,reverse
ROOT=Path(__file__).resolve().parents[1]; out=ROOT/'results'
ms=json.loads((out/'maps.json').read_text())
N=256
words=[w for ln in range(1,5) for w in itertools.product(range(4),repeat=ln)]
wordarr=np.array([[w[i%len(w)] for i in range(192)] for w in words],dtype='u1')
POLS=('uniform','anti_repeat','wall_clockwise','nearest','plan1','plan3','plan5','learn4','optimal')
def man(q,goal):return abs(q%8-goal%8)+abs(q//8-goal//8)
def pmodel(st,E,K,dist,m):
 stay=np.arange(len(st))[:,None]; T=np.where(E>=0,E,stay)
 legal=K>0
 qu=lambda z:np.where(legal,z,-1e8)
 md=np.array([man(x[0],m['stone']) for x in st],float)
 heu=qu(np.where(K==3,100,np.where(K==2,-10,-md[T])))
 best=[heu]
 v=heu.max(1)
 for depth in range(2,6):
  vn=qu(np.where(K==3,100,np.where(K==2,-10,.90*v[T]-.40)))
  v=vn.max(1);best.append(vn)
 optim=qu(np.where(K==3,100,np.where(K==2,-1e5,-dist[T].astype(float))))
 return T,legal,heu,best,optim
def trial(policy,seed,st,E,K,dist,m):
 T,L,H,F,O=pmodel(st,E,K,dist,m)
 rng=np.random.default_rng(seed); dim=N
 x=np.zeros(dim,int); b=np.full(dim,m['budget'],int); wr=np.zeros(dim,int); deaths=wr.copy(); steps=wr.copy(); resets=wr.copy()
 live=np.ones(dim,bool); prev=np.full(dim,3,int); ii=np.arange(dim)
 learn=policy=='learn4'; hist=np.zeros((dim,len(st),4),dtype='u1') if learn else None
 for t in range(m['budget']*(4 if learn else 1)):
  if not live.any():break
  noise=rng.random((dim,4))
  if policy=='uniform':q=noise
  elif policy=='anti_repeat':q=noise-(np.arange(4)[None,:]==prev[:,None])*.8
  elif policy=='wall_clockwise':q=-((np.arange(4)[None,:]-prev[:,None]-1)%4)+.0001*noise
  elif policy=='nearest':q=H[x]+.01*noise
  elif policy in ('plan1','plan3','plan5'):q=F[int(policy[-1])-1][x]+(noise-.5)*np.where(K[x]==2,0.01,.60)
  elif learn:q=F[2][x]+noise-1.10*hist[ii,x,:]
  else:q=O[x]+.01*noise
  u=np.argmax(np.where(L[x],q,-1e9),axis=1)
  k=K[x,u];dest=T[x,u]
  assert np.all(k[live]>0)
  if learn:hist[ii[live],x[live],u[live]]+=1
  deaths+=live&(k==2); steps+=live; b-=live
  first=live&(k==3);wr[first]=1+resets[first]
  live&=k!=3
  x=np.where(live,dest,x);prev=np.where(live,u,prev)
  exhausted=live&(b==0)
  if learn:
   resets+=exhausted;live&=resets<4;x[exhausted]=0;b[exhausted]=m['budget']
  else:live&=~exhausted
 return np.stack((wr,steps,deaths,resets),axis=1)
def exact(E,K,B,L0):
 # Absorbing DP counts charged glides; blocked inputs can be ignored without altering uniform accepted choices.
 T=np.where(E>=0,E,0);legal=(K!=0);counts=legal.sum(1);v=np.zeros(len(K))
 win=(K==3).sum(1)
 for n in range(1,B+1):
  v=(win+(v[T]*((K==1)|(K==2))).sum(1))/counts
  if n<L0:assert v[0]==0
  if n==L0:assert v[0]>0
 return float(v[0])
def period(T,K,B):
 x=np.zeros(len(words),int);b=np.full(len(words),B);wins=np.zeros(len(words),bool);live=np.ones(len(words),bool);deaths=np.zeros(len(words),int)
 for d in wordarr.T:
  k=K[x,d];deaths+=live&(k==2);b-=live&(k!=0);wins|=live&(k==3)
  live&=(b>0)&~wins;x=np.where(live,T[x,d],x)
 return wins,deaths,live
def wilson(p,n):
 z=1.9599639845;mid=(p+z*z/(2*n))/(1+z*z/n);r=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n);return [round(mid-r,6),round(mid+r,6)]
def analyze():
 results=[]; raw={}; wins=[]; doors=[]
 for i,m in enumerate(ms):
  st,rows,E,K,_=build(m,event=False);d,first=reverse(E,K);assert len(st)==m['states'] and int(d[0])==m['shortest'] and (d>=1).all()
  T,L,H,F,O=pmodel(st,E,K,d,m)
  # Witness: greedy can be led from start into a safe state with longer path.
  Q=C.deque([(0,'')]);saw={0};bad=None
  for k in range(len(st)):
   while Q:
    j,pre=Q.popleft()
    for u in range(4):
     if K[j,u]!=1:continue
     z=int(E[j,u]);r=int(d[z])+1-int(d[j])
     if r>=3 and bad is None:bad=[pre,'ESWN'[u],r,int(d[z])]
     if z not in saw:saw.add(z);Q.append((z,pre+'ESWN'[u]))
   break
  # Maximum remaining deficit at first arrival along a shortest safe path, with finite budget.
  c=np.full(len(st),32767);c[0]=0;Q=C.deque([0])
  while Q:
   j=Q.popleft()
   for u in range(4):
    if K[j,u]==1 and c[E[j,u]]==32767:c[E[j,u]]=c[j]+1;Q.append(int(E[j,u]))
  deficit=(c+d-m['budget']);assert (c<32767).all()
  z=exact(E,K,m['budget'],m['shortest'])
  w,de,li=period(T,K,m['budget']);wins.append(w)
  raw[f'{m["tag"]}_graph']=np.column_stack((np.asarray(st,dtype='i2')[:,:3],E,K,d)).astype('i2')
  raw[f'{m["tag"]}_periodic']=np.column_stack((w,de,li)).astype('i2')
  rr={}
  for k,pol in enumerate(POLS):
   seed=7428113+i*11299+k*313
   a=trial(pol,seed,st,E,K,d,m); raw[f'{m["tag"]}_{pol}']=a.astype('i2')
   x=float(np.mean(a[:,0]>0));rr[pol]=dict(n=N,seed=seed,win=x,wilson95=wilson(x,N),first=float(np.mean(a[:,0]==1)),deaths=int(a[:,2].sum()))
   if pol=='optimal':assert np.all(a[:,0]>0) and np.all(a[:,1]==d[0])
  results.append(dict(tag=m['tag'],tier=m['tier'],walk_dp=z,strategies=rr,periodic=int(w.sum()),periodic_censored=int(li.sum()),bad_choice_witness=bad,first_arrival_deficit_max=int(max(deficit)),first_arrival_deficit_states=int(np.count_nonzero(deficit>0))))
  if (i%16)==15:print('Analyzed',i+1,flush=True)
 a=np.asarray(wins); train=[i for i,m in enumerate(ms) if m['family']<=6];held=[i for i,m in enumerate(ms) if m['family']>6]
 best=max(range(len(words)),key=lambda i:(int(a[train,i].sum()),-i))
 top=max(range(len(words)),key=lambda i:(int(a[:,i].sum()),-i))
 result=dict(rooms=results,policies=list(POLS),trial_columns=['attempt_of_win_zero_if_no_win','glides','deaths','budget_restarts'],trials=len(ms)*N*len(POLS),periodic_total=128*340,periodic_max_inputs=192,periodic_train_best={'word':''.join('ESWN'[i] for i in words[best]),'train_wins':int(a[train,best].sum()),'train_total':len(train),'held_wins':int(a[held,best].sum()),'held_total':len(held)},periodic_all_best={'word':''.join('ESWN'[i] for i in words[top]),'wins':int(a[:,top].sum())},tiers=[])
 for t in range(1,5):
  r=[x for x in results if x['tier']==t]
  result['tiers'].append({'tier':t,'mean':{p:float(np.mean([x['strategies'][p]['win'] for x in r])) for p in POLS},'uniform_exact':float(np.mean([x['walk_dp'] for x in r])),'periodic_hits':int(sum(x['periodic'] for x in r))})
 (out/'stress.json').write_text(json.dumps(result,indent=2)+'\n');np.savez_compressed(out/'stress-raw.npz',**raw)
if __name__=='__main__':analyze()
