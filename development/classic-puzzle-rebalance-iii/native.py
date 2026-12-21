import os,sys,json,subprocess as S,concurrent.futures as C,hashlib,collections
from pathlib import Path
import numpy as np
W=Path.cwd();P,R=map(Path,sys.argv[1:3])
ro=W/'src/candidate.bin';sha=hashlib.sha256(ro.read_bytes()).hexdigest()
obs=P/'delivery/payload/evidence/tools/observer-final.so'
M=json.loads(Path('NATIVE-MAPS.json').read_text());U=json.loads((R/'model/ACTIVE.json').read_text())
def rd(p):return json.loads(p.read_text())
def make(j):
 k,i,t,f,ref=j; d=W/'native'/k/str(i);d.mkdir(exist_ok=True,parents=True)
 file=d/'result.json'
 if file.exists() and rd(file)['sha']==sha:return rd(file)
 p=d/'tape'; o=d/'raw'; lp=d/'run.log'
 completed=(p.exists() and p.read_bytes()==t and o.exists() and o.stat().st_size==136*len(t) and lp.exists() and f'tape={len(t)} bad=0 ' in lp.read_text())
 if not completed:
  p.write_bytes(t)
  with lp.open('w') as log:S.run([str(W/'fast'),str(obs),str(ro),str(p),str(o)],stdout=log,stderr=S.STDOUT,check=True)
 A=np.memmap(o,'u1','r').reshape(-1,136);assert len(A)==len(t)
 q=dict(sha=sha,tag=k,i=i,frames=len(A),rawSHA=hashlib.sha256(o.read_bytes()).hexdigest(),tapeSHA=hashlib.sha256(t).hexdigest())
 if f:
  a=A[-360000:];assert len(a)==360000
  for x,y in f.items():assert np.all(a[:,int(x)]==y),(k,i,x,y)
  if k=='classic-idle':
   events=a[:,0x3c] # replace by symbol-resolved sampler below
   syms=(W/'src/candidate.sym').read_text().splitlines(); ii=next(int(s.split()[1],16)-128 for s in syms if s.startswith('presencePhase '))
   a1=(a[:,ii]>=64);q.update(activeFrames=int(a1.sum()),waves=int(np.count_nonzero(a1[1:]&~a1[:-1]))+int(a1[0]))
  q['idle']=360000
  o.unlink()
 else:
  wins=np.flatnonzero((A[1:,0x26]==0)&(A[:-1,0x26]==8))+1
  rows=list(__import__('csv').DictReader(ref.read_text().splitlines()[1:]))
  ix=np.array([int(x['frame'])-1 for x in rows]); assert len(wins)==len(rows)
  assert np.max(np.abs(wins-ix))<=1,(i,wins[:10],ix[:10])
  assert list(A[wins,0x7a]-8)==[int(z['new_map']) for z in rows]
  assert list(A[wins,0x79].astype(int)+256*A[wins,0x7b].astype(int))==[int(z['new_rng']) for z in rows]
  for n,a in enumerate(A[wins],1):assert int(''.join(f'{v:02x}' for v in a[0x76:0x79][::-1]))==n
  q.update(wins=len(wins),arcs=sorted(set((int(x['old_map']),int(x['new_map'])) for x in rows)),timingOffset=sorted(set((wins-ix).tolist())))
  o.unlink()
 file.write_text(json.dumps(q,indent=2));print(q,flush=True);return q
js=[]
for i,m in enumerate(M,1):
 p=P/'idle-classic'/f'{i:02}';a=rd(p/'summary.json');f=a['fields'];f.update({'0':m['owl'],'1':m['hunter'],'2':m['heading'],'3':m['stone'],'51':m['budget']})
 prefix=(W/'final-cases'/f'{i}-password'/'case.tape').read_bytes()
 js.append(('classic-idle',i,prefix+bytes(360000),f,None))
D=R/'evidence/native'; z=rd(D/'prefix/INDEX.json')
for a,m in zip(z,U):
 k=a['map'];s=a['starting_score'];seed=a['starting_rng']
 t=(D/'prefix'/f'{k}.tape').read_bytes();assert hashlib.sha256(t).hexdigest()==a['tape_sha']
 f={0:m['owl'],1:m['hunter'],2:m['heading'],3:27,4:15,5:15,7:0,8:0,0x26:0,0x2b:0,0x2c:0,0x33:m['budget'],0x36:0,0x79:seed&255,0x7a:k+8,0x7b:seed>>8,128:6,129:1,134:1,135:1}
 for j in range(3):f[0x76+j]=int(str(s//(100**j)%100),16)
 js.append(('unclassic-idle',k,t+bytes(360000),f,None))
for t in sorted(D.glob('batch-*.tape')):
 js.append(('wins',t.stem,t.read_bytes(),None,t.with_suffix('.csv')))
with C.ThreadPoolExecutor(max_workers=8) as pool:
 fut=[pool.submit(make,j) for j in js]
 err=[str(x.exception()) for x in C.as_completed(fut) if x.exception()]
 print('ERRORS',err,flush=True)
 if err:sys.exit(1)
 Path('native/INDEX.json').write_text(json.dumps([x.result() for x in fut],indent=2))
