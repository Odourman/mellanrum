from pathlib import Path
import numpy as np,subprocess as S,sys,random,json,hashlib
from concurrent.futures import ThreadPoolExecutor
P=Path(sys.argv[1]);obs=P/'delivery/payload/evidence/tools/observer-final.so'
rom=Path('src/candidate.bin');sha=hashlib.sha256(rom.read_bytes()).hexdigest()
M=json.loads(Path('NATIVE-MAPS.json').read_text())
def run(j):
 k,i,t=j
 d=Path('stress')/k/str(i);d.mkdir(exist_ok=True,parents=True)
 (d/'tape').write_bytes(t)
 with (d/'run.log').open('w') as f:S.run(['./fast',str(obs),str(rom),str(d/'tape'),str(d/'raw')],stdout=f,stderr=S.STDOUT,check=True)
 a=np.fromfile(d/'raw','u1').reshape(-1,136)
 v={'sha':sha,'suite':k,'room':i,'frames':len(a),'tape_sha':hashlib.sha256(t).hexdigest(),'raster_err':int(np.count_nonzero(a[1:,128]!=6)),'death_episodes':int(np.count_nonzero((a[1:,0x2b]>0)&(a[:-1,0x2b]==0))),'mode_changes':int(np.count_nonzero(a[1:,0x26]!=a[:-1,0x26]))}
 assert v['raster_err']==0
 print(v,flush=True);return v
J=[]
for i in range(1,16):
 t=(Path('final-cases')/f'{i}-password'/'case.tape').read_bytes()
 rng=random.Random(92127+i)
 out=bytearray(t)
 while len(out)<len(t)+8192:
  u=rng.choice([0,0,1,1,8,16,32,64,128,17,33,65,129,160,40,4 if len(out)==len(t) else 0])
  out.extend(bytes([u])*rng.choice((1,2,7,9,16,31,44)))
  out.extend(bytes(rng.choice((0,2,5,9,20))))
 J.append(('chaos',i,bytes(out)))
with ThreadPoolExecutor(4) as E:
 x=list(E.map(run,J))
Path('stress/RESULT.json').write_text(json.dumps(x,indent=2))
