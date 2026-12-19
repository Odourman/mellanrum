"""Generate long native controller sequences from one qualified native witness."""
import json,itertools,random,sys,hashlib
from pathlib import Path
w=Path(sys.argv[1]);out=w/'stress';out.mkdir(exist_ok=True)
t=(w/'repeat/tape.bin').read_bytes(); frames=json.loads((w/'repeat/frames.json').read_text())
modes=[bytes.fromhex(f[2])[0x26] for f in frames]
starts=[i for i in range(1,len(modes)) if modes[i-1]==8 and modes[i]==0]
assert len(starts)==2
a,b=starts
prefix=t[:a+1];cycle=t[a+1:b+1]
assert len(cycle)==488
boot=bytes(8)+bytes([8])+bytes(3)+bytes([1])+bytes(20)
def save(n,b):
 (out/f'{n}.tape').write_bytes(b)
 print(n,len(b),hashlib.sha256(b).hexdigest())
for k in range(4):save(f'wins-{k}',prefix+cycle*249+bytes(15))
save('idle-UC',boot+bytes(360000))
sw=bytes(8)+bytes([8,0])*1000+bytes(10)+bytes([9])*64+bytes(6)+bytes([1])*50+bytes(9)+bytes([4])*90+bytes(8)
save('panel',sw)
words=[x for n in range(1,5) for x in itertools.product((128,32,64,16),repeat=n)]
rng=random.Random(26276075);seq=bytearray();runs=[]
for j,p in enumerate(words):
 if j:seq+=bytes([4])*2+bytes(8)
 seq+=boot
 start=len(seq)
 for u in (p*10)[:10]:seq+=bytes([u])*rng.choice((1,2,4,8))+bytes(rng.choice((4,8,12,24)))
 runs.append(dict(start=start,end=len(seq),word=p))
save('periodic',seq)
(out/'periodic.json').write_text(json.dumps(runs))
for j in range(4):
 rng=random.Random(1912260+j);seq=bytearray(boot);resets=[]
 while len(seq)<25040:
  n=len(seq)
  if (n>0 and rng.random()<.020):
   resets.append(n);seq+=bytes([4|1|8])*rng.choice((1,3,15))+bytes(12)+boot
   continue
  u=rng.choice((0,1,16,32,128,64,16|8,128|1,128|64,16|32,1|128|16,8,2|64,0,1))
  seq+=bytes([u])*rng.choice((1,1,2,6,9,13,22,32))+bytes(rng.choice((0,2,3,10,18)))
 save(f'chaos-{j}',seq);(out/f'chaos-{j}.resets.json').write_text(json.dumps(resets))
