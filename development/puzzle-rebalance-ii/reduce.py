"""Fail-closed SHA-bound native readback and separate pending long gates."""
from pathlib import Path
import collections as C,sys,hashlib,json,wave,re,gzip
import numpy as np
W=Path(sys.argv[1]); S=Path(__file__).parent
J=lambda p:json.loads(p.read_text())
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
h='d9f851101a209e43ee71cb5c898920d5eca860219b013eed75a95f787077c925'
rom=W/'build1/candidate.bin';b=rom.read_bytes();base=(W/'baseline/baseline.bin').read_bytes()
assert H(rom)==H(W/'build2/candidate.bin')==h and len(b)==16384
assert b[:4096]==base[:4096] and b[8192:12288]==base[8192:12288]
allowed={int(i):v[:2] for i,v in J(W/'evidence/allowlist.json').items()}
assert {i:[a,c] for i,(a,c) in enumerate(zip(base,b)) if a!=c}==allowed
s=(W/'build1/candidate.sym').read_bytes();assert s==(W/'baseline/baseline.sym').read_bytes()
sym={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',s.decode(),re.M)}
def data(bank,k,n):
 i=bank*4096+sym[k]-0xf000
 return b[i:i+n]
ms=J(S/'fixtures/selected.json')
for i,m in enumerate(ms):
 for k,l in dict(owl='MapOwl',hunter='MapShade',heading='MapDir',stone='MapStone',hazard='HazardCell',kind='EventKind',threshold='EventThreshold',frames='EventFrames',flags='EventFlags',tail='EventTail').items():
  assert m[k]==data(1,l,15)[i],(i,k)
 assert m['budget']==data(1,'BudgetLoTable',15)[i]+256*data(1,'BudgetHiTable',15)[i]
 occ=data(1,'MapOcc',15)[i]
 assert list(m['trees'])==[x for x in range(48) if data(1,'Occ',90)[occ+x//8] & (1<<(x%8))]
 if i:assert m['password']==f"{data(1,'CodeHi',14)[i-1]:02x}{data(1,'CodeLo',14)[i-1]:02x}"
res={'rom_sha256':h,'banks':[hashlib.sha256(b[i:i+4096]).hexdigest() for i in range(0,len(b),4096)],'size':len(b),'build_identical':True,'allowlisted_diff':len(allowed),'changed_bytes_by_bank':dict(C.Counter(i//4096 for i in allowed)),'symbols':len(sym),'maps_decoded_exact':len(ms)}
assert 'SMOKE_PASS' in (W/'evidence/smoke-final.log').read_text().splitlines();res['smoke']='SMOKE_PASS'
def gopher(p,tape=None):
 a=[]
 for i,ln in enumerate(p.read_text().splitlines()):
  n,f,scan,u,s=ln.split()
  assert i==int(n) and (i==0 or int(scan)==262),(p,i,scan)
  a.append((int(u,16),bytes.fromhex(s)))
 assert a
 if tape is not None:assert bytes(u for u,_ in a)==tape.read_bytes(),p
 return [s for _,s in a]
c=J(W/'campaign/campaign.json')
assert c['rom_sha256']==h and H(W/'campaign/campaign.tape')==c['tape_sha256']
a=gopher(W/'evidence/gopher-campaign.tsv',W/'campaign/campaign.tape')
lengths=[]
for i,x in enumerate(c['rooms']):
 m=ms[i];lo,hi=x['start_frame'],x['win_frame'];lengths.append(len(x['directions']))
 assert tuple(a[lo][:4])==(m['owl'],m['hunter'],m['heading'],m['stone'])
 assert (a[lo][5],a[lo][0x26],a[hi][5],a[hi][7],a[hi][0x26])==(i,0,i,1,6 if i<14 else 2)
 assert m['budget']-len(x['directions'])==x['remaining']
assert lengths==[3,13,14,15,14,14,16,15,15,16,21,17,21,22,24]
assert len(a)==c['frames']==9908 and c['raster']=={'37':1,'262':9907}
assert sum(x[0x26]==2 for x in a)==1200 and a[-1][0x26]==1
gc=J(W/'evidence/gopher-campaign.log');assert gc['frames']==len(a) and gc['maximum_stack_bytes']<=6
res.update({'campaign_frames_each':len(a),'coda_frames':1200,'native_glides':lengths,'gopher_campaign_hardware':gc})
res['cases']={};res['budget_warning_frames']={}
for t in ('password','fatal','blocked','budget','alternate','last_win','last_fatal'):
 for r in range(1,16):
  d=W/'cases'/f'{r:02}-{t}';z=J(d/'case.json')
  mem=np.fromfile(d/'case.raw',dtype='u1').reshape(-1,132)
  assert z['rom_sha']==h and len(mem)==z['total_frames']==(d/'case.tape').stat().st_size
  assert z['room']==r and np.all(mem[1:,128:130]==np.array([6,1]))
  res['cases'][t]=res['cases'].get(t,0)+1
  if t in ('budget','password'):
   g=gopher(d/'gopher.tsv',d/'case.tape');assert len(g)==len(mem)
   m=ms[r-1];assert (g[-1][5],g[-1][0x26],g[-1][0x33],g[-1][0x36])==(r-1,0,m['budget'],0),(r,t)
  if t=='budget':
   q=mem[:,0x35]
   counts=[int(np.count_nonzero(((q&128)!=0)&((q&127)==i))) for i in range(4)]
   assert counts==[32]*4 and z['collapse_frames']==48 and z['fallback']==r
   res['budget_warning_frames'][r]=counts
def fr(d):return J(d/'frames.json')
def compare(da,db,bus):
 a,b=fr(da),fr(db)
 assert [[x[0],x[1],x[3],x[4],x[5]] for x in a]==[[x[0],x[1],x[3],x[4],x[5]] for x in b]
 assert H(da/'audio.wav')==H(db/'audio.wav')
 for n in bus:
  p,q=[d/f'bus-{n}.bin' for d in (da,db)];assert p.stat().st_size and H(p)==H(q)
 return len(a),len(bus)
res['tutorial_frames'],res['tutorial_bus_windows']=compare(W/'side/tutorial-old',W/'side/tutorial-new',[31,55,113,165,195])
res['fri']=[]
for j in range(4):
 a,b=[W/'fri'/f'{v}-{j}' for v in ('old','new')]
 n,k=compare(a,b,[140+j,240+j,270+j])
 seed={bytes.fromhex(x[2])[0x39] for x in fr(b)}&set(range(10,14));assert len(seed)==1
 res['fri'].append({'seed':seed.pop(),'frames':n,'bus_windows':k})
assert {x['seed'] for x in res['fri']}==set(range(10,14))
def wav(d):
 with wave.open(str(d/'audio.wav'),'rb') as f:
  assert f.getnchannels()==2
  return np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').reshape(-1,2)
res['fire']={}
for j in (3,5,11):
 d=W/'side';s,n=map(int,(d/f'hold-{j:02}.txt').read_text().split())
 a,b=[d/f'{v}-{j:02}' for v in ('neutral','held')];fa,fb=fr(a),fr(b)
 i,k=fb[s+1][4],fb[s+n-1][4]
 assert k==fa[s+n-1][4] and np.count_nonzero(wav(a)[i:k]) and not np.count_nonzero(wav(b)[i:k])
 for x,y in zip(fa[s:s+n],fb[s:s+n]):
  assert x[5]==y[5]
  u,v=bytes.fromhex(x[2]),bytes.fromhex(y[2])
  assert all(u[k]==v[k] for k in (*range(8),0x26,0x33,0x34,0x35,0x36))
 res['fire'][j]=k-i
res['collapse_controls']={}
for j in (3,11,14,15):
 d=W/'side/critical'; x=J(d/f'{j:02}.json');q=x['start'];e=x['hold_end_exclusive'];want=x['expected_budget']
 a,b=[gopher(d/f'{j:02}-{v}.tsv',d/f'{j:02}-{v}.tape') for v in ('control','held')]
 assert len(a)==len(b)>e and any(t[0x34]>=64 for t in b[q:e])
 assert all(all(u[f]==v[f] for f in (5,0x26,0x33,0x36)) for u,v in zip(a,b))
 assert (b[-1][5],b[-1][0x33],b[-1][0x26])==(j-1,want,0)
 res['collapse_controls'][j]={'hold_frames':e-q,'frames':len(b),'result':'FIRE+SELECT+right: same slot and fresh budget'}
res['reset']=[]
for p in sorted((W/'stress').glob('reset-*.tape')):
 a=gopher(p.with_suffix('.tsv'),p);i=next(i for i,k in enumerate(p.read_bytes()) if k&4)
 assert (a[i+6][0x26],a[i+6][5])==(1,0) and (a[-1][0x26],a[-1][5])==(0,0),p
 res['reset'].append(p.stem)
for p in sorted((W/'stress').glob('fri-*.tsv')):
 a=gopher(p);assert a[-1][0x26]==1,p;res['reset'].append(p.stem)
assert len(res['reset'])==7
def cod(d):return [x for x in fr(W/'side'/d) if bytes.fromhex(x[2])[0x26]==2]
old=cod('coda-old');new=cod('coda-new');phase=cod('coda-phase')
assert len(old)==len(new)==len(phase)==1200
p=lambda a,b:sum(x[5]==y[5] for x,y in zip(a,b))
res['coda_pixel_comparison']={'natural': [p(old[:400],new[:400]),p(old[400:],new[400:])],'phase_control': [p(old[:400],phase[:400]),p(old[400:],phase[400:])], 'old_initial_P1':bytes.fromhex(old[0][2])[1],'new_initial_P1':bytes.fromhex(new[0][2])[1]}
game=fr(W/'side/coda-new');res['P2_campaign_effect_frames']={r+1:sum(1 for x in game if (b:=bytes.fromhex(x[2]))[5]==r and b[0x26]==0 and b[0x2d]>0) for r in range(15)}
p=W/'evidence/native-index.json';p.write_text(json.dumps(res,indent=2)+'\n')
print(p)
