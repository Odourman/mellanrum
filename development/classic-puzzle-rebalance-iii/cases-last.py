#!/usr/bin/env python3
"""Cold native password, blocked, fatal, exact budget and collapse cases; no POKEs."""
import hashlib,importlib.util,json,pathlib,collections,sys,struct,wave
P=pathlib.Path
observer,independent,rom,maps,out=map(P,sys.argv[1:6]); r=int(sys.argv[6])-1; mode=sys.argv[7]
out.mkdir(parents=True,exist_ok=True)
obs=observer/'observer-final.so'
assert hashlib.sha256(obs.read_bytes()).hexdigest()=='82a500026eb13e0c8e5df989b7aaf4b3d252a9b0ccb1bb4b587aa597488d9f9c'
spec=importlib.util.spec_from_file_location('graph',independent/'independent_graph.py');q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
maps=json.loads(maps.read_text());m=maps[r]
sys.argv=['case',str(obs),str(rom),'unused','1',str(out)]
text=(observer/'fixture_frontend.py').read_text().split('pcm=wave.open',1)[0].replace(' pcm.writeframesraw(struct.pack(\'<hh\',l,r));pcm_samples+=1',' pcm_samples+=1').replace(' pcm.writeframesraw(C.string_at(data,n*4));pcm_samples+=n',' pcm_samples+=n')
# Still obtain actual callback width and height, without allocating a Python bitmap per frame.
text=text.replace("  buf=C.string_at(data,pitch*h)\n  last=b''.join(buf[y*pitch:y*pitch+w*4] for y in range(h))","  last=True")
exec(text)
core.retro_get_memory_data.restype=C.c_void_p
core.retro_health_scanlines.restype=C.c_uint
core.health_minpush.restype=C.c_uint
ram=core.retro_get_memory_data(2);assert ram
seen=[]; cf=collections.Counter(); i=-1; prev=None;tape=bytearray();stack=0; rawobs=bytearray();frame_assert=0
def run(u,n=1):
 global i,keys,block,prev,stack,frame_assert
 keys={10:1} if u==2 else {k:1 for k in range(8) if u>>k&1};tape.extend(bytes([u])*n)
 for _ in range(n):
  i+=1;core.retro_run();block=C.string_at(ram,128);current=block[0x26];lines=core.retro_health_scanlines();cf[lines]+=1
  assert i==0 or lines==262,(i,lines,current,block[5]);assert geometry==[160,228],(i,geometry)
  frame_assert+=2
  stack=max(stack,core.health_minpush())
  rawobs.extend(block+struct.pack('<HH',lines,core.health_minpush()))
  if current!=prev:seen.append((i,current,block[5]));prev=current
def pose():return tuple(block[:4])
def budget():return block[0x33]+256*block[0x36]
def input_bit(u):run(u);run(0,4)
def assert_room(rr):
 d=maps[rr];assert block[0x26]==0 and block[5]==rr and pose()==(d['owl'],d['hunter'],d['heading'],d['stone']),(i,rr,block[0x26],block[5],pose())
def boot():
 run(0,8);input_bit(1);assert block[0x26]==3,(i,block[0x26])
 if not r:input_bit(1)
 else:
  input_bit(16);input_bit(1);assert block[0x26]==4,(i,block[0x26])
  for j,d in enumerate(map(int,m['password'])):
   for _ in range(d if d<=5 else 10-d):input_bit(16 if d<=5 else 32)
   if j<3:input_bit(128)
  assert list(block[0x2b:0x2f])==[int(d) for d in m['password']],(i,block[0x2b:0x2f])
  input_bit(1)
 run(0,20);assert_room(r);assert budget()==m['budget']
boot(); start=i
st,row,E,K,_=q.build(m,event=True)
def move(j,d,last=False):
 global remaining, charge
 target,kind,df,stop,distance,trig=row[j][d]
 # no fake inputs or state pokes: direct joystick commands and plain neutral frames
 run([128,32,64,16][d]);remaining-=int(kind!=0)
 assert budget()==remaining,(r,i,mode,'debit',remaining,budget(),kind)
 charge=(i,block[0x34],block[0x35])
 if kind==2:
  assert block[0x2c]==(distance-1)*(4 if d%2==0 else 8)+(2 if d%2==0 else 4),(r,i,'contact',block[0x2c])
  run(0,block[0x2c]);assert block[0x2b]==36,(r,i,'death36',block[0x2b])
  run(0,36);assert_room(r)
  assert budget()==remaining,(r,i,'death debit')
  run(0,4)
 elif kind==1:
  w=distance*(4 if d%2==0 else 8)+18
  if trig and m['flags']&2:w+=m['frames']+2
  if not last:
   run(0,w)
   assert tuple(block[:3])==tuple(target[:3]),(r,i,mode,tuple(block[:3]),target)
   assert budget()==remaining,(r,i,'settled debit')
 return int(E[j,d])
def seek_kind(kind):
 todo=collections.deque([(0,[])]); visited={0}
 while todo:
  j,path=todo.popleft()
  for d in range(4):
   k=K[j,d]
   if k==kind:return path+[d]
   if k==1 and E[j,d] not in visited:
    p=int(E[j,d]);visited.add(p);todo.append((p,path+[d]))
 return None
remaining=m['budget'];j=0;report={}
if mode in ('fatal','blocked'):
 route=seek_kind(2 if mode=='fatal' else 0)
 if route is None:
  report["reason"]="no such edge in reachable model"
  route=[]
  report["applicability"]="NOT_REACHABLE"
 for d in route:j=move(j,d)
 run(0,10)
 report['route']=''.join(q.DIR[d] for d in route)
elif mode=='budget':
 poss=[set(range(len(st)))]
 for _ in range(remaining):
  poss.append({i for i in range(len(st)) if any(K[i,d]==1 and E[i,d] in poss[-1] for d in range(4))})
 assert 0 in poss[-1]
 route=[];thresholds={}
 for k in range(remaining,0,-1):
  d=next(d for d in range(4) if K[j,d]==1 and E[j,d] in poss[k-1])
  route.append(d);j=move(j,d,last=k==1)
  if remaining in (32,16,8,2):
   thresholds[str(remaining)]=charge
   assert charge[1]=={32:33,16:34,8:35,2:36}[remaining],(r,i,remaining,charge)
 states=[]
 old=block[5]
 for _ in range(400):
  run(0)
  if budget()==m["budget"] and block[0x34]==0:break
  if block[0x34]>=64:states.append(block[0x34])
 assert states==list(range(111,63,-1)),(r,states)
 assert_room(r)
 assert budget()==maps[r]['budget']
 report.update(route=''.join(q.DIR[d] for d in route),threshold_charges=thresholds,collapse_frames=len(states),fallback=block[5]+1)
elif mode=='last':
 g=[{v for v in range(len(st)) if any(K[v,d]==3 for d in range(4))}]
 for _ in range(remaining-1):
  g.append({v for v in range(len(st)) if any(K[v,d]==1 and E[v,d] in g[-1] for d in range(4))})
 if 0 not in g[-1]:
  report.update(applicability='NOT_REACHABLE_SAFE_ONLY')
 else:
  rlist=[]
  for k in range(remaining-1,0,-1):
   d=next(d for d in range(4) if K[j,d]==1 and E[j,d] in g[k-1])
   rlist.append(d);j=move(j,d)
  d=next(d for d in range(4) if K[j,d]==3);rlist.append(d)
  run([128,32,64,16][d]);assert budget()==0
  run(0,100);assert block[7]==1 and block[0x26]==(2 if r==14 else 6),(r,block[7],block[0x26])
  report.update(route=''.join(q.DIR[d] for d in rlist),last_debit_win=True)
elif mode=='password':
 pass
else:raise AssertionError(mode)
(out/'case.tape').write_bytes(tape);(out/'case.raw').write_bytes(rawobs)
report.update(room=r+1,mode=mode,rom_sha=hashlib.sha256(rom.read_bytes()).hexdigest(),raster=cf,stack_max=stack,asserts=frame_assert,start_frame=start,total_frames=i+1,modes=seen)
(out/'case.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report),flush=True)
