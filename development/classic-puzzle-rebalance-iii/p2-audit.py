import os,re,gzip,sys,json,subprocess as S
from pathlib import Path
import numpy as np
from concurrent.futures import ThreadPoolExecutor
P,R=map(Path,sys.argv[1:]);obs=P/'delivery/payload/evidence/tools/observer-final.so'
M=json.loads(Path('NATIVE-MAPS.json').read_text())
def case(i):
 prefix=(Path('final-cases')/f'{i}-password'/'case.tape').read_bytes();pre=len(prefix);n=9600
 D=Path('p2')/f'{i:02}';D.mkdir(exist_ok=True,parents=True)
 t=D/'tape';out=D/'new.raw';t.write_bytes(prefix+bytes(n))
 with (D/'run.log').open('w') as f:S.run(['./fast',str(obs),'src/candidate.bin',str(t),str(out)],stdout=f,stderr=S.STDOUT,check=True)
 old=D/'old.raw'
 with (D/'base.log').open('w') as f:S.run(['./fast',str(obs),'BASE/1/candidate.bin',str(t),str(old)],stdout=f,stderr=S.STDOUT,check=True)
 a=np.fromfile(old,'u1').reshape(-1,136)[pre:]
 b=np.fromfile(out,'u1').reshape(-1,136)[pre:]
 assert a.shape==b.shape==(n,136) and np.all(a[:,5]==i-1) and np.all(b[:,5]==i-1)
 def stat(x):
  q=x[:,0x11]>=64
  up=np.flatnonzero(q&~np.r_[False,q[:-1]])
  down=np.flatnonzero(q&~np.r_[q[1:],False])
  return dict(waves=len(up),active=int(q.sum()),lengths={int(l):int(c) for l,c in zip(*np.unique(down-up+1,return_counts=True))})
 q={'room':i,'frames':n,'old':stat(a),'new':stat(b)}
 print(q,flush=True);return q
with ThreadPoolExecutor(4) as e:
 x=list(e.map(case,range(1,16)))
Path('p2/RESULT.json').write_text(json.dumps(x,indent=2))
for l,h in [(0,5),(5,10),(10,15)]:
 print('act',sum(r['old']['waves'] for r in x[l:h]),sum(r['new']['waves'] for r in x[l:h]),sum(r['old']['active'] for r in x[l:h]),sum(r['new']['active'] for r in x[l:h]),flush=True)
