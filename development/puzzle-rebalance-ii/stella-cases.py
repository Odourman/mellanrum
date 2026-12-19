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
 raise AssertionError((r,kind))
remaining=m['budget'];j=0;report={}
if mode in ('last_win','last_fatal','alternate'):
 allowed=(1,2) if mode=='last_win' and r==10 else (1,)
 final=2 if mode=='last_fatal' else 3
 dist,first=q.reverse(E,K)
 limit=remaining if mode!='alternate' else min(remaining,int(dist[0])+4)
 poss=[{k for k in range(len(st)) if final in K[k]}]
 for _ in range(1,limit):
  poss.append({k for k in range(len(st)) if any(K[k,d] in allowed and E[k,d] in poss[-1] for d in range(4))})
 viable=[n for n in range(1,limit+1) if 0 in poss[n-1]]
 if mode=='alternate':
  n=max(viable)
 else:
  assert limit in viable,(r,mode,'no exact safe-prefix witness',viable)
  n=limit
 route=[]
 for i_move in range(n-1):
  k=n-2-i_move
  d=next(d for d in range(4) if K[j,d] in allowed and E[j,d] in poss[k])
  route.append(d);j=move(j,d)
 d=next(d for d in range(4) if K[j,d]==final);route.append(d)
 if final==3:
  run([128,32,64,16][d]);remaining-=1
  assert budget()==remaining,(r,i,mode,budget(),remaining)
  run(0,100)
  assert block[7]==1 and block[5]==r and block[0x26]==(2 if r==14 else 6),(r,i,mode,block[0x26],block[7])
 else:
  target,kind,df,stop,distance,trig=row[j][d]
  run([128,32,64,16][d]);remaining-=1
  assert budget()==remaining==0 and block[0x2c]==(distance-1)*(4 if d%2==0 else 8)+(2 if d%2==0 else 4)
  run(0,block[0x2c]);assert block[0x2b]==36 and block[0x34]<64
  run(0,35);assert block[0x2b]==1 and block[0x34]<64
  states=[]
  for _ in range(120):
   run(0)
   if block[5]!=r or budget()==m['budget']:break
   if block[0x34]>=64:states.append(block[0x34])
  assert states==list(range(111,63,-1)),(r,states)
  assert_room(r);assert budget()==m['budget']
 report.update(route=''.join(q.DIR[d] for d in route),debit_at_test_end=remaining,edge_kind=final)
elif mode in ('p2','p2_zero','p2_zero_diagnostic'):
 assert m['kind']
 with_zero=mode in ('p2_zero','p2_zero_diagnostic')
 if mode=='p2_zero_diagnostic':
  assert r==11 and m['threshold']==4 and block[0x33]==69 and block[0x36]==0
  # Explicit test-only deposit: force a normally unreachable combination. Do not count as natural coverage.
  C.c_uint8.from_address(ram+0x33).value=4
  remaining=4
  report['diagnostic_ram_deposit']={'offset':51,'old':69,'forced':4,'after_frame':i}
 ea=[(k,d) for k in range(len(st)) for d in range(4) if K[k,d]==1 and row[k][d][5]]
 poss=[{k for k,d in ea}]
 possmax=remaining if with_zero else min(remaining,30)
 for _ in range(1,possmax):
  poss.append({k for k in range(len(st)) if any(K[k,d] in (1,2) and not row[k][d][5] and E[k,d] in poss[-1] for d in range(4))})
 viable=[n+1 for n,a in enumerate(poss) if 0 in a]
 assert viable and (not with_zero or remaining in viable),(r,mode,'unreachable in model',viable)
 route=[]; n=remaining if with_zero else min(viable)
 for k in range(n-2,-1,-1):
  d=next(d for d in range(4) if K[j,d] in (1,2) and not row[j][d][5] and E[j,d] in poss[k])
  route.append(d);j=move(j,d)
 d=next(d for d in range(4) if (j,d) in ea)
 f0=i+1;target,kind,df,stop,distance,trig=row[j][d];route.append(d)
 run([128,32,64,16][d]);remaining-=1
 assert budget()==remaining and block[5]==r
 run(0,distance*(4 if d%2==0 else 8)+m['frames']+m['tail']+80)
 data=[rawobs[k*132:(k+1)*132] for k in range(f0,i+1)]
 values=[z[0x2d] for z in data]
 assert len(data) and all(z[5]==r for z in data)
 collapse=[z[0x34] for z in data if z[0x34]>=64]
 if with_zero:
  assert collapse==list(range(111,63,-1)),(r,collapse)
  if m['flags']&2:assert m['frames'] in values
  assert_room(r);assert budget()==m['budget']
 else:
  assert m['frames'] in values and not collapse,(r,values)
  assert tuple(block[:3])==tuple(target[:3]) and budget()==remaining
 report.update(route=''.join(q.DIR[d] for d in route),timer_peak=max(values),timer_positive=sum(x>0 for x in values),collapse=len(collapse),terminal_witness_budget=remaining,event_threshold=m['threshold'],event_mode=m['kind'])
elif mode in ('fatal','blocked'):
 route=seek_kind(2 if mode=='fatal' else 0)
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
  if block[5]!=old or budget()==m['budget']:break
  if block[0x34]>=64:states.append(block[0x34])
 assert states==list(range(111,63,-1)),(r,states)
 assert_room(r)
 assert budget()==m['budget']
 report.update(route=''.join(q.DIR[d] for d in route),threshold_charges=thresholds,collapse_frames=len(states),fallback=block[5]+1)
elif mode=='password':
 pass
else:raise AssertionError(mode)
(out/'case.tape').write_bytes(tape);(out/'case.raw').write_bytes(rawobs)
report.update(room=r+1,mode=mode,rom_sha=hashlib.sha256(rom.read_bytes()).hexdigest(),raster=cf,stack_max=stack,asserts=frame_assert,start_frame=start,total_frames=i+1,modes=seen)
(out/'case.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report),flush=True)
