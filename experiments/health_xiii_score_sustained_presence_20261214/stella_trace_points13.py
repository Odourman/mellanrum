#!/usr/bin/env python3
from pathlib import Path
import subprocess as sp,os,time,json,hashlib,sys,re
R=Path(__file__).resolve().parent; variant=sys.argv[1]; label=sys.argv[2]; script=Path(sys.argv[3]).resolve(); count=int(sys.argv[4]);P=R/variant;K=R/'kit/kit';D=R/'stella_lock'/variant/label;D.mkdir(parents=True,exist_ok=True);base=D/'base';base.mkdir(exist_ok=True);rom=P/'r3.bin';sha=hashlib.sha256(rom.read_bytes()).hexdigest()
(base/'autoexec.script').write_text('frame #4\n');env={**os.environ,'PATH':str(K/'bin')+':'+os.environ['PATH'],'LD_LIBRARY_PATH':str(K/'lib'),'SDL_AUDIODRIVER':'dummy','SDL_VIDEODRIVER':'x11','HOME':str(base)}
log=(D/'stella.log').open('w');p=sp.Popen([str(K/'bin/stella'),'-basedir',str(base),'-debug','-fullscreen','0','-video','software','-autopause','0','-bs','F6','-format','NTSC','-audio.enabled','0','-dbg.res','1280x900','-phosphor','never',str(rom)],env=env,stdout=log,stderr=sp.STDOUT)
def x(*args):return sp.check_output(['xdotool',*args],env=env,stderr=sp.STDOUT,timeout=10)
def cmd(s):x('type','--clearmodifiers','--delay','0',s);x('key','Return')
try:
 for n in range(100):
  try:w=x('search','--onlyvisible','--pid',str(p.pid)).decode().split()[-1];break
  except:time.sleep(.1)
 else:raise RuntimeError('No window')
 time.sleep(.5);x('mousemove','250','581','click','1');time.sleep(.1);cmd('exec '+str(script));time.sleep(.15);cmd('runToPc $1f7b');time.sleep(.15);cmd('print pc');cmd('print _scan');cmd('print _sCycles');cmd('print _cClocks');cmd('print a');cmd('step');cmd('print pc');cmd('print _scan');cmd('print _sCycles');cmd('print _cClocks');cmd('print __lastWrite');cmd('saveSes');cmd('dump $80 $ff #7')
 old=0;last=time.monotonic();start=last
 # dump may append to one file or create multiple timestamped files. Every dump contains 8 memory rows.
 while time.monotonic()-start<300:
  dumps=sorted(base.rglob('*.dump'),key=lambda f:f.name);rows=[]
  for f in dumps:
   for l in f.read_text().splitlines():
    if re.match(r'^\s*(?:00)?[89a-fA-F][0-9a-fA-F]:',l):rows+=re.findall(r'(?<![\da-fA-F])[\da-fA-F]{2}(?![\da-fA-F])',l.split(':',1)[1])
  if len(rows)>=128*count:break
  if len(rows)>old:old=len(rows);last=time.monotonic()
  if time.monotonic()-last>15:break
  time.sleep(.25)
 assert len(rows)==128*count,(label,count,len(rows)//128,len(rows));(D/'ram.json').write_text(json.dumps({'rom_sha256':sha,'count':count,'ram':[''.join(rows[j:j+128]) for j in range(0,len(rows),128)]},indent=2));print(label,count,'PASS capture',len(dumps),flush=True)
finally:p.terminate();p.wait(timeout=10);log.close()
