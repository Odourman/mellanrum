#!/usr/bin/env python3
'''Actual Stella controller input lines, from cold boot, no RAM injection. Selected password and restart transitions.''' 
from pathlib import Path
import subprocess as sp,os,time,json,hashlib,sys,re
R=Path(__file__).parent;v=sys.argv[1];room=int(sys.argv[2]);P=R/v;K=R/'kit/kit';D=R/'mode_input'/v/str(room);D.mkdir(parents=True,exist_ok=True);base=D/'base';base.mkdir(exist_ok=True);out=D/'dumps';out.mkdir(exist_ok=True)
rom=P/'r3.bin';codes=json.load(open(R/'reference/ci/inputs/password_table.json'))['codes'];code=str(codes[room-1]['code']);m=json.load(open(P/'locked_maps.json'))[room];(base/'autoexec.script').write_text('frame #4\n');env={**os.environ,'PATH':str(K/'bin')+':'+os.environ['PATH'],'LD_LIBRARY_PATH':str(K/'lib'),'SDL_AUDIODRIVER':'dummy','SDL_VIDEODRIVER':'x11','HOME':str(base)}
log=(D/'stella.log').open('w');p=sp.Popen([str(K/'bin/stella'),'-basedir',str(base),'-debug','-fullscreen','0','-video','software','-autopause','0','-bs','F6','-format','NTSC','-audio.enabled','0','-dbg.res','1280x900','-phosphor','never',str(rom)],env=env,stdout=log,stderr=sp.STDOUT)
def x(*args):return sp.check_output(['xdotool',*args],env=env,stderr=sp.STDOUT,timeout=10)
def cmd(s):x('type','--clearmodifiers','--delay','0',s);x('key','Return')
release=['joy0'+d+' 1' for d in ['Up','Down','Left','Right','Fire']]
def tap(k):return ['joy0'+k+' 0','frame #1','joy0'+k+' 1','frame #2']
res=[]
def sample(label,rows,expected):
 f=D/(label+'.script');f.write_text('\n'.join(rows+['dump $80 $ff #7'])+'\n');cmd('exec '+str(f))
 for _ in range(250):
  fs=list(base.rglob('*.dump'))
  if fs:
   q=fs[0];txt=q.read_text();t=[]
   for l in txt.splitlines():
    if re.match(r'^\s*(?:00)?[89a-fA-F][0-9a-fA-F]:',l):t+=re.findall(r'(?<![\da-fA-F])[\da-fA-F]{2}(?![\da-fA-F])',l.split(':',1)[1])
   if len(t)==128 and 'XS:' in txt:
    q.rename(out/(label+'.dump'));b=bytes.fromhex(' '.join(t));checks={hex(k):b[k-0x80]==z for k,z in expected.items()};res.append({'label':label,'ram':b.hex(),'checks':checks,'pass':all(checks.values())});print(label,checks,flush=True);return b
  time.sleep(.025)
 raise RuntimeError(('dump missing',label))
try:
 for n in range(100):
  try:w=x('search','--onlyvisible','--pid',str(p.pid)).decode().split()[-1];break
  except:time.sleep(.1)
 else:raise RuntimeError('No window')
 time.sleep(.5);x('mousemove','250','581','click','1');time.sleep(.1)
 sample('title',release+['frame #4'],{0xa6:1})
 sample('menu',tap('Fire'),{0xa6:3,0xb2:0})
 sample('menu_code',tap('Down'),{0xa6:3,0xb2:1})
 sample('entry',tap('Fire'),{0xa6:4,0xab:0,0xac:0,0xad:0,0xae:0})
 sample('invalid',tap('Fire'),{0xa6:4,0xb0:1})
 rows=[]
 for i,d in enumerate(map(int,code)):
  for _ in range(min(d,10-d)):rows+=tap('Up' if d<=5 else 'Down')
  if i<3:rows+=tap('Right')
 sample('code',rows,{0xa6:4,**{0xab+i:int(x) for i,x in enumerate(code)}})
 sample('enter',tap('Fire'),{0xa6:0,0x84:room,0x85:room,0x80:m['owl'],0x81:m['hunter'],0x82:m['heading']})
 sample('restart',tap('Fire'),{0xa6:0,0x84:room,0x85:room,0x80:m['owl'],0x81:m['hunter'],0x82:m['heading']})
finally:
 p.terminate();p.wait(timeout=10);log.close();(D/'results.json').write_text(json.dumps({'rom_sha256':hashlib.sha256(rom.read_bytes()).hexdigest(),'room':room,'code':code,'pass':len(res)==8 and all(x['pass'] for x in res),'cases':res},indent=2))
