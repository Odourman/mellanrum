#!/usr/bin/env python3
"""Cold actual native controller replay against the independent graph, no state writes."""
import hashlib,importlib.util,json,pathlib,collections,sys,struct,wave
P=pathlib.Path
observer,independent,rom,maps,out=map(P,sys.argv[1:]);out.mkdir(parents=True,exist_ok=True)
obs=observer/'observer-final.so'
assert hashlib.sha256(obs.read_bytes()).hexdigest()=='82a500026eb13e0c8e5df989b7aaf4b3d252a9b0ccb1bb4b587aa597488d9f9c'
spec=importlib.util.spec_from_file_location('graph',independent/'independent_graph.py')
q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
maps=json.loads(maps.read_text())
sys.argv=['replay',str(obs),str(rom),'unused','1',str(out)]
text=(observer/'fixture_frontend.py').read_text().split('pcm=wave.open',1)[0]
exec(text)
pcm=wave.open(str(out/'actual-tia.wav'),'wb');pcm.setnchannels(2);pcm.setsampwidth(2);pcm.setframerate(round(av.rate))
core.retro_get_memory_data.restype=C.c_void_p
core.retro_health_scanlines.restype=C.c_uint
ram=core.retro_get_memory_data(2);assert ram
seen=[]; cf=collections.Counter(); i=-1; prev=None;tape=bytearray();record=[]
def run(u,n=1):
 global i,keys,block,prev
 keys={k:1 for k in range(8) if u>>k&1};tape.extend(bytes([u])*n)
 for _ in range(n):
  i+=1;core.retro_run();block=C.string_at(ram,128);mode=block[0x26];lines=core.retro_health_scanlines();cf[lines]+=1
  assert i==0 or lines==262,(i,lines,mode,block[5]);assert geometry==[160,228],(i,geometry)
  if mode!=prev:seen.append((i,mode,block[5]));prev=mode
def budget():return block[0x33]+256*block[0x36]
run(0,8);run(1);run(0,2);run(1);run(0,20)
for r,m in enumerate(maps):
 assert block[5]==r and block[0x26]==0 and tuple(block[:4])==(m['owl'],m['hunter'],m['heading'],m['stone']),(r,i,list(block[:8]))
 assert budget()==m['budget'],(r,budget(),m['budget'])
 (out/f'room-{r+1:02}.bgra').write_bytes(last)
 st,row,E,K,_=q.build(m,event=True);dist,first=q.reverse(E,K)
 j=0; remaining=m['budget'];begin=i; path=''
 while True:
  d=int(first[j]);assert d>=0
  path+=q.DIR[d]
  target,kind,df,stop,n,trig=row[j][d]
  wait=n*(4 if d%2==0 else 8)+18
  if kind==1 and trig and m['flags']&2:wait+=m['frames']+2
  if kind==3:wait+=32
  run([128,32,64,16][d]);run(0,wait)
  remaining-=1
  if kind==3:
   assert block[7]==1 and block[0x26]==(2 if r==14 else 6),(r,path,i,list(block[:8]),block[0x26])
   if r<14:assert budget()==remaining,(r,budget(),remaining)
   break
  assert kind==1 and tuple(block[:3])==tuple(target[:3]) and budget()==remaining,(r,path,i,list(block[:3]),target,budget(),remaining)
  j=int(E[j,d])
 record.append({'room':r+1,'start_frame':begin,'win_frame':i,'directions':path,'remaining':remaining})
 print('WIN',record[-1],flush=True)
 if r<14:run(0,3);run(1);run(0,20)
run(0,1300);assert block[0x26]==1
pcm.close()
(out/'campaign.tape').write_bytes(tape)
(out/'campaign.json').write_text(json.dumps({'rom_sha256':hashlib.sha256(rom.read_bytes()).hexdigest(),'tape_sha256':hashlib.sha256(tape).hexdigest(),'rooms':record,'frames':i+1,'raster':cf,'modes':seen,'pcm_sample_pairs':pcm_samples},indent=2)+'\n')
print('COMPLETE',i+1,dict(cf),pcm_samples,flush=True)
