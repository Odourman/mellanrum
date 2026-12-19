"""One-tree counterfactuals are tests, NOT part of the selected atlas."""
from pathlib import Path
import sys,json,collections as C,concurrent.futures as F
import numpy as np
W=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(W/'reference'))
from reference_graph import build,reverse
from exact import ALLOWED
def check(m):
 base=m['shortest']; tags=[]
 for j in sorted(ALLOWED-set([m['owl'],m['hunter']])):
  q={**m,'trees':sorted(set(m['trees'])^{j})}
  # P2 does not modify collision or pose transitions. Collapse is deliberately excluded.
  st,x,E,K,_=build(q,event=False);D,_=reverse(E,K)
  z=int(D[0]);trap=int(np.sum(D<1))
  tags.append(dict(cell=j,action='remove' if j in m['trees'] else 'add',optimal=z,delta=z-base if z>=1 else None,safe_trap_states=trap))
 rem=[x for x in tags if x['action']=='remove']
 def counts(a):return {k:sum(z for z in v) for k,v in [('changed_length',[q['delta'] not in (0,None) for q in a]),('unsolvable_start',[q['optimal']<1 for q in a]),('creates_traps',[q['safe_trap_states']>0 for q in a]),('unchanged_and_safe',[q['delta']==0 and q['safe_trap_states']==0 for q in a])]}
 return dict(tag=m['tag'],shortest=base,all=counts(tags),removals=counts(rem),witnesses=tags)
if __name__=='__main__':
 maps=json.loads(Path(sys.argv[1]).read_text())
 with F.ProcessPoolExecutor(max_workers=3) as pool:
  r=list(pool.map(check,maps))
 print(json.dumps(r,indent=2))
