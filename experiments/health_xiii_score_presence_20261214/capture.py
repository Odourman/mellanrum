from pathlib import Path
import subprocess as sp,os,time,json,hashlib,sys,re
from PIL import Image
O=Path(__file__).resolve().parent;P=O/sys.argv[1];K=O/'kit/kit';D=O/os.environ.get('PIXEL_OUT','pix_'+sys.argv[1]);D.mkdir(exist_ok=True);base=D/'base';base.mkdir(exist_ok=True);snaps=D/'snaps';snaps.mkdir(exist_ok=True);out=D/'native';out.mkdir(exist_ok=True)
rom=P/'r3.bin';sha=hashlib.sha256(rom.read_bytes()).hexdigest()
cases=json.loads((O/os.environ.get('PIXEL_CASES','pixel_cases.json')).read_text());
if len(sys.argv)>2: cases=cases[:int(sys.argv[2])]
(base/'autoexec.script').write_text('frame #4\n');env={**os.environ,'PATH':str(K/'bin')+':'+os.environ['PATH'],'LD_LIBRARY_PATH':str(K/'lib'),'SDL_AUDIODRIVER':'dummy','SDL_VIDEODRIVER':'x11','HOME':str(base)}
log=(D/'stella.log').open('w');p=sp.Popen([str(K/'bin/stella'),'-basedir',str(base),'-debug','-fullscreen','0','-video','software','-autopause','0','-bs','F6','-format','NTSC','-audio.enabled','0','-dbg.res','1280x900','-phosphor','never','-ss1x','1','-sssingle','0','-snapsavedir',str(snaps),str(rom)],env=env,stdout=log,stderr=sp.STDOUT)
def x(*args):return sp.check_output(['xdotool',*args],env=env,stderr=sp.STDOUT,timeout=10)
def cmd(s):x('type','--clearmodifiers','--delay','0',s);x('key','Return')
def checkpoint(c):
 a=bytes.fromhex(c['ram']);label=c['label'];f=D/(label+'.script');rows=['frame #1','joy0Fire 1','joy0Up 1','joy0Down 1','joy0Left 1','joy0Right 1']+['ram $%02x '%(0x80+i)+' '.join('#%d'%v for v in a[i:i+8]) for i in range(0,len(a),8)]+['scanLine #240','dump $80 $ff #7'];f.write_text('\n'.join(rows)+'\n');before=set(base.rglob('*.dump'));cmd('exec '+str(f))
 for _ in range(150):
  new=set(base.rglob('*.dump'))-before
  if new:
   q=next(iter(new));time.sleep(.03);txt=q.read_text();q.rename(out/(label+'.dump'));break
  time.sleep(.025)
 else:
  sp.run(['/usr/bin/magick-im7.q16','import','-window','root',str(D/'failure.png')],env=env);raise RuntimeError(('no dump',label))
 t=[]
 for l in txt.splitlines():
  if re.match(r'^\s*(?:00)?[89a-fA-F][0-9a-fA-F]:',l):t+=re.findall(r'(?<![\da-fA-F])[\da-fA-F]{2}(?![\da-fA-F])',l.split(':',1)[1])
 assert len(t)==128,(label,txt);b=bytes.fromhex(' '.join(t));before=set(snaps.glob('*.png'));cmd('saveSnap')
 for _ in range(150):
  new=set(snaps.glob('*.png'))-before
  if new:
   q=next(iter(new))
   try:
    im=Image.open(q).convert('RGB');assert im.size==(320,228) and True;break
   except (OSError,AssertionError):pass
  time.sleep(.025)
 else:raise RuntimeError(('snapshot invalid',label,new))
 dest=out/(label+'.png');q.rename(dest);return {**c,'actual_ram':b.hex(),'actual_p0':[b[0x22],b[0x20]],'actual_p1':[b[0x23],b[0x21]],'frame_counter':b[0xe],'png_sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}
res=[]
try:
 for n in range(100):
  try:w=x('search','--onlyvisible','--pid',str(p.pid)).decode().split()[-1];break
  except:time.sleep(.1)
 else:raise RuntimeError('No window')
 time.sleep(.5);x('mousemove','250','581','click','1');time.sleep(.1)

 for c in cases:
  r=checkpoint(c);res.append(r);(D/'results.json').write_text(json.dumps({'rom_sha256':sha,'cases':res},indent=2));print(c['label'],r['actual_p0'],r['actual_p1'],c['p0'],c['p1'],r['frame_counter'],flush=True)
finally:p.terminate();p.wait(timeout=10);log.close()
