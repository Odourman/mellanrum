"""Fail-closed review of actual Prototype I native results, not a simulator."""
import sys,json,hashlib,collections as C,struct,wave,gzip,re
from pathlib import Path
import numpy as np
W,O=map(Path,sys.argv[1:]);J=lambda p:json.loads(p.read_text());sha='d2342d8e3f9c6b85243273fe9b772eb65b57a71b4f1d5812420dfa04531de48a';oldsha='d9f851101a209e43ee71cb5c898920d5eca860219b013eed75a95f787077c925'
r=(W/'build1/candidate.bin').read_bytes();g=(W/'baseline/rom/src/baseline.bin').read_bytes()
assert len(r)==len(g)==16384 and hashlib.sha256(r).hexdigest()==sha and hashlib.sha256(g).hexdigest()==oldsha and r==(W/'build2/candidate.bin').read_bytes()
assert 'SMOKE_PASS' in (W/'evidence/smoke.log').read_text().splitlines()
sym=lambda p:{n:int(v,16) for n,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',p.read_text(),re.M)}
s=sym(W/'build1/candidate.sym')
assert s['UC_AtlasStart']==0xfd41 and s['UC_AtlasEnd']-s['UC_AtlasStart']==576 and s['UC_AtlasEnd']<=0xff93
assert r[0x2d41:0x2d41+576]==(bytes.fromhex((O.parent/'unclassic/results/atlas.hex').read_text())+bytes.fromhex((O.parent/'unclassic/results/budgets.hex').read_text()))
out={'rom':sha,'baseline':oldsha,'atlas':{'native_start':'bank2:$FD41','bytes':576,'end_exclusive':hex(s['UC_AtlasEnd'])},'bank_hashes':[hashlib.sha256(r[i:i+4096]).hexdigest() for i in range(0,len(r),4096)],'bank_diff':[sum(a!=b for a,b in zip(r[i:i+4096],g[i:i+4096])) for i in range(0,len(r),4096)]}
def data(bank,k,n):
 i=bank*4096+s[k]-0xf000;return list(r[i:i+n])
expected={'MapOwl':30,'MapShade':34,'MapDir':3,'MapStone':27,'MapOcc':90,'HazardCell':11,'BudgetLoTable':48}
for n,v in expected.items():assert data(1,n,16)[15]==v,n
m=next(r for r in J(O.parent/'unclassic/results/maps.json') if r['tag']=='T3-F06-V0')
assert [x for x in range(48) if data(1,'Occ',96)[90+x//8] & (1<<(x%8))]==m['trees']
assert data(3,'MapPF',16)[15]==90 and data(3,'HazardRows',16)[15]==1 and data(3,'StoneRowsG1',16)[15]==3
A=J(O/'side/coda-new/frames.json');B=J(W/'classic-full/frames.json')
assert len(A)==len(B)==9908 and (O/'campaign/campaign.tape').read_bytes()==(W/'classic/campaign.tape').read_bytes()
pix=C.Counter();mismatch=[];ram=C.Counter();mods=C.Counter()
for a,b in zip(A,B):
 assert a[:2]==b[:2] and a[3:5]==b[3:5]
 x,y=[bytes.fromhex(v[2]) for v in (a,b)]
 assert tuple(x[:8])==tuple(y[:8]) and x[0x26]==y[0x26]
 mode=x[0x26];mods[mode]+=1
 if a[5]!=b[5]:pix[mode]+=1;mismatch.append(a[0])
 if mode!=1:
  for i,(u,v) in enumerate(zip(x,y)):
   if u!=v:ram[f'${i+128:02x}']+=1
assert set(pix)<= {1,3} and pix[3]==1 and 8 in mismatch and A[8][5]==A[7][5] and B[8][5]==B[7][5]
assert set(ram)<={'$df','$e3','$f2','$fc','$fe'},ram
out['classic_frame_regression']={'frames':len(A),'mode_counts':dict(mods),'pixel_mismatch_counts':dict(pix),'pixel_mismatch_frames':mismatch,'ram_only_code_pointer_and_stack_differences':dict(ram),'coda_identical_in_same_replay':1200}
def pcm(p):
 with wave.open(str(p),'rb') as z:return np.frombuffer(z.readframes(z.getnframes()),dtype='<i2').reshape(-1,2).astype('i4')
a,b=pcm(O/'campaign/actual-tia.wav'),pcm(W/'classic/actual-tia.wav')
assert a.shape==b.shape==(5191268,2)
out['pcm']={'sample_pairs':len(a),'different_pairs':int(np.count_nonzero(np.any(a!=b,axis=1))),'peak_absolute_delta':int(np.max(abs(a-b))),'classification':'not byte-identical; verify complete TIA register order below'}
def parse_rows(p):
 z=[]
 for i,rec in enumerate(p.read_text().splitlines()):
  n,f,sc,u,b=rec.split();assert int(n)==i and (i==0 or int(sc)==262),(p,i,sc)
  z.append(bytes.fromhex(b))
 return z
def arch(l):
 j=J(W/'evidence'/f'{l}.json');assert j['maximum_stack_bytes']<=4
 return j
for l,N in [('trace-classic-candidate',9908),('trace-classic-baseline',9908),('trace-uc',2891),('timing-uc',2891),('timing-classic',9908),('timing-panel',2245)]:
 assert arch(l)['frames']==N and len(parse_rows(W/'evidence'/f'{l}.tsv'))==N
def traces(l):
 return [tuple(x.split()) for x in (W/'evidence'/f'{l}.tsv.bus').read_text().splitlines()]
a,b=[traces(f'trace-classic-{v}') for v in ('baseline','candidate')]
def audio(a):return [(int(q[0]),int(q[2])*228+int(q[3]),q[4],q[5]) for q in a if 0x15<=int(q[4],16)<=0x1a]
a,b=list(map(audio,(a,b)))
assert len(a)==len(b) and [q[:1]+q[2:] for q in a]==[q[:1]+q[2:] for q in b]
phase=C.defaultdict(C.Counter)
for x,y in zip(a,b):
 ff=x[0];mode=bytes.fromhex(A[min(ff,len(A)-1)][2])[0x26];delta=y[1]-x[1]
 phase[mode][delta]+=1
out['audio_register_regression']={'ordered_identical_writes':len(a),'delta_color_clocks_by_mode':dict(phase)}
out['hardware']={l:arch(l) for l in ('trace-classic-candidate','trace-uc','timing-panel')}
out['timing']={}
for l in ('timing-classic','timing-uc','timing-panel'):
 d=C.defaultdict(list);wall=C.defaultdict(list);last=None
 for q in traces(l):
  c=(int(q[1])*262+int(q[2]))*228+int(q[3])
  if q[4]=='296':last=c
  if q[4]=='284':
   d[q[6]].append(int(q[5],16))
   if last is not None and 0<=c-last<=10000:wall[q[6]].append((c-last)//3)
 out['timing'][l]={k:{'min_intim_ticks':min(v),'max_intim_ticks':max(v),'samples':len(v),'elapsed_cycles_to_first_poll_max':max(wall[k],default=0)} for k,v in d.items()}
 assert all(0<min(v)<=max(v)<64 for v in d.values()),(l,d.keys())
out['difficulty_controls']={}
for a in (0,1):
 for b in (0,1):
  ident=f'AB-{a}{b}';x=parse_rows(W/'evidence'/f'{ident}.tsv')
  assert any(r[5]==0 and r[0x26]==0 for r in x) and (x[-1][5],x[-1][0x26])==(15,0),ident
  out['difficulty_controls'][ident]=True
expected_classic_budgets=[40,54,54,57,54,50,44,40,65,50,54,69,57,62,82]
cases=C.Counter()
for i in range(1,16):
 for k in ('blocked','fatal','password','budget'):
  v=J(W/'classic-instances'/f'{i:02}-{k}'/'case.json')
  assert v['rom_sha']==sha and v['room']==i
  if k=='budget':assert v['collapse_frames']==48 and v['fallback']==i
  if k in ('budget','password'):
   d=W/'classic-instances'/f'{i:02}-{k}'
   g=J(d/'gopher.json');a=parse_rows(d/'gopher.tsv')
   assert len(a)==g['frames']==(d/'case.tape').stat().st_size
   assert a[-1][5]==i-1 and a[-1][0x26]==0 and a[-1][0x33]==expected_classic_budgets[i-1]
  cases[k]+=1
out['classic_directed']=dict(cases)
def checked_stress(n):
 p=W/'stress';nframes=(p/f'{n}.tape').stat().st_size
 z=np.fromfile(p/f'{n}.raw',dtype='u1').reshape(-1,136)
 assert len(z)==nframes and f'tape={nframes} bad=0' in (p/f'{n}.log').read_text()
 assert np.all(z[1:,128:130]==np.array([6,1])) and np.all(z[:,134:136]==np.array([1,1]))
 return z
def bcd(x):
 y=(x[:,0x76:0x79]>>4)*10+(x[:,0x76:0x79]&15)
 assert np.all((x[:,0x76:0x79]&15)<=9) and np.all((x[:,0x76:0x79]>>4)<=9)
 return y[:,0].astype(int)+100*y[:,1].astype(int)+10000*y[:,2].astype(int)
def validate_scoring(x,resettable):
 t=x[:,0x26];p=bcd(x)
 edge=(t[1:]==8)&(t[:-1]!=8)
 jumps=np.diff(p)
 assert np.all((jumps==1)==edge) and not np.any(jumps>1)
 if not resettable:assert np.all(jumps>=0)
 assert np.all(t[1:][jumps<0]==1),(t[1:][jumps<0])
 return int(edge.sum())
panel=checked_stress('panel')
assert np.count_nonzero(np.diff(panel[7:2008,0x7a]))==1000
assert np.all(panel[7:2008,0x26]==1)
out['panel_switches']=1000
assert len(J(W/'stress/periodic.json'))==340
periodic=checked_stress('periodic');wins=0
for z in J(W/'stress/periodic.json'):
 x=periodic[z['start']:z['end']]
 assert len(x)>1 and (x[0,0x26],x[0,5])==(0,15)
 wins+=validate_scoring(x,False)
out['periodic']={'patterns':340,'frames':len(periodic),'wins':wins}
chaos=[];repeat=[]
for i in range(4):
 x=checked_stress(f'chaos-{i}');e=validate_scoring(x,True);chaos.append({'frames':len(x),'wins':e,'deaths':int(np.count_nonzero(x[:,0x2b]==36)),'collapse_starts':int(np.count_nonzero(x[:,0x34]==111))})
 x=checked_stress(f'wins-{i}');e=validate_scoring(x,False);back=int(np.count_nonzero((x[:-1,0x26]==8)&(x[1:,0x26]==0)))
 assert e==back==bcd(x)[-1]==250
 repeat.append({'frames':len(x),'wins':e,'back':back})
assert sum(x['frames'] for x in chaos)>=100000
out['chaos']=chaos;out['repeats']=repeat
rx=J(W/'reset-repeat/frames.json');a=np.array([list(bytes.fromhex(x[2])) for x in rx],dtype='u1')
assert np.all(a[12:,5]==15) and np.all(a[1:12,5]==0)
assert bcd(a)[-1]==1 and np.count_nonzero(a[:,0x34]==111)>=8
out['repeated_reset_native']={'frames':len(a),'deaths':int(np.count_nonzero(a[:,0x2b]==36)),'collapses':int(np.count_nonzero(a[:,0x34]==111)),'ending_score':int(bcd(a)[-1])}
(W/'evidence/interim-index.json').write_text(json.dumps(out,indent=2)+'\n')
uci=checked_stress('idle-UC')[-360000:]
assert len(uci)==360000
for x,y in {0:30,1:34,2:3,3:27,4:15,5:15,7:0,8:0,0x26:0,0x33:48,0x36:0,0x76:0,0x77:0,0x78:0}.items():assert np.all(uci[:,x]==y),(x,y)
out['uc_idle']=360000
idata=J(W/'idle-classic/idle-index.json')
assert [(x['room'],x['idle'],x['rom']) for x in idata]==[(i,360000,sha) for i in range(1,16)]
for x in idata:
 j=W/'idle-classic'/f"{x['room']:02}"
 assert hashlib.sha256((j/'idle.tape').read_bytes()).hexdigest()==x['tape_sha']
 assert hashlib.sha256(gzip.decompress((j/'frames.raw.gz').read_bytes())).hexdigest()==x['raw_sha']
out['classic_idle']=sum(x['idle'] for x in idata)
(W/'evidence/final-index.json').write_text(json.dumps(out,indent=2)+'\n')
print('COMPLETE_PROTOTYPE_NATIVE_REDUCTION',sha)
