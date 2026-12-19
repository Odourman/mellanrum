"""Generate deterministic controller bitmasks, not game or emulator state writes."""
from itertools import product
from pathlib import Path
import sys,random,json
w=Path(sys.argv[1]); d=w/'stress'
c=(w/'campaign/campaign.tape').read_bytes()
pattern_sets=[x for n in range(1,5) for x in product((128,32,64,16),repeat=n)]
rng=random.Random(26276015); band=bytearray(); trials=[]
for j,p in enumerate(pattern_sets):
 r=(j*7)%15+1
 prefix=(w/f'cases/{r:02}-password/case.tape').read_bytes()
 if j:band.extend(bytes([4])*2+bytes(8))
 band.extend(prefix)
 i=len(band)
 for u in (p*12)[:12]:
  band.extend(bytes([u])*rng.choice((1,2,4,8))+bytes(rng.choice((4,8,12,24))))
 trials.append(dict(room=r,start=i,end=len(band),word=p))
(d/'periodic.tape').write_bytes(band);(d/'periodic.json').write_text(json.dumps(trials,indent=2))
# Deep per-room pressure with no forced reset to permit genuine death/budget loops.
for r in range(1,16):
 prefix=(w/f'cases/{r:02}-password/case.tape').read_bytes()
 rng=random.Random(260072620+r);t=bytearray(prefix)
 for i in range(300):
  u=rng.choice([16,32,64,128,16|64,16|128,32|128,32|64,16|32,64|128,15,0,1,128|1,8])
  t.extend(bytes([u])*rng.choice((1,1,1,2,3,7,10,26,38))+bytes(rng.choice((0,1,3,5,12,20))))
  if i%50==0:t.extend(bytes(100))
 t.extend(bytes(256));(d/f'random-{r:02}.tape').write_bytes(t)
for r in (1,8,15):
 frame=json.loads((w/'campaign/campaign.json').read_text())['rooms'][r-1]['start_frame']
 (d/f'reset-{r:02}.tape').write_bytes(c[:frame+1]+bytes([1|4|8|128,1,1])+bytes(12)+bytes([1])+bytes(5)+bytes([1])+bytes(20))
print('340 distinct periodic words:',len(band),'frames; chaotic room tapes',sum(p.stat().st_size for p in d.glob('random-*.tape')))
