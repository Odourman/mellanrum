from pathlib import Path
import subprocess as sp, os, time, json, hashlib, sys, re
from PIL import Image
R=Path(__file__).resolve().parent; B=R/sys.argv[1]; label=sys.argv[2]; start,end=map(int,sys.argv[3:5]);offset=int(sys.argv[5]) if len(sys.argv)>5 else 0;D=B/'overlap_pixels'/label;D.mkdir(parents=True,exist_ok=True);K=R/'kit/kit';base=D/'base';base.mkdir(exist_ok=True);snaps=D/'snaps';snaps.mkdir(exist_ok=True);out=D/'native';out.mkdir(exist_ok=True)
M=json.load(open(B/'locked_maps.json'));W=json.load(open(R/'oracle/results/witnesses.json'));cases=[]
for i,m in enumerate(M):
 for kind,s in [('initial',[m['owl'],m['hunter'],m['heading']])]+[('overlap',e['state']) for e in W['overlap'] if e['room']==m['id']]:
  for ph in range(4):cases.append((i,kind,s,ph))
assert len(cases)==672
(base/'autoexec.script').write_text('frame #4\nscanLine #240\n');env={**os.environ,'PATH':str(K/'bin')+':'+os.environ['PATH'],'LD_LIBRARY_PATH':str(K/'lib'),'SDL_AUDIODRIVER':'dummy','SDL_VIDEODRIVER':'x11','HOME':str(base)}
log=(D/'stella.log').open('w');p=sp.Popen([str(K/'bin/stella'),'-basedir',str(base),'-debug','-fullscreen','0','-video','software','-autopause','0','-bs','F6','-format','NTSC','-audio.enabled','0','-dbg.res','1280x900','-phosphor','never','-ss1x','1','-sssingle','0','-snapsavedir',str(snaps),str(B/'r3.bin')],env=env,stdout=log,stderr=sp.STDOUT)
def x(*args):return sp.check_output(['xdotool',*args],env=env,stderr=sp.STDOUT,timeout=5)
def cmd(s):x('type','--clearmodifiers','--delay','0',s);x('key','Return')
try:
 for n in range(40):
  try:w=x('search','--onlyvisible','--pid',str(p.pid)).decode().split()[-1];break
  except:time.sleep(.1)
 else:raise RuntimeError('No window')
 time.sleep(1.0);x('mousemove','250','581','click','1');time.sleep(.1)
 # Script executed in prompt; after completion GUI must redraw before saveSnap command.
 res=[]
 for j in range(start,min(end,len(cases))):
  i,kind,s,ph=cases[j];m=M[i];f=D/'inject.script';f.write_text('\n'.join([f'ram $a6 $00',f'ram $85 ${i:02x}',f'ram $84 ${i:02x}',f'ram $80 #{s[0]} #{s[1]} #{s[2]} #{m["stone"]}',f'ram $97 #{s[0]} #{s[1]} #{s[2]}',f'ram $93 ${i*6:02x}','ram $87 $00','ram $b1 $01','ram $8b $f0','ram $88 $00 $00',f'ram $8e #{ph*8+2+offset}','ram $ab $00 $00 $00 $00','frame #2','scanLine #240','']) )
  before=set(snaps.glob('*.png'));cmd('exec '+str(f));time.sleep(.32);cmd('saveSnap');
  for _ in range(30):
   new=set(snaps.glob('*.png'))-before
   if new:
    q=next(iter(new));
    try:
     im=Image.open(q).convert('RGB');assert im.size==(320,228) and len(im.getcolors(100000))>=4;break
    except (OSError,AssertionError):pass
   time.sleep(.04)
  else:raise RuntimeError(('snapshot invalid',j,new))
  dest=out/(f'{j:04d}-{m["id"]}-{kind}-phase{ph}.png');q.rename(dest);rec={'case':j,'room':m['id'],'kind':kind,'state':s,'phase':ph,'presence_phase_seed':offset//32,'file':dest.name,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()};res.append(rec)
  if j%20==0:print(j,rec,flush=True)
  (D/'capture_results.json').write_text(json.dumps({'rom_sha256':hashlib.sha256((B/'r3.bin').read_bytes()).hexdigest(),'cases':res},indent=2))
finally:p.terminate();p.wait(timeout=10);log.close()
