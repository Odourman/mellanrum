"""Real Stella observer. Buttons: bit0 FIRE, 1 difficulty A, 2 RESET, 3 SELECT, 4-7 NSEW as in project."""
from pathlib import Path
import sys,ctypes as C,struct,hashlib,json,gzip,wave,os
W=Path(sys.argv[1]); P=Path(sys.argv[2]);ROM=Path(sys.argv[3]); mode=sys.argv[4]
D=W/mode;D.mkdir(exist_ok=True,parents=True)
obs=P/'observer-final.so'
assert hashlib.sha256(obs.read_bytes()).hexdigest()=='82a500026eb13e0c8e5df989b7aaf4b3d252a9b0ccb1bb4b587aa597488d9f9c'
ori=P/'fixture_frontend.py'
t=ori.read_text().split('pcm=wave.open',1)[0].replace('out=pathlib.Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)','out=None')
sys.argv=['replay',str(obs),str(ROM),'unused','1','unused'];exec(t)
core.retro_get_memory_data.restype=C.c_void_p
core.retro_health_scanlines.restype=C.c_uint
ram=core.retro_get_memory_data(2);assert ram
pcm=wave.open(str(D/'audio.wav'),'wb');pcm.setnchannels(2);pcm.setsampwidth(2);pcm.setframerate(31440)
fields=[];seq=bytearray();img=bytearray()
def run(u=0,n=1):
 global keys,block
 keys={key:1 for bit,key in enumerate((0,10,3,2,4,5,6,7)) if u>>bit&1}
 for _ in range(n):
  seq.append(u);core.retro_run();block=C.string_at(ram,128);l=core.retro_health_scanlines()
  f=len(seq)-1
  assert geometry==[160,228],(f,geometry)
  if os.environ.get('SAMPLE_RASTER','1')=='1':assert f==0 or l==262,(f,l,block[0x26],block[5],list(block[0x70:]))
  fields.append([f,l,block.hex(),u,pcm_samples,hashlib.sha256(last).hexdigest()])
  if mode!='probe':img.extend(last)
def state():
 print(len(seq)-1, 'l=',fields[-1][1],'mode',block[0x26],'slot',block[5],'pose',list(block[:4]),'budget',block[0x33],'F',block[0x0a], 'score+latch/mode',list(block[0x76:0x7b]),flush=True)
if mode=='probe':
 for u,n in [(0,8),(8,1),(8,5),(0,3),(1,1),(0,20),(4,1),(0,10),(1,1),(0,15),(4,5),(0,10),(9,2),(0,3),(1,1),(0,22)]:
  run(u,n);state()
elif mode=='baseline_probe':
 for u,n in [(0,8),(1,1),(0,20),(4,1),(0,10),(8,1),(0,10)]:
  run(u,n);state()
elif mode.endswith('.tape'):
 src=Path(os.environ['REPLAY_TAPE']).read_bytes()
 for u in src:run(u)
else:raise ValueError(mode)
pcm.close();(D/'tape.bin').write_bytes(seq);(D/'frames.json').write_text(json.dumps(fields))
if img:(D/'frames.bgra.gz').write_bytes(gzip.compress(img,compresslevel=2,mtime=0))
