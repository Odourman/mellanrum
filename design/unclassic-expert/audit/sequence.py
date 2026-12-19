"""Non-cryptographic atlas-choice model: existing 16-bit Galois gameplay LFSR."""
import json,sys,collections as C,math
from pathlib import Path
M=json.loads(Path(sys.argv[1]).read_text())
bins=[[i for i,m in enumerate(M) if m['tier']==t] for t in (1,2,3,4)]
assert all(len(q)==32 for q in bins)
fam=[str(x.get('global_family',x['family'])) for x in M]
STRIDE=7
assert math.gcd(STRIDE,65535)==1
def adv(s):
 for _ in range(STRIDE):s=(s>>1)^(0xb400 if s&1 else 0)
 return s
discard=C.Counter();pairs=C.Counter();per=[C.Counter() for _ in bins]; perpair=[set() for _ in bins];lags=[];full=[];attract=C.Counter();early=C.Counter()
for state in range(256):
 seed=state|((state^255)<<8);s=seed
 cur=bins[0][state&31]
 last={cur:0}
 for score in range(1,4097):
  tier=0 if score<=4 else 1 if score<=9 else 2 if score<=19 else 3
  q=bins[tier]
  for attempt in range(1,257):
   s=adv(s);new=q[s&31]
   if fam[new]!=fam[cur] and new!=cur:break
  else:raise AssertionError('no bounded acceptance')
  assert s and new!=cur and fam[new]!=fam[cur]
  discard[attempt]+=1;per[tier][new]+=1;pairs[str(cur)+'>'+str(new)]+=1
  if cur in q:perpair[tier].add((cur,new))
  if score<=20:early[score]+=1
  if new in last:lags.append(score-last[new])
  last[new]=score
  cur=new
# Exhaustively bound any constant previous family when there is one chosen map per family in a band.
s=1;seen=set();seq=[]
while s not in seen:
 seen.add(s);s=adv(s);seq.append(s&31)
assert len(seen)==65535
runmax={}
for tier,q in enumerate(bins,1):
 for f in set(fam):
  bad={j for j,i in enumerate(q) if fam[i]==f}
  assert len(bad)<32
  if not bad:continue
  # The repeated prefix also covers cyclic runs crossing the last address.
  n=maxrun=0
  for k in seq+seq[:256]:
   n=(n+1) if k in bad else 0;maxrun=max(maxrun,n)
  runmax[(tier,f)]=maxrun+1
print(json.dumps(dict(choice_trials=256*4096,same_map=0,same_family=0,fresh_seed_count=256,period_raw=65535,raw_lfsr_steps_per_draw=STRIDE,max_draws_proven=max(runmax.values()),draws=discard,bands=[dict(tier=i+1,probes=sum(a.values()),min_map=min(a.values()),max_map=max(a.values()),all_maps=len(a),observed_internal_pairs=len(perpair[i]),entropy=-sum((n/sum(a.values()))*math.log2(n/sum(a.values())) for n in a.values())) for i,a in enumerate(per)], repeat_min=min(lags),repeat_average=sum(lags)/len(lags),repeat_max=max(lags)),indent=2))
