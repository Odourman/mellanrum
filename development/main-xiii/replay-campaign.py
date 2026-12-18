"""Generate and run approved-geometry shortest cold R3 campaign; no POKEs."""
import sys,pathlib,hashlib,collections,json
from collections import deque
import numpy as np
P=pathlib.Path
folder,rom,record=map(P,sys.argv[1:]); out=record
obs=folder/'closure/observer/deps/observer-final.so'
assert hashlib.sha256(obs.read_bytes()).hexdigest()=='82a500026eb13e0c8e5df989b7aaf4b3d252a9b0ccb1bb4b587aa597488d9f9c'
text=(folder/'closure/observer/deps/fixture_frontend.py').read_text().split('pcm=wave.open',1)[0].replace('out=pathlib.Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)','out=None')
text=text.replace("  buf=C.string_at(data,pitch*h)\n  last=b''.join(buf[y*pitch:y*pitch+w*4] for y in range(h))",'  last=True').replace(" pcm.writeframesraw(struct.pack('<hh',l,r));pcm_samples+=1",' pcm_samples+=1').replace(' pcm.writeframesraw(C.string_at(data,n*4));pcm_samples+=n',' pcm_samples+=n')
sys.argv=['replay',str(obs),str(rom),'unused','1','unused'];exec(text)
core.retro_get_memory_data.restype=C.c_void_p
core.retro_health_scanlines.restype=C.c_uint
ram=core.retro_get_memory_data(2);assert ram
seen=[]; cf=collections.Counter(); i=-1; prev=None;tape=bytearray()
def run(u,n=1):
 global i,keys,block,prev
 keys={k:1 for k in range(8) if u>>k&1};tape.extend(bytes([u])*n)
 for _ in range(n):
  i+=1;core.retro_run();block=C.string_at(ram,128);mode=block[0x26];lines=core.retro_health_scanlines();cf[lines]+=1
  assert i==0 or lines==262,(i,lines,mode,block[5]);assert geometry==[160,228],(i,geometry)
  if mode!=prev:seen.append((i,mode,block[5],block[0x34]+256*block[0x35]));prev=mode
path=folder/'R3/closure/oracle_subset'
with np.load(path/'independent_graph.npz') as z: K,E,F,ST=z['K'],z['E'],z['F'],z['states']
maps=json.load(open(path/'maps_III.json'))
def bfs(r):
 q=deque([(0,'')]);seen={0}
 while q:
  j,s=q.popleft()
  for a,ch in enumerate('ESWN'):
   k=int(K[r,j,a])
   if k==3:return s+ch
   if k!=1:continue
   n=int(E[r,j,a])
   if n not in seen:seen.add(n);q.append((n,s+ch))
 raise Exception('route')
run(0,8);run(1);run(0,2);run(1);run(0,20)
for r,m in enumerate(maps):
 assert block[5]==r and block[0x26]==0
 j=0
 for a in map('ESWN'.index,bfs(r)):
  k=int(K[r,j,a]); cursor=int(ST[r,j,0]);dx,dy=[(1,0),(0,1),(-1,0),(0,-1)][a];n=0
  while 0<=cursor%8+dx<8 and 0<=cursor//8+dy<6:
   p=cursor+dx+8*dy
   if p in m['trees'] or p==int(ST[r,j,1]):break
   cursor=p;n+=1
   if cursor==m['hazard']:break
  jnext=int(E[r,j,a]);wait=n*(4 if a%2==0 else 8)+18
  if k==1 and int(F[r,j,a]) and m['flags']&2:wait+=m['frames']+2
  if k==3:wait+=32
  run([128,32,64,16][a]);run(0,wait)
  if k==3:assert block[7]==1 and block[0x26]==(2 if r==14 else 6)
  else:assert tuple(block[:3])==tuple(ST[r,jnext,:3])
  j=jnext
 print('win',r+1,i,block[0x26],flush=True)
 if r<14:run(0,3);run(1);run(0,20)
run(0,1300);assert block[0x26]==1
record.write_bytes(tape)
print('COMPLETE',i+1,dict(cf),seen,pcm_samples,hashlib.sha256(tape).hexdigest())
