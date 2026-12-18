#!/usr/bin/env python3
"""Replay genuine campaign controller prefix then 360,000 uninterrupted neutral frames per room."""
import pathlib as P,sys,gzip,json,hashlib,concurrent.futures as C,subprocess as S,shutil,os,fcntl
import numpy as np
rom,obs,exe,campaign,maps,out=map(P.Path,sys.argv[1:]);maps=json.loads(maps.read_text());camp=json.loads((campaign/'campaign.json').read_text());tape=(campaign/'campaign.tape').read_bytes();sha=hashlib.sha256(rom.read_bytes()).hexdigest();assert sha==camp['rom_sha256']
def room(k):
 d=out/f'{k+1:02}';d.mkdir(parents=True,exist_ok=True)
 with (d/'worker.lock').open('w') as f:
  fcntl.flock(f,fcntl.LOCK_EX)
  return acquire(k,d)
def acquire(k,d):
 log=d/'summary.json'
 if log.exists():
  v=json.loads(log.read_text())
  if v['rom']==sha and v['idle']==360000:return v
 m=maps[k]; start=camp['rooms'][k]['start_frame']+1
 t=d/'idle.tape';raw=d/'frames.raw'
 expected=tape[:start]+bytes(360000)
 old_log=(d/'native.log').read_text() if (d/'native.log').exists() else ''
 already=raw.exists() and raw.stat().st_size==136*len(expected) and t.exists() and t.read_bytes()==expected and f'tape={len(expected)} bad=0' in old_log
 if not already:
  if os.environ.get('MELL_IDLE_REDUCE_ONLY')=='1':return None
  t.write_bytes(expected)
  with (d/'native.log').open('w') as f:S.run([exe.resolve(),obs,rom,t,raw],stdout=f,stderr=S.STDOUT,check=True)
 a=np.memmap(raw,dtype='u1',mode='r').reshape(-1,136)
 assert len(a)==start+360000
 a=a[start:]
 fields={0:m['owl'],1:m['hunter'],2:m['heading'],3:m['stone'],4:k,5:k,7:0,8:0,0x26:0,0x2b:0,0x2c:0,0x33:m['budget']%256,0x36:m['budget']//256,128:6,129:1,134:1,135:1}
 for x,y in fields.items():assert np.all(a[:,x]==y),(k,x,y)
 with (d/'frames.raw.gz').open('wb') as f,gzip.GzipFile(filename='',mode='wb',fileobj=f,compresslevel=2,mtime=0) as z,raw.open('rb') as src:shutil.copyfileobj(src,z,1<<20)
 r={'rom':sha,'room':k+1,'idle':len(a),'raster':262,'stack_observer':'NOT_RUN: idle captures have no active bus hook','fields':fields,'raw_sha':hashlib.sha256(raw.read_bytes()).hexdigest(),'tape_sha':hashlib.sha256(t.read_bytes()).hexdigest(),'cold_prefix_frames':start}
 log.write_text(json.dumps(r,indent=2)+'\n');raw.unlink()
 print(json.dumps(r),flush=True);return r
with C.ThreadPoolExecutor(max_workers=int(os.environ.get('MELL_IDLE_WORKERS','8'))) as pool:r=list(pool.map(room,range(15)))
r=[x for x in r if x is not None]
if os.environ.get('MELL_IDLE_REDUCE_ONLY')!='1':assert sum(x['idle'] for x in r)==5400000
(out/'idle-index.json').write_text(json.dumps(r,indent=2)+'\n')
