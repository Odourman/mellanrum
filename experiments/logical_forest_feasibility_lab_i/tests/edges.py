import sys,os,json,hashlib,random,subprocess,csv
from pathlib import Path
from collections import Counter
sys.path.insert(0,'design/MODEL');import logical
from libretro_stella_capture import Core,write_png
R=Path.cwd(); ROM=R/'experiment/build1/MELLANRUM_16K_NTSC_F6.bin'; OUT=R/'edges6';OUT.mkdir(exist_ok=True)
rooms=[r for r in logical.load('campaign.json') if r['id'] in ['03','08','11','15']]
core=Core(str(R/'ref/tools/bin/stella_libretro.so'),str(ROM),OUT,1000000); print(core.info,flush=True)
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
try:
 step(n=8);fire();step(n=3)
 for r in rooms:
  assert state()['room']==int(r['id'])-1 and state()['mode']==1
  p=(0,)*len(r['pairs']);a=logical.evaluate(r);best=tuple(a['winning_plans'][-1])
  # Select explicit reset and verify plan clear; no clock discontinuity.
  q=tuple(1 if i==0 else 0 for i in range(len(p)));p=edit_to(r,p,q)
  step(4);step();assert state()['phase']==0; p=(0,)*len(p);chk(r,p,logical.launch(r,p),'select')
  p=edit_to(r,p,(0,0,0,0,1,1) if r['id']=='15' else q);snap(r['id']+'_test_plan')
  release(r,p);s=logical.launch(r,p)
  # locked tree FIRE before next tick (distance to target at most 11 cells).
  l,y=r['pairs'][0];move(9-l,y);b=state()['beat'];fire();assert state()['beat']==b;chk(r,p,s,'blue_locked');assert state()['ack']==2
  move(4,r['ty'])
  for i in range(8 if r['id']=='15' else 1):
   b=state()['beat'];n=0
   while state()['beat']==b and state()['mode']==1 and n<55:step();n+=1
   s=logical.tick(r,s);chk(r,p,s,'trial_tick')
   if logical.win(r,s):raise AssertionError('unexpected early win')
   if r['id']=='15' and i==2:snap('15_presence')
  if r['id']=='15':
   assert s[3]&3==3 and s[4][4]==0 and p[4]==1
   snap('15_actual_regrow')
  # Fire at stone with introFrames still >0, so recall interrupts flight.
  assert state()['cursor']==[4,r['ty']];assert val(0xc8)>0
  recall(r,p);snap(r['id']+'_during_motion_recall');chk(r,p,logical.launch(r,p),'recall_midflight')
  p=edit_to(r,p,best);release(r,p);assert fly(r,p,100,True);snap(r['id']+'_win_alt');step(n=73);print('EDGE PASS',r['id'],frames,flush=True)
 step(n=725);assert state()['mode']==0
 # reset during next campaign, preserve independent music clock.
 fire();step(n=2);assert state()['mode']==1;before=state()['clock'];step(8);step();assert state()['mode']==0;after=state()['clock'];assert (after[0]*256+after[2]-(before[0]*256+before[2]))%6400==2
 snap('reset_title')
except Exception as e:
 import traceback;traceback.print_exc();errors.append(str(e));snap('FAIL')
finally:
 core.close()
 if vid:vid.stdin.close();vid.wait();subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(OUT/'video_noaudio.mp4'),'-i',str(OUT/'tia_audio.wav'),'-c:v','copy','-c:a','aac','-shortest',str(OUT/'gameplay.mp4')],check=True)
 (OUT/'mask.txt').write_text(''.join(f'{x:04x}\n' for x in masks));(OUT/'state.jsonl').write_text(''.join(json.dumps(x)+'\n' for x in logs));(OUT/'checks.json').write_text(json.dumps(checks,indent=2));(OUT/'snapshots.json').write_text(json.dumps(snapshots,indent=2));(OUT/'result.json').write_text(json.dumps({'core':core.info,'frames':frames,'checks':len(checks),'errors':errors,'counters':core.counters},indent=2));print('RESULT',frames,len(checks),errors,flush=True)
 if errors:sys.exit(1)
