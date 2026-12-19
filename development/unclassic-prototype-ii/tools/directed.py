"""No RAM writes: real seed, deaths, collapses, P2, and final-glide witnesses."""
import json,os,sys,ctypes as C,struct,hashlib,gzip
from pathlib import Path
from PIL import Image
W=Path(sys.argv[1]).resolve();rom=Path(sys.argv[2]).resolve(); obs=Path(sys.argv[3]).resolve()
case,n=sys.argv[4],int(sys.argv[5])
dest=W/'evidence'/'directed'/case/str(n);dest.mkdir(parents=True,exist_ok=True)
m=json.loads((W/'model/maps.json').read_text())[n]
w=json.loads((W/'model/DIRECTED_WITNESSES.json').read_text())[n]['witnesses'].get(case)
if case!='snapshot' and w is None:sys.exit(0)
t=(obs/'fixture_frontend.py').read_text().split('pcm=wave.open',1)[0].replace('out=pathlib.Path(sys.argv[5]);dest.mkdir(parents=True,exist_ok=True)','out=None')
# Discard audio bytes; callback counters and raster remain native.
t=t.replace(" pcm.writeframesraw(struct.pack('<hh',l,r));pcm_samples+=1",' pcm_samples+=1').replace(' pcm.writeframesraw(C.string_at(data,n*4));pcm_samples+=n',' pcm_samples+=n')
sys.argv=['replay',str(obs/'observer-final.so'),str(rom),'unused','1','unused'];exec(t)
core.retro_get_memory_data.restype=C.c_void_p
core.retro_health_scanlines.restype=C.c_uint
ram=core.retro_get_memory_data(2)
tape=bytearray(); frame=0; report=[]
def run(u=0,count=1):
 global r,keys,frame
 keys={key:1 for bit,key in enumerate((0,10,3,2,4,5,6,7)) if u>>bit&1}
 for _ in range(count):
  tape.append(u);core.retro_run();r=C.string_at(ram,128)
  assert geometry==[160,228] and (frame==0 or core.retro_health_scanlines()==262),(case,n,frame,geometry,core.retro_health_scanlines())
  frame+=1
def ready():
 for _ in range(220):
  if r[0x26]==0 and r[0x31] and not any(r[i] for i in [8,0x2b,0x2c]):return
  run()
 raise AssertionError((case,n,'ready',frame,r[:9].hex()))
def save(k):
 Image.frombytes('RGB',(160,228),last,'raw','BGRX').save(dest/f'{k}.png')
def key():return r[0x7a],r[0x79],r[0x7b]
def score():return int(''.join(f'{z:02x}' for z in reversed(r[0x76:0x79])))
def budget():return r[0x33]+256*r[0x36]
def clear():
 run(4);run(0,8);run(8);run(0,3+((n-4)&7));run(1);run(0,3 if case=="snapshot" else 24)
warm=os.environ.get('UC_WARM_PREFIX')
points=0
if warm:
 dest=W/'evidence'/'directed'/(case+'-after-point')/str(n);dest.mkdir(exist_ok=True,parents=True)
 for q in Path(warm).read_bytes()[:614]:run(q)
 points=1
else:
 run(0,8);run(8);run(0,3+((n-4)&7));run(1);run(0,3 if case=="snapshot" else 24)
assert r[0x7a]==8+n and r[0x26]==0 and tuple(r[:4])==(m['owl'],m['hunter'],m['heading'],27),(n,frame,r[0x7a],r[:4])
assert budget()==m['budget'] and score()==points
seed=key();save('native-start')
if w:
 rem=budget()
 for i,(d,e) in enumerate(zip(w['route'],w['edges'])):
  ready();assert key()==seed and score()==points and budget()==rem,(n,case,i,frame,score(),key(),budget(),rem)
  run(dict(E=128,S=32,W=64,N=16)[d]);rem-=1
  assert budget()==rem,(n,case,i,frame,budget(),rem)
  run()
  ready()
  if e['kind']==3:
   assert key()[0]!=seed[0] and key()[1:]!=seed[1:] and score()==points+1,(n,case,i,frame,score(),key(),seed)
   save('native-next')
  elif rem==0:
   assert key()==seed and score()==points and budget()==m['budget'] and tuple(r[:3])==(m['owl'],m['hunter'],m['heading']),(n,case,i,frame,score(),key(),budget())
   save('native-retry')
  else:
   assert key()==seed and score()==points and budget()==rem,(n,case,i,frame,budget(),rem,score(),key())
   exp=e['end'];assert [*r[:3],r[0x2e]&1]==exp,(n,case,i,frame,list(r[:3]),r[0x2e],exp)
  report.append((i,d,e['kind'],frame,key(),score(),budget(),list(r[:3])))
(dest/'tape.bin').write_bytes(tape);(dest/'result.json').write_text(json.dumps(dict(map=n,case=case,frames=frame,rom=hashlib.sha256(rom.read_bytes()).hexdigest(),tape=hashlib.sha256(tape).hexdigest(),seed=seed,report=report),indent=2))
