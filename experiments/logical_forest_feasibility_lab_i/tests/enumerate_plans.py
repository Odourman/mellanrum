import sys,os,json,hashlib,random,subprocess,csv
from pathlib import Path
from collections import Counter
sys.path.insert(0,'design/MODEL');import logical
from libretro_stella_capture import Core,write_png
R=Path.cwd(); ROM=R/'experiment/build1/MELLANRUM_16K_NTSC_F6.bin'; OUT=R/'enumerate';OUT.mkdir(exist_ok=True)
rooms=[r for r in logical.load('campaign.json') if r['id'] in ['03','08','11','15']]
core=Core(str(R/'ref/tools/bin/stella_libretro.so'),str(ROM),OUT,0); print(core.info,flush=True)
frames=0; masks=[]; logs=[]; checks=[]; snapshots=[]; errors=[]; vid=None
# direct RAM read, no writes. pixel capture at natural controller inputs only.
def get():return core.memory()
def val(addr):return get()[addr-128]
def state():
 m=get();return {'mode':m[0x38],'room':m[0x39],'owl':[m[0x3c],m[0x3d],m[0x3e]],'flags':m[0x5c],'plan':[m[0x58],m[0x59]],'phase':m[0x43],'cursor':[m[0x4c],m[0x4d]],'beat':m[0x46],'tick':m[0x47],'ack':m[0x56],'map':list(m[0x30:0x38]),'clock':[m[0x4a],m[0x4b],m[0x70]],'canary':m[0x76:0x78].hex()}
def step(mask=0,n=1):
 global frames,vid
 for _ in range(n):
  core.run({i for i in range(16) if mask>>i&1},frames);masks.append(mask);s=state();logs.append([frames,mask,s]);frames+=1
  if os.environ.get('VIDEO') and core.pixels:
   # pixel format RGB565 or XRGB8888
   import numpy as np
   if core.pixfmt==1: rgb=np.frombuffer(core.pixels,np.uint8).reshape(core.height,core.pitch)[:,:core.width*4].reshape(core.height,core.width,4)[:,:,[2,1,0]]
   else:
    a=np.frombuffer(core.pixels,'<u2').reshape(core.height,core.pitch//2)[:,:core.width];rgb=np.stack([((a>>11)&31)*255//31,((a>>5)&63)*255//63,(a&31)*255//31],axis=-1).astype(np.uint8)
   if vid is None:
    vid=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{core.width}x{core.height}','-r','60','-i','-','-vf','scale=iw*3:ih*2:flags=neighbor','-c:v','libx264','-preset','ultrafast','-crf','20','-pix_fmt','yuv420p',str(OUT/'video_noaudio.mp4')],stdin=subprocess.PIPE)
   vid.stdin.write(rgb.tobytes())
 return s
def snap(label):
 file=OUT/(label+'.png');write_png(file,core.width,core.height,core.pitch,core.pixels,core.pixfmt);snapshots.append({'label':label,'frame':frames-1,'state':state()})
def move(x,y):
 for _ in range(25):
  a,b=state()['cursor'];
  if (a,b)==(x,y):return
  key=7 if a<x else 6 if a>x else 5 if b<y else 4
  step(1<<key);step()
 raise AssertionError(('move failed',state(),x,y))
def fire():step(1);return step()
def pdecode(r,s):return tuple(1 if s['plan'][0]>>i&1 else 2 if s['plan'][1]>>i&1 else 0 for i in range(len(r['pairs'])))
def expected_map(r,p):return [255 if y in (0,7) else sum(1<<(x-1) for x in range(1,9) if logical.base(r,x,y) and not (logical.lookup(r).get((x,y)) and p[logical.lookup(r)[(x,y)][0]]==logical.lookup(r)[(x,y)][1])) for y in range(8)]
def chk(r,p,expected=None,label=''):
 s=state();assert pdecode(r,s)==tuple(p),(label,p,s);live=expected[4] if expected else p
 assert s['map']==expected_map(r,live),(label,'map',s,expected_map(r,live));
 if expected:assert (*s['owl'],s['flags'])==expected[:4],(label,'owl',s,expected)
 assert s['canary']=='0000',(label,s);checks.append({'frame':frames-1,'label':label,'room':r['id'],'state':s,'expected':expected})
def edit_to(r,old,new):
 p=old
 for x,y in logical.trace_edits(r,old,new):
  move(x,y);q=logical.edit(r,p,x,y);assert q is not None;fire();chk(r,q,label='edit');p=q
 return p
def release(r,p):move(4,r['ty']);fire();assert state()['phase']==1,('release',state());chk(r,p,logical.launch(r,p),'launch')
def recall(r,p):move(4,r['ty']);fire();assert state()['phase']==0,('recall',state());chk(r,p,logical.launch(r,p),'recall')
def fly(r,p,limit=100,win=False):
 s=logical.launch(r,p)
 for i in range(limit):
  b=state()['beat']; n=0
  while state()['beat']==b and state()['mode']==1 and n<55:step();n+=1
  s=logical.tick(r,s);chk(r,p,s,'flight');
  if logical.win(r,s):assert state()['mode']==2;return True
  assert state()['mode']==1
 return False
# All 900 red configurations, real input and physical framebuffer.
import numpy as np
import hashlib
results=[];pixel_errors=[];invalid_checks=[]
def bitmap():
 a=np.frombuffer(core.pixels,np.uint8).reshape(core.height,core.pitch)[:,:core.width*4].reshape(core.height,core.width,4)
 return a[:,:,[2,1,0]]
def verify_pixels(r,p):
 s=state();pix=bitmap();pf=pix[34,5];same=np.all(pix==pf,axis=-1);wrong=[];foot_wrong=[]
 for y in range(1,7):
  for x in range(1,9):
   a=same[33+y*20:50+y*20,x*16:x*16+16].copy()
   if s['cursor']==[x,y]:a[:8,12:]=False # TIA ball shares PF color
   expected=bool(s['map'][y]&(1<<(x-1)))
   if bool(a.any())!=expected:wrong.append([x,y,int(a.sum()),expected])
   target=16 if expected and logical.lookup(r).get((x,y)) else 0
   count=int(same[49+y*20,x*16:x*16+16].sum())
   if count!=target:foot_wrong.append([x,y,count,target])
 if wrong or foot_wrong:pixel_errors.append({'room':r['id'],'plan':p,'state':s,'occupancy':wrong,'foot':foot_wrong});snap('pixel_error_'+str(len(pixel_errors)))
 results.append({'room':r['id'],'plan':p,'frame':frames-1,'framebuffer_sha256':hashlib.sha256(core.pixels).hexdigest(),'occupancy_errors':wrong,'foot_errors':foot_wrong,'map':s['map']})
try:
 step(n=8);fire();step(n=3)
 for r in rooms:
  assert state()['room']==int(r['id'])-1;p=(0,)*len(r['pairs']);chk(r,p,logical.launch(r,p),'entry')
  for q in logical.plans(r):
   p=edit_to(r,p,q);chk(r,p,label='all_plans');verify_pixels(r,p)
  # test all mutable hole denial paths once plus fixed/empty/edge; legal map must remain unchanged
  for i,(l,y) in enumerate(r['pairs']):
   for side in (1,2):
    q=tuple(side if k==i else 0 for k in range(len(p)));p=edit_to(r,p,q);x=l if side==1 else 9-l;move(x,y);fire();chk(r,p,label='hole_denied');assert state()['ack']==2;invalid_checks.append([r['id'],x,y,'hole'])
  for x,y in [(0,0),(8,r['ey']),next((x,y) for y in range(1,7) for x in range(1,9) if logical.base(r,x,y) and not logical.lookup(r).get((x,y)))]:
   move(x,y);fire();chk(r,p,label='nonmutable_denied');assert state()['ack']==2;invalid_checks.append([r['id'],x,y,'fixed_or_boundary_or_exit'])
  a=logical.evaluate(r);best=tuple(a['winning_plans'][-1]);p=edit_to(r,p,best);release(r,p);assert fly(r,p,100,True);snap(r['id']+'_alternative_win');step(n=73);print('ENUM',r['id'],len(results),len(pixel_errors),'frames',frames,flush=True)
except Exception as e:
 import traceback;traceback.print_exc();errors.append(str(e));snap('FAIL')
finally:
 core.close();(OUT/'mask.txt').write_text(''.join(f'{x:04x}\n' for x in masks));(OUT/'checks.json').write_text(json.dumps(checks));(OUT/'results.json').write_text(json.dumps(results));(OUT/'pixel_errors.json').write_text(json.dumps(pixel_errors,indent=2));(OUT/'invalid.json').write_text(json.dumps(invalid_checks));(OUT/'result.json').write_text(json.dumps({'core':core.info,'frames':frames,'configs':len(results),'checks':len(checks),'invalid':len(invalid_checks),'pixel_errors':len(pixel_errors),'errors':errors},indent=2));print('DONE',frames,len(results),len(pixel_errors),errors,flush=True)
