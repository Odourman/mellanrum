"""Actual controller witnesses against qualified room graph. Only diagnostic mode deposits score bytes."""
import sys,collections,json,importlib.util,os
from pathlib import Path
w,p,rom,mod,sel,rmode=sys.argv[1:];sys.argv=['native.py',w,p,rom,rmode]
exec((Path(w)/'tools/native.py').read_text().split("if mode=='probe':",1)[0])
spec=importlib.util.spec_from_file_location('reference_graph',Path(mod)/'reference_graph.py');q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
m=next(r for r in json.loads(Path(sel).read_text()) if r['tag']=='T3-F06-V0');m.update(kind=1,frames=36,flags=1,tail=12,threshold=1)
render_run=run
keep=rmode in ('directed','diagnostic')
# Keep a full raw tape but no transient frames for long repeat generation.
if not keep:
 source=(Path(w)/'tools/native.py').read_text().split('def run(u=0,n=1):',1)[1].split('def state():',1)[0]
 source=source.replace('hashlib.sha256(last).hexdigest()','None').replace("  if mode!='probe':img.extend(last)","")
 exec('def run(u=0,n=1):'+source)
RPT={}
def budget():return block[0x33]+256*block[0x36]
def score():
 return int(''.join(f'{v:02x}' for v in block[0x76:0x79][::-1]))
def room():
 assert (block[5],block[0x26],*block[:4])==(15,0,m['owl'],m['hunter'],m['heading'],m['stone']),(len(seq),list(block[:8]),block[0x26])
run(0,8);run(8);run(0,3);run(1);run(0,20);room();assert budget()==m['budget'] and score()==0
start=len(seq)
st,rows,E,K,_=q.build(m,event=True);dist,first=q.reverse(E,K)
def do(j,d,wait=True):
 b=budget();v=score()
 to,k,df,stop,distance,trig=rows[j][d]
 run((128,32,64,16)[d])
 assert budget()==b-(k!=0),(len(seq),d,k,b,budget())
 if k==1:
  w=distance*(4 if not d%2 else 8)+18
  if wait:run(0,w);assert tuple(block[:3])==tuple(to[:3]),(len(seq),to,tuple(block[:3]))
 elif k==2:
  w=block[0x2c];assert w>0
  run(0,w);assert block[0x2b]==36
  run(0,40)
  if b>1:room();assert budget()==b-1 and score()==v
 elif k==0:run(0,5);assert block[0x33]==b
 elif k==3:
  run(0,94)
  assert score()==min(v+1,999999),(len(seq),v,score(),block[0x26])
  room();assert budget()==m['budget']
 return int(E[j,d])
def seek(fn):
 todo=collections.deque([(0,[])]);visited={0}
 while todo:
  j,path=todo.popleft()
  for d in range(4):
   if fn(j,d):return path+[d]
   k=K[j,d]
   if k==1 and E[j,d] not in visited:p=int(E[j,d]);visited.add(p);todo.append((p,path+[d]))
 raise AssertionError('no witness')
def route(xx):
 j=0
 for d in xx:j=do(j,d)
def win():
 j=0
 while j>=0:j=do(j,int(first[j]))
if rmode=='directed':
 xx=seek(lambda j,d:K[j,d]==0)
 route(xx);assert score()==0
 run(4);run(0,8);run(8);run(0,3);run(1);run(0,20);room()
 xx=seek(lambda j,d:K[j,d]==2)
 route(xx);assert score()==0
 # Force no victory until all transitions are debited naturally.
 remaining=budget()
 poss=[set(range(len(st)))]
 for _ in range(remaining):poss.append({j for j in range(len(st)) if any(K[j,d]==1 and E[j,d] in poss[-1] for d in range(4))})
 assert 0 in poss[-1]
 j=0
 for c in range(remaining,0,-1):
  d=next(d for d in range(4) if K[j,d]==1 and E[j,d] in poss[c-1])
  j=do(j,d,wait=c!=1)
 run(0,160);print('EXPIRY',[(i,bytes.fromhex(f[2])[0x33:0x37].hex(),bytes.fromhex(f[2])[0x26],bytes.fromhex(f[2])[:9].hex(),bytes.fromhex(f[2])[0x2d:0x2f].hex()) for i,f in enumerate(fields[-170:]) if i%10==0],flush=True);room();assert budget()==48 and score()==0
 xx=seek(lambda j,d:bool(rows[j][d][5]))
 route(xx);assert score()==0
 run(4);run(0,8);run(8);run(0,3);run(1);run(0,20);room()
 win();win();assert score()==2;run(4);run(0,10);assert block[0x26]==1
elif rmode=='reset-repeat':
 win();assert score()==1
 r=seek(lambda j,d:K[j,d]==2)
 for _ in range(8):
  if budget()<=len(r):break
  route(r);room()
  if budget()<8:break
 assert score()==1
 for cycle in range(8):
  rem=budget();poss=[set(range(len(st)))]
  for _ in range(rem):poss.append({j for j in range(len(st)) if any(K[j,d]==1 and E[j,d] in poss[-1] for d in range(4))})
  assert 0 in poss[-1]
  j=0
  for c in range(rem,0,-1):
   d=next(d for d in range(4) if K[j,d]==1 and E[j,d] in poss[c-1])
   j=do(j,d,wait=c!=1)
  run(0,160);room();assert budget()==48 and score()==1
elif rmode=='diagnostic':
 for val in (0x98,0x99,0x009999,0x999998):
  for i in range(3):C.c_uint8.from_address(ram+0x76+i).value=(val>>(8*i))&255
  run(0,1);a=score();win();assert score()==min(a+1,999999)
 win();assert score()==999999
elif rmode=='repeat':
 # Sequences generated independently below; witness two deterministic repeats before long replays.
 win();win();assert score()==2
else:raise ValueError(rmode)
pcm.close();(D/'tape.bin').write_bytes(seq);(D/'frames.json').write_text(json.dumps(fields))
if img:(D/'frames.bgra.gz').write_bytes(gzip.compress(img,compresslevel=2,mtime=0))
print(rmode,len(seq),'end-score',score(),flush=True)
