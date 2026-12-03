from pathlib import Path
import subprocess,os,json,csv,hashlib,collections
R=Path(__file__).parent;O=R/'fri_latched';O.mkdir(exist_ok=True)
mp={'Fire':0,'Select':2,'Reset':3,'Up':4,'Down':5,'Left':6,'Right':7,'Left Difficulty A':10,'Right Difficulty A':11,'Left Difficulty B':12};jobs=[]
for i in range(4):
 mask=O/f'fri{i}.mask';rows=list(csv.DictReader(open(R/'ref'/f'fri{i}'/'frames.csv')));mask.write_text(''.join(f'{sum(1<<mp[k] for k in r["input"].split("+") if k):04x}\n' for r in rows))
for kind in ['latched','normal']:
 for i in range(4) if kind=='latched' else [1]:
  for v in ['ref','B']:
   p=O/f'{kind}_{v}_{i}';p.mkdir(exist_ok=True);env=os.environ.copy();env.pop('MELLANRUM_LATCHED',None)
   if kind=='latched':env['MELLANRUM_LATCHED']='1'
   rom=R/'ref/build/MELLANRUM_16K_NTSC_F6.bin' if v=='ref' else R/'v2/B/build1/MELLANRUM_16K_NTSC_F6.bin'
   f=(p/'run.log').open('w');q=subprocess.Popen([str(R/'instrumented_capture'),str(R/'TOOLS/bin/stella_libretro.so'),str(rom),str(O/f'fri{i}.mask'),str(p/'trace.tsv'),str(p)],env=env,stdout=f,stderr=f);jobs.append((q,f))
 for q,f in jobs:assert q.wait()==0;f.close()
 jobs=[]
keys=['mode','room','act','renderDir','owlX','owlY','owlDir','stoneX','stoneY','exitX','exitY','polarity','phase','phaseAge','beat','beatFrames','introFrames','waitFrames','codaLo','codaHi','cursorX','cursorY','moveDir','moveWait','prevFire','prevSelect','pending','usedFire','ackFrames','ackType','slot0Key','slot0Due','slot1Key','presence','presenceEnd','intercepted','soundStep','shadowOn','fireX','fireY']
sy={x.split()[0]:int(x.split()[1],16)-128 for x in (R/'ref/build/bank3.sym').read_text().splitlines() if len(x.split())>=2 and all(z in '0123456789abcdefABCDEF' for z in x.split()[1])};res=[]
for kind in ['latched','normal']:
 for i in range(4) if kind=='latched' else [1]:
  a=O/f'{kind}_ref_{i}';b=O/f'{kind}_B_{i}';ta=list(csv.DictReader(open(a/'trace.tsv'),delimiter='\t'));tb=list(csv.DictReader(open(b/'trace.tsv'),delimiter='\t'));d=collections.Counter();f={}
  for x,y in zip(ta,tb):
   if x['fb']!=y['fb']:d['fb']+=1;f.setdefault('fb',x['frame'])
   rx=bytes.fromhex(x['ram']);ry=bytes.fromhex(y['ram'])
   for k in keys:
    if rx[sy[k]]!=ry[sy[k]]:d[k]+=1;f.setdefault(k,x['frame'])
  # compare actual bus values (ignore PC, cycle and event window differences deliberately)
  buses=[]
  for p in (a,b):
   rows=list(csv.DictReader(open(p/'bus.tsv'),delimiter='\t'));buses.append([(r['frame'],r['addr'],r['value']) for r in rows])
  busdiff=next(((x,y) for x,y in zip(*buses) if x!=y),None)
  r=dict(kind=kind,profile=i,frames=[len(ta),len(tb)],diff=dict(d),first=f,bus_lengths=list(map(len,buses)),first_bus_diff=busdiff,pcm_intentionally_diff=sum(x['pcm']!=y['pcm'] for x,y in zip(ta,tb)));res.append(r);print(r,flush=True)
(O/'results.json').write_text(json.dumps(res,indent=2))
