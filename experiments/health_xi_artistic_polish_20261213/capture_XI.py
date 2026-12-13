from pathlib import Path
import subprocess as sp,os,time,json,hashlib,sys,re
from PIL import Image
R=Path(__file__).resolve().parent; ROOT=R.parent; B=R/'variants'/sys.argv[1]; label=sys.argv[1];D=R/'captures'/label;D.mkdir(parents=True,exist_ok=True);K=ROOT/'kit/kit';base=D/'base';base.mkdir(exist_ok=True);snaps=D/'snaps';snaps.mkdir(exist_ok=True);out=D/'native';out.mkdir(exist_ok=True)
M=json.load(open(B/'locked_maps.json'));W=json.load(open(ROOT/'oracle/results/witnesses.json'));cases=[]
for i,m in enumerate(M):
 for kind,s in [('initial',[m['owl'],m['hunter'],m['heading']])]+[('overlap',e['state']) for e in W['overlap'] if e['room']==m['id']][:1]:
  for ph in (0,1,2,3) if kind=='overlap' else (0,):cases.append((i,kind,s,ph,0,0))
for e in W['events']:
 i=next(i for i,m in enumerate(M) if m['id']==e['room']);cases.append((i,'intrusion',e['pose'],0,10,3 if i>=10 else 1))
(base/'autoexec.script').write_text('frame #4\nscanLine #240\n');env={**os.environ,'PATH':str(K/'bin')+':'+os.environ['PATH'],'LD_LIBRARY_PATH':str(K/'lib'),'SDL_AUDIODRIVER':'dummy','SDL_VIDEODRIVER':'x11','HOME':str(base)}
log=(D/'stella.log').open('w');p=sp.Popen([str(K/'bin/stella'),'-basedir',str(base),'-debug','-fullscreen','0','-video','software','-autopause','0','-bs','F6','-format','NTSC','-audio.enabled','0','-dbg.res','1280x900','-phosphor','never','-ss1x','1','-sssingle','0','-snapsavedir',str(snaps),str(B/'r3.bin')],env=env,stdout=log,stderr=sp.STDOUT)
def x(*args):return sp.check_output(['xdotool',*args],env=env,stderr=sp.STDOUT,timeout=10)
def cmd(s):x('type','--clearmodifiers','--delay','0',s);x('key','Return')
def run_script(rows):
 f=D/'inject.script';f.write_text('\n'.join(rows)+'\n');cmd('exec '+str(f));time.sleep(.32)
def shot(name):
 before=set(snaps.glob('*.png'));cmd('saveSnap')
 for _ in range(60):
  new=set(snaps.glob('*.png'))-before
  if new:
   q=next(iter(new))
   try:
    im=Image.open(q).convert('RGB');assert im.size==(320,228) and len(im.getcolors(100000))>=4;break
   except (OSError,AssertionError):pass
  time.sleep(.04)
 else:raise RuntimeError(('snapshot invalid',name,new))
 dest=out/(name+'.png');q.rename(dest);return {'file':dest.name,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}
res=[]
def record(rec):
 res.append(rec);(D/'capture_results.json').write_text(json.dumps({'rom_sha256':hashlib.sha256((B/'r3.bin').read_bytes()).hexdigest(),'cases':res},indent=2));print(json.dumps(rec),flush=True)
try:
 for n in range(70):
  try:w=x('search','--onlyvisible','--pid',str(p.pid)).decode().split()[-1];break
  except:time.sleep(.1)
 else:raise RuntimeError('No window')
 time.sleep(1.0);x('mousemove','250','581','click','1');time.sleep(.1)
 for i,kind,s,ph,t,flags in cases:
  m=M[i];rows=[f'ram $a6 $00',f'ram $85 ${i:02x}',f'ram $84 ${i:02x}',f'ram $80 #{s[0]} #{s[1]} #{s[2]} #{m["stone"]}',f'ram $97 #{s[0]} #{s[1]} #{s[2]}',f'ram $93 ${i*6:02x}','ram $87 $00','ram $b1 $01','ram $8b $f0','ram $88 $00 $00',f'ram $8e #{ph*8+2}',f'ram $ab $00 $00 #{t} #{flags}','frame #2','scanLine #240']
  run_script(rows);record({'room':m['id'],'kind':kind,'state':s,'phase':ph,'injected_effect':t,**shot(f'{m["id"]}-{kind}-phase{ph}')})
 # Native continuous death from identical injected actual contact pose. The countdown is advanced by native CPU, not synthesized.
 # Gopher sample RAM from the preceding actual contact at timer 36. Exact current-frame state, not poked per frame.
 trace=(R/'variants/polish/death_nativeXI.log').read_text();rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',trace,re.M);a=bytes.fromhex(' '.join(rr[8:16]));assert a[0x2b]==36
 # Set live state in 0x80..0xbb only, then enter next natural frame; choose 37 so first rendered frame=36.
 a=bytearray(a);a[0x2b]=37
 rows=['ram $%02x '%(0x80+i)+' '.join('$%02x'%x for x in a[i:min(i+8,0x3c)]) for i in range(0,0x3c,8)]
 run_script(rows+['frame #1','scanLine #240']);
 for i in range(36):
  record({'room':'01','kind':'death','age':i,'setup':'timer initialized once at contact pose, subsequent native frames',**shot(f'death-{i:02d}')})
  run_script(['frame #1','scanLine #240'])
 record({'room':'01','kind':'death_reload','age':36,**shot('death-reload')})
finally:p.terminate();p.wait(timeout=10);log.close()
