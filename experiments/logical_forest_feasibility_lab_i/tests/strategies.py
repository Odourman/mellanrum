"""One fixed-seed native Stella attempt per room/policy; no direct RAM writes or loop oracle."""
import sys,random,json,hashlib,statistics,os
from pathlib import Path
sys.path.insert(0,'design/MODEL');import logical
from libretro_stella_capture import Core
R=Path.cwd();rid=sys.argv[1];r=next(r for r in logical.load('campaign.json') if r['id']==rid);room=int(rid)-1
prefix=[int(x,16) for x in Path('play/mask.txt').read_text().splitlines()];st=[json.loads(l) for l in Path('play/state.jsonl').read_text().splitlines()];n=next(i for i,_,a in st if a['room']==room and a['mode']==1)+1;prefix=prefix[:n];pp=list(logical.plans(r));init=(0,)*len(r['pairs']);BUDGET=14400;all_results=[]
def gray(n):
 if n==0:return [()]
 a=gray(n-1);return [(i,)+p for i in range(3) for p in (a if i%2==0 else a[::-1])]
for pol in ('random_edits','random_complete','gray','greedy_observed','known_solution'):
 out=Path('strategies6')/rid/pol;out.mkdir(parents=True,exist_ok=True);rng=random.Random(2600+room)
 c=Core(str(R/'ref/tools/bin/stella_libretro.so'),str(R/'experiment/build1/MELLANRUM_16K_NTSC_F6.bin'),out,0);masks=[];trials=[];edits=0;cursor_steps=0;fire_edges=0;decisions=0;err=[]
 def ram():return c.memory()
 def v(a):return ram()[a-128]
 def run(mask=0,n=1):
  for _ in range(n):c.run({i for i in range(16) if mask>>i&1},len(masks));masks.append(mask)
 def move(x,y):
  global cursor_steps
  for _ in range(20):
   a,b=v(0xcc),v(0xcd)
   if (a,b)==(x,y):return
   k=7 if a<x else 6 if a>x else 5 if b<y else 4;run(1<<k);run();cursor_steps+=1
  raise AssertionError('cursor')
 def fire():
  global fire_edges
  run(1);run();fire_edges+=1
 try:
  for mask in prefix:run(mask)
  assert (v(0xb8),v(0xb9),v(0xc3))==(1,room,0)
  start=len(masks);p=init;cur=init;tested=set();score={};seq=pp[:];rng.shuffle(seq);seq=seq if pol=='random_complete' else gray(len(p)) if pol=='gray' else [tuple(logical.evaluate(r)['best'])] if pol=='known_solution' else []
  while len(masks)-start < BUDGET:
   if pol=='random_edits':
    q=p
    for _ in range(rng.randint(1,max(1,len(p)))):q=rng.choice(list(logical.neighbors(r,q)))[1]
   elif pol=='greedy_observed':
    if not tested:q=p
    else:
     # choose neighbor of most promising observed plan; no untried plan flight simulation
     frontier=[(sc,parent,z) for parent,sc in score.items() for _,z in logical.neighbors(r,parent) if z not in tested]
     if not frontier:break
     sc,parent,q=min(frontier,key=lambda z:(z[0],logical.cost(p,z[2]),z[2]))
   else:
    if not seq:break
    q=seq.pop(0)
   trial_start=len(masks);nedit=0
   for x,y in logical.trace_edits(r,p,q):
    move(x,y);fire();edits+=1;nedit+=1
    p=logical.edit(r,p,x,y);assert p is not None
   assert p==q and all((v(0xd8)>>i&1)==(q[i]==1) and (v(0xd9)>>i&1)==(q[i]==2) for i in range(len(q)))
   move(4,r['ty']);fire();decisions+=1;assert v(0xc3)==1
   md=abs(v(0xbc)-8)+abs(v(0xbd)-r['ey']);ticks=0
   while v(0xb8)==1 and ticks<24 and len(masks)-start<BUDGET:
    b=v(0xc6);run();
    if v(0xc6)!=b:
     ticks+=1;md=min(md,abs(v(0xbc)-8)+abs(v(0xbd)-r['ey']))
   win=v(0xb8)==2;trials.append({'plan':q,'win':win,'flight_ticks':ticks,'elapsed_frames':len(masks)-trial_start,'edits':nedit,'closest_observed':md});tested.add(q);score[q]=md
   if win:break
   fire();assert v(0xc3)==0 and (v(0xbc),v(0xbd),v(0xbe))==(4,r['ty'],r['heading']);assert v(0xf6)==v(0xf7)==0
  result={'room':rid,'policy':pol,'seed':2600+room,'frames':len(masks)-start,'trials':trials,'win':v(0xb8)==2,'edits':edits,'cursor_steps':cursor_steps,'fire_edges':fire_edges,'errors':err,'rom_sha256':c.info['rom_sha256'],'prefix':start}
 except Exception as e:
  import traceback;traceback.print_exc();result={'room':rid,'policy':pol,'errors':[str(e)],'frames':len(masks),'win':False,'trials':trials,'rom_sha256':c.info['rom_sha256']}
 finally:
  c.close();(out/'mask.txt').write_text(''.join(f'{x:04x}\n' for x in masks));(out/'result.json').write_text(json.dumps(result,indent=2));all_results.append(result);print(rid,pol,result['win'],result['frames'],len(trials),result['errors'],flush=True)
(Path('strategies6')/rid/'results.json').write_text(json.dumps(all_results,indent=2))
