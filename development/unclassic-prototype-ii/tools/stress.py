"""Generate physical-controller stresses and reduce native 136-byte observations."""
from pathlib import Path
import numpy as np,sys,json,random,hashlib,subprocess as S,gzip,shutil,concurrent.futures
w,p,rom=map(lambda x:Path(x).resolve(),sys.argv[1:]); out=w/'evidence/native/stress';out.mkdir(parents=True,exist_ok=True)
obs=p/'delivery/payload/evidence/tools/observer-final.so'
romsha=hashlib.sha256(rom.read_bytes()).hexdigest()
def prefix(k):return bytes(8)+bytes([8])+bytes(3+((k-4)&7))+bytes([1])+bytes(8)
def controls():
 rnd=random.Random(741222)
 for k in range(8):yield f'idle-{k}',prefix(k)+bytes(2048)
 for k in range(8):
  b=bytearray(prefix(k))
  while len(b)<len(prefix(k))+4096:
   v=rnd.choice([0,1,1,0,8,2,16,32,64,128,16|32,128|64,1|128|16,1|64,1|8])
   b+=bytes([v])*rnd.randint(1,38)
  yield f'chaos-{k}',bytes(b)[:len(prefix(k))+4096]
def test(elem):
 name,t=elem; d=out/name;d.mkdir(exist_ok=True)
 tape,raw=d/'tape.bin',d/'rows.bin';tape.write_bytes(t)
 with (d/'run.log').open('w') as f:S.run([str(p/'fast-uc'),str(obs),str(rom),str(tape),str(raw)],stdout=f,stderr=S.STDOUT,check=True)
 a=np.memmap(raw,'u1','r').reshape(-1,136)
 k=int(name.split('-')[-1]);start=len(prefix(k))
 score=np.zeros(len(a),dtype=np.int32)
 for z in reversed(range(0x76,0x79)):
  b=a[:,z].astype(np.int32); score=score*100+(b>>4)*10+(b&15)
 dif=np.diff(score); changes=np.flatnonzero(dif!=0)
 # Score increment must be exactly +1 from a real newly settled owl in central goal.
 assert np.all(dif[changes]==1)
 for i in changes:assert a[i,0]==27 and a[i,7]!=0 and a[i+1,0x26]==8,(name,i)
 old=a[start:,0x7a]; c=np.flatnonzero(old[1:]!=old[:-1])+start
 assert np.array_equal(c,changes[changes>=start])
 assert np.all((old>=8)&(old<16))
 if name.startswith('idle'):
  assert not len(changes) and np.all(a[start:,0x7a]==8+k) and np.all(a[start:,0x26]==0)
  assert len(a)-start==2048 and np.all(a[start:,7:9]==0)
 r=dict(name=name,rom=romsha,frames=len(a),after_launch=len(a)-start,actual_wins=len(changes),map_selection_changes=len(c),raster='262 after cold',tape_sha=hashlib.sha256(t).hexdigest(),raw_sha=hashlib.sha256(raw.read_bytes()).hexdigest())
 with (d/'rows.bin.gz').open('wb') as f,gzip.GzipFile(filename='',mode='wb',fileobj=f,compresslevel=2,mtime=0) as z,raw.open('rb') as u:shutil.copyfileobj(u,z,1<<20)
 raw.unlink(); (d/'result.json').write_text(json.dumps(r,indent=2)); print(json.dumps(r),flush=True);return r
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:r=list(pool.map(test,controls()))
(out/'INDEX.json').write_text(json.dumps(r,indent=2))
