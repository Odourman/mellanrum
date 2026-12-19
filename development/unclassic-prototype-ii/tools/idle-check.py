"""Use the prior qualified cold controller prefixes; native final SHA observer."""
import hashlib,concurrent.futures as C,json,os,subprocess as S,sys,gzip,shutil
import numpy as np
from pathlib import Path
w,p,rom=map(lambda x:Path(x).resolve(),sys.argv[1:])
expected=hashlib.sha256(rom.read_bytes()).hexdigest()
dest=w/'evidence/classic-idle'
obs=p/'delivery/payload/evidence/tools/observer-final.so'
def test(i):
 d=dest/f'{i:02}';d.mkdir(parents=True,exist_ok=True)
 sm=p/'idle-classic'/f'{i:02}'/'summary.json'
 targ=json.loads(sm.read_text())
 t=p/'idle-classic'/f'{i:02}'/'idle.tape'; assert hashlib.sha256(t.read_bytes()).hexdigest()==targ['tape_sha']
 summary=d/'result.json'
 if summary.exists() and json.loads(summary.read_text())['rom']==expected:return json.loads(summary.read_text())
 out=d/'frames.bin'
 with (d/'run.log').open('w') as log:S.run([str(p/'fast-uc'),str(obs),str(rom),str(t),str(out)],stdout=log,stderr=S.STDOUT,check=True)
 a=np.memmap(out,dtype=np.uint8,mode='r').reshape(-1,136); tail=a[targ['cold_prefix_frames']:];assert len(tail)==360000
 for x,y in targ['fields'].items(): assert np.all(tail[:,int(x)]==y),(i,x,y)
 ro=hashlib.sha256(out.read_bytes()).hexdigest()
 with (d/'frames.bin.gz').open('wb') as f,gzip.GzipFile(filename='',mode='wb',fileobj=f,compresslevel=2,mtime=0) as z, out.open('rb') as raw:shutil.copyfileobj(raw,z)
 out.unlink()
 sr=dict(room=i,rom=expected,raster=262,idle_frames=len(tail),tape=targ['tape_sha'],raw=ro,fields=targ['fields'])
 summary.write_text(json.dumps(sr,indent=2)); print(json.dumps(sr),flush=True);return sr
with C.ThreadPoolExecutor(max_workers=int(os.environ.get('IDLE_JOBS','6'))) as pool:r=list(pool.map(test,range(1,16)))
assert sum(x['idle_frames'] for x in r)==5400000
(dest/'INDEX.json').write_text(json.dumps(r,indent=2))
