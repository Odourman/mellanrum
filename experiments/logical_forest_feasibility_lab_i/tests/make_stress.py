import json, random
from pathlib import Path
D=Path('stress6');D.mkdir(exist_ok=True)
seq=Path('play/mask.txt').read_text().splitlines();states=[json.loads(s) for s in Path('play/state.jsonl').read_text().splitlines()]
for room in [7,10,14]:
 n=next(i for i,_,s in states if s['mode']==1 and s['room']==room)+1
 assert states[n-1][2]['phase']==0
 for kind in ['idle','random']:
  q=D/f'{room+1:02d}_{kind}';q.mkdir(exist_ok=True);rng=random.Random(2600+room)
  N=132000 if room==2 and kind=='idle' else 12000
  tail=['0000']*N if kind=='idle' else [f'{rng.choice([0,0,0,1,16,32,64,128,17,33,65,129,4]):04x}' for _ in range(N)]
  # bit2 SELECT per pinned Stella wrapper
  q.joinpath('profile.mask').write_text('\n'.join(seq[:n]+tail)+'\n');q.joinpath('meta.json').write_text(json.dumps({'room':room,'kind':kind,'prefix':n,'count':N,'seed':2600+room}))
