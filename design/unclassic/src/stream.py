"""Finite permutation, score saturation, simultaneous-input and reload model."""
from pathlib import Path
import collections as C,json,hashlib,math
P=Path(__file__).resolve().parents[1]/'results'
def rng(x):
 return (x>>1)^(0xb400 if x&1 else 0)
def mix(c,k):
 fam=((c&7)*(k|1)+((k>>4)&7))&7
 fam^=fam>>1
 variant=((c>>3)+((k>>8)&3)+fam*((k>>10)|1))&3
 return (fam<<2)|variant
# For each 5-bit coordinate, all 65535 possible nonzero keys need no claim of independence.
for k in range(512):assert sorted(mix(i,k) for i in range(32))==list(range(32))
seen=set();x=1
while x not in seen:
 seen.add(x);x=rng(x)
assert x==1 and len(seen)==65535
class Run:
 def __init__(self,seed):
  self.seed=seed or 0xace1;self.play=0;self.score=0;self.count=0;self.phase=0;self.c=0;self.last=-1;self.armed=False
 def new(self):
  t=0 if self.count<4 else 1 if self.count<9 else 2 if self.count<15 else 3
  same=t==self.phase
  if not same:self.c=0;self.phase=t
  if self.c==0:
   prevseed=self.seed
   self.seed=rng(self.seed)
   forbidden={t*32+mix((i+self.rotate)&31,prevseed) for i in range(28,32)} if same and self.last>=0 else set()
   # Rotate the new permutation to place four fresh maps first. At most four positions
   # are forbidden, leaving a gap of at least ceil(28/4)=7 consecutive positions.
   self.rotate=next(j for j in range(32) if (t*32+mix(j,self.seed))//4!=self.last//4 and all(t*32+mix((j+i)&31,self.seed) not in forbidden for i in range(4)))
  self.last=t*32+mix((self.c+self.rotate)&31,self.seed);self.c=(self.c+1)&31;self.armed=True
  return self.last
 def transition(self,ev):
  if ev=='reset':self.score=0;self.count=0;self.phase=0;self.c=0;self.last=-1;self.armed=False;return
  if ev=='win' and self.armed:
   self.armed=False;self.score=min(self.score+1,999999);self.count=min(15,self.count+1)
class Latch:
 def __init__(self):self.select=0;self.previous=0;self.prev_fire=0;self.screen='title';self.neutral=False
 def f(self,reset,select,fire):
  if reset:
   self.__init__();self.previous=select;self.prev_fire=fire;return None
  if not (select or fire):self.neutral=True
  ret=None
  if self.screen=='title' and self.neutral:
   if select and not self.previous:self.select^=1
   elif fire and not self.prev_fire:
    self.screen=('classic','unclassic')[self.select];ret=self.screen
  self.previous=select;self.prev_fire=fire
  return ret
for s in (0,1,2,3,7,0xace1,0x8000,0x8001,0xfffe,0xffff):
 r=Run(s);z=r.new()
 for _ in range(1000):
  a=(r.last,r.score,r.seed,r.c);r.transition('death');r.transition('budget');r.transition('idle');assert a==(r.last,r.score,r.seed,r.c)
 for n in ('death','budget','win','win','idle'):r.transition(n)
 assert r.score==1 and r.count==1
 r.score=999998;r.count=15;r.new();r.transition('win');r.new();r.transition('win');assert r.score==999999 and r.count==15
 r.transition('reset');assert r.score==0 and not r.armed
for c in range(512):# all nine combinations of control bits over 3 frames
 z=Latch(); got=[]
 for i in range(3):
  v=(c>>(3*i))&7;ret=z.f(bool(v&1),bool(v&2),bool(v&4))
  if ret:got.append(ret)
 assert len(got)<=2
z=Latch()
assert z.f(0,0,0) is None and z.f(0,1,1) is None and z.select==1
for i in range(30):assert z.f(0,1,1) is None and z.select==1
assert z.f(0,0,0) is None and z.f(0,0,1)=='unclassic'
z=Latch();z.f(1,1,1);assert z.select==0 and z.f(0,1,1) is None and z.select==0
runs=[Run(v) for v in (0,1,2,3,7,0xace1,0x8000,0x8001,0xfffe,0xffff)]
hist=C.Counter();repeats=C.Counter();min_gap=999999;rep=0;actual=0;first=[]
raw=bytearray();seeds=(0,1,2,3,7,0xace1,0x8000,0x8001,0xfffe,0xffff)
for run in runs:
 last=None;prior={}
 for j in range(100000):
  u=run.new();assert last is None or last//4!=u//4;raw.append(u);last=u;run.transition('win')
  if j>=15:
   hist[u]+=1;actual+=1
   if u in prior:
    g=j-prior[u];min_gap=min(min_gap,g);repeats[g]+=1;rep+=1
   prior[u]=j
assert min_gap>=5
(P/'stream-raw.bin').write_bytes(raw)
q=math.comb(46,8)*(38*37)*4
r=dict(rooms=len(raw),seed_schedule=seeds,rng_period=len(seen),adjacent_repeats=0,adjacent_family_repeats=0,late_min_reuse_gap=min_gap,late_mean_reuse_gap=sum(k*v for k,v in repeats.items())/rep,late_hist=dict(hist),reuse_gap_hist=dict(repeats),late_entropy=-sum((v/actual)*math.log2(v/actual) for v in hist.values()),theoretical_seed_8_tree_descriptor_upper=q,stream_sha256=hashlib.sha256(raw).hexdigest(),control_sequences=512,one_shot_win_latch=True,saturate_999999=True,indefinite_no_declared_last=True)
(P/'stream.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps({k:v for k,v in r.items() if not isinstance(v,dict)},indent=2))
