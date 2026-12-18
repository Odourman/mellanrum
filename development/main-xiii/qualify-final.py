"""Actual native campaign fixture/continuous-idle qualification on exact ROM."""
import concurrent.futures as C, subprocess as S, json, os, numpy as np, pathlib as P, hashlib,gzip,sys,time,shutil
R=P.Path.cwd();O=R/'runs/production/qualification';O.mkdir(exist_ok=True,parents=True)
rom=R/'runs/production/first/candidate.bin'
core=R/'inputs/closure/observer/deps/observer-final.so'
romSHA=hashlib.sha256(rom.read_bytes()).hexdigest()
assert romSHA=='bdb2815763295a46c2459c43e4e605f6de803c78ebf2bddd31cfd35f94672a7b'
def run(name):
 d=O/name;d.mkdir(exist_ok=True);summary=d/'summary.json'
 if summary.exists():
  r=json.loads(summary.read_text())
  if r['pass'] and r['rom_sha256']==romSHA:return r
 raw=d/'frames.raw'
 meta=json.load(open(R/'runs/tapes'/f'{name}.json'));tape=R/'runs/tapes'/f'{name}.tape';payload=tape.read_bytes();start=time.monotonic()
 with (d/'run.log').open('w') as f:p=S.run([str(R/'runs/fast_native'),str(core),str(rom),str(tape),str(raw)],stdout=f,stderr=S.STDOUT)
 a=np.fromfile(raw,dtype='u1').reshape(-1,136);n=len(a);lines=a[:,128].astype('u2')+256*a[:,129].astype('u2');err=[]
 checks=0
 for q in meta.get('checks',[]):
  if q['frame']>=n:err.append({'not_run':q['label']});break
  row=a[q['frame']];checks+=len(q['expect'])
  dif={hex(int(k)):[v,int(row[int(k)-128])] for k,v in q['expect'].items() if row[int(k)-128]!=v}
  if dif:err.append({'label':q['label'],'frame':q['frame'],'dif':dif});break
 idle_frames=0
 if meta.get('mode')=='idle' and n>=meta['idle_start']:
  q=a[meta['idle_start']:];initial=meta['checks'][1]['expect'];bad=np.zeros(len(q),dtype=bool)
  for k,v in initial.items():bad|=q[:,int(k)-128]!=v
  idle_frames=len(q)
  if any(payload[meta['idle_start']:]) or idle_frames!=360000:err.append({'idle_input_or_duration':idle_frames})
  if bad.any():err.append({'idle_invariant_frames':int(bad.sum()),'first':int(np.where(bad)[0][0])+meta['idle_start']})
 h={str(k):int(v) for k,v in zip(*np.unique(lines,return_counts=True))}
 r={'rom_sha256':romSHA,'tape_sha256':hashlib.sha256(payload).hexdigest(),'name':name,'frames':n,'target':meta.get('frames',len(payload)),'idle_frames':idle_frames,'raster':h,'exit':p.returncode,'assertions':checks,'errors':err,'collapse_frames':int(np.count_nonzero(a[:,0x34]>=64)),'elapsed_s':round(time.monotonic()-start,2)}
 r['pass']=p.returncode==0 and n==r['target'] and not err
 with raw.open('rb') as f:
  r['raw_sha256']=hashlib.file_digest(f,'sha256').hexdigest()
 with raw.open('rb') as f,gzip.open(d/'frames.raw.gz','wb',compresslevel=1) as z:shutil.copyfileobj(f,z,1<<20)
 summary.write_text(json.dumps(r,indent=2));raw.unlink()
 print(json.dumps(r),flush=True);return r
names=sys.argv[1:] or sorted((x.stem for x in (R/'runs/tapes').glob('*.tape')),key=lambda s:('idle' in s,s))
with C.ThreadPoolExecutor(max_workers=int(os.environ.get('MELLANRUM_JOBS','7'))) as pool:
 all=list(pool.map(run,names))
print('SUITE',len(all),sum(a['pass'] for a in all),sum(a['idle_frames'] for a in all if a['pass']),flush=True)
if not all or not all[0] or not min(a['pass'] for a in all):raise SystemExit(4)
