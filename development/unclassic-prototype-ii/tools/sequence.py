"""Enumerate the ROM's map selector; no emulator result claimed here."""
import collections,json,math
from pathlib import Path
def adv(s):
 return (s>>1)^(0xb400 if s&1 else 0)
def pick(s,k):
 n=0
 while True:
  s=adv(s); n+=1
  d=s&7
  if d:return s,(k+d)&7,n
def best_cyclic_period(seq):
 from array import array
 prefix=array('I',[0])*len(seq)
 for i in range(1,len(seq)):
  j=prefix[i-1]
  while j and seq[i]!=seq[j]:j=prefix[j-1]
  prefix[i]=j+(seq[i]==seq[j])
 k=len(seq)-prefix[-1]
 return k if len(seq)%k==0 else len(seq)
def main():
 s=1;seen=set();runs=0;worst=0;delta=[]
 while s not in seen:
  seen.add(s);s=adv(s)
  if s&7:runs=0;delta.append(s&7)
  else:runs+=1;worst=max(worst,runs)
 assert len(seen)==65535 and s==1 and len(delta)==57344
 ds=bytes(delta)
 n=1_048_576;c=collections.Counter();pairs=collections.Counter();lag=[];samples=[];retry=collections.Counter()
 # All 256 real seed frames, 4096 wins each. Separate seed runs do not generate fake edges.
 for frame in range(256):
  s=frame+256*(frame^255); k=frame&7
  last=[None]*8
  last[k]=0
  for i in range(1,4097):
   s,j,h=pick(s,k)
   assert k!=j and s
   if last[j] is not None:lag.append(i-last[j])
   last[j]=i;c[j]+=1;pairs[str(k)+':'+str(j)]+=1;retry[h]+=1
   if frame==0 and i<=32:samples.append(j)
   k=j
 assert sum(c.values())==n and len(pairs)==56
 print(json.dumps(dict(choice_trials=n,seeds=256,choices_per_seed=4096,counts=c,pairs=pairs,rejections=retry,min_repeat_distance=min(lag),avg_repeat_distance=sum(lag)/len(lag),max_repeat_distance=max(lag),complete_cycle=dict(lfsr_steps=len(seen),accepted=len(delta),max_draws=worst+1,delta_period=best_cyclic_period(ds),sum_deltas_mod_8=sum(delta)%8),seed0_first32=samples),indent=2))
if __name__=='__main__':main()
