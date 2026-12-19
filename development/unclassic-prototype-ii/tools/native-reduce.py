import csv,json,hashlib,collections,sys
from pathlib import Path
w=Path(sys.argv[1]);D=w/'evidence/native';H=hashlib.sha256((D/'tested.bin').read_bytes()).hexdigest()
M=json.loads((w/'model/maps.json').read_text())
def stats(files,strict):
 C,P,R=collections.Counter(),collections.Counter(),collections.Counter()
 result=[]
 for f in files:
  t=f.with_suffix('.tape').read_bytes(); r=list(csv.DictReader(x for x in f.read_text().splitlines() if x != 'File open/read error'))
  if strict:assert len(r)==250,(f,len(r))
  state=last=None; prev=0
  for i,q in enumerate(r,1):
   ix,frame,a,b,s0,s1,draw=(int(q[k]) for k in ('clear','frame','old_map','new_map','old_rng','new_rng','draws'))
   assert ix==i and frame>prev and frame<=len(t) and a!=b and a in range(8) and b in range(8)
   if last is not None:assert last==a and state==s0
   s=s0
   for z in range(draw):
    s=(s>>1)^((s&1)*0xb400)
    assert bool(s&7)==(z==draw-1)
   assert s==s1 and (a+(s&7))&7==b
   prev=frame;last=b;state=s1
   C[b]+=1;P[str(a)+'→'+str(b)]+=1;R[draw]+=1
  log=f.with_suffix('.log').read_text()
  if strict:assert 'score 000250' in log and 'FAIL' not in log and prev==len(t),(f,log,prev,len(t))
  result.append(dict(run=f.stem,clears=len(r),frames=len(t),tape=hashlib.sha256(t).hexdigest()))
 return dict(maps=C,pairs=P,draws=R,runs=result,wins=sum(C.values()))
def nscore(z):return int(''.join(f'{v:02x}' for v in reversed(z[0x76:0x79])))
def gopher():
 r=[x.split() for x in (D/'gopher/repeat.tsv').read_text().splitlines()]
 assert len(r)==6213 and all(int(row[2])==262 for row in r[1:])
 T=[bytes.fromhex(z[4]) for z in r]
 expected=list(csv.DictReader(x for x in (w/'evidence/try.csv').read_text().splitlines() if x != 'File open/read error'))
 last=0; changes=[]
 for i,s in enumerate(T):
  v=nscore(s)
  if v!=last:
   assert v==last+1 and s[0]==27 and s[0x26]==8 and s[7]
   changes.append((i,v,s[0x7a]-8, s[0x79]+(s[0x7b]<<8)));last=v
 assert len(changes)==12
 for i,q in enumerate(expected):
  f=int(q['frame'])-1
  s=T[f];m=M[int(q['new_map'])]
  assert nscore(s)==i+1 and s[0x7a]==8+int(q['new_map']) and tuple(s[:4])==(m['owl'],m['hunter'],m['heading'],27),(i,f,nscore(s),s[:4],s[0x7a])
  assert int(q['new_rng'])==s[0x79]+(s[0x7b]<<8)
 z=json.loads((D/'gopher/repeat.json').read_text())
 assert z['maximum_stack_bytes']<=4
 return dict(frames=len(r),post_cold=6212,gets=changes,diagnostic=z)
s={'rom':H,'stella':stats(sorted(D.glob('batch-*.csv')),True),'gopher':gopher()}
assert s['stella']['wins']==1000 and len(s['stella']['maps'])==8
print(json.dumps(s,ensure_ascii=False,indent=2))
