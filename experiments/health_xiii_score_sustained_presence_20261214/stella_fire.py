#!/usr/bin/env python3
'''Directed FIRE matrix using real Stella debugger input lines. No forced game transitions. One native dump for each observation.''' 
from pathlib import Path
import subprocess as sp,os,time,json,hashlib,sys,re,collections
R=Path(__file__).resolve().parent;room=sys.argv[1];P=R/'Bplus';K=R/'kit/kit';D=R/'stella_lock/Bplus'/room;D.mkdir(parents=True,exist_ok=True);base=D/'base';base.mkdir(exist_ok=True);out=D/'dumps';out.mkdir(exist_ok=True);rom=P/'r3.bin';sha=hashlib.sha256(rom.read_bytes()).hexdigest()
assert sha=='79fb5737a85f2a67e71b1821536192d486f89778a8c3cb49a169dd2b1fa04b77';j=json.load(open(R/'prior/lock_edges/lab'/room/'summary.json'));M=json.load(open(P/'locked_maps.json'));i=next(i for i,m in enumerate(M) if m['id']==room);m=M[i];s=next(w['pose'] for w in json.load(open(R/'prior/ci/results/witnesses.json'))['events'] if w['room']==room);s0=[m['owl'],m['hunter'],m['heading']];Q=json.load(open(R/'prior/ci/results/oracle_states.json'));edge=next(x for x in next(x for x in Q[room] if x['state']==s)['edges'] if x['kind']=='safe' and not x['win']);direction={'E':'Right','S':'Down','W':'Left','N':'Up'}[edge['direction']]
(base/'autoexec.script').write_text('frame #4\n');env={**os.environ,'PATH':str(K/'bin')+':'+os.environ['PATH'],'LD_LIBRARY_PATH':str(K/'lib'),'SDL_AUDIODRIVER':'dummy','SDL_VIDEODRIVER':'x11','HOME':str(base)}
log=(D/'stella.log').open('w');p=sp.Popen([str(K/'bin/stella'),'-basedir',str(base),'-debug','-fullscreen','0','-video','software','-autopause','0','-bs','F6','-format','NTSC','-audio.enabled','0','-dbg.res','1280x900','-phosphor','never',str(rom)],env=env,stdout=log,stderr=sp.STDOUT)
def x(*args):return sp.check_output(['xdotool',*args],env=env,stderr=sp.STDOUT,timeout=10)
def cmd(s):x('type','--clearmodifiers','--delay','0',s);x('key','Return')
release=['joy0'+d+' 1' for d in ['Up','Down','Left','Right','Fire']]
def sample(rows,label):
 f=D/'case.script';f.write_text('\n'.join(rows+['dump $80 $ff #7'])+'\n');assert not list(base.rglob('*.dump'));cmd('exec '+str(f))
 for _ in range(250):
  fs=list(base.rglob('*.dump'))
  if fs:
   q=fs[0];txt=q.read_text();t=[]
   for l in txt.splitlines():
    if re.match(r'^\s*(?:00)?[89a-fA-F][0-9a-fA-F]:',l):t+=re.findall(r'(?<![\da-fA-F])[\da-fA-F]{2}(?![\da-fA-F])',l.split(':',1)[1])
   if len(t)==128 and 'XS:' in txt:
    q.rename(out/(label+'.dump'));return bytes.fromhex(' '.join(t)),txt
  time.sleep(.015)
 raise RuntimeError(('dump missing',room,label))
res=[]
try:
 for n in range(100):
  try:w=x('search','--onlyvisible','--pid',str(p.pid)).decode().split()[-1];break
  except:time.sleep(.1)
 else:raise RuntimeError('No window')
 time.sleep(.5);x('mousemove','250','581','click','1');time.sleep(.1)
 for idx,c in enumerate(j['cases']):
  if 'FIRE' not in c['action']:continue
  k=c['kind'];t=c['timer'];d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:c['armed'],0x8b:240,0x88:0,0x89:int(k=='contact'),0xab:int(k=='death'),0xac:int(k=='contact'),0xad:t,0xae:3,0xaf:1,0xb0:0,0x8a:c['prev'],0xb7:c['prev'],0x8e:8,0xb9:24,0x8f:i//5,0x94:[0xb2,0x72,0xa2][i//5],**{x:0xa5 for x in range(0xf6,0xfc)}}
  rows=['frame #1']+release+[f'ram ${k:02x} #{v}' for k,v in d.items()]+['joy0'+x.title()+' 0' for x in c['action'].split('_')]+['frame #1'];b,txt=sample(rows,f'{idx:03}_0');xs=re.search(r'^XS: (.*)$',txt,re.M);assert xs;inputs=bytes.fromhex(xs.group(1).replace('-',''));checks={'guard':b[0x76:0x7c]==b'\xa5'*6,'physical_fire':inputs[12]<128,'sampled_fire':b[0x0a]==1,'room':b[4:6]==bytes((i,i))}
  if k in ('restart','death'):checks.update(pose=list(b[:3])==s0,latch=b[0x2e]==1,timer=b[0x2d]==0,disarmed=b[0x31]==0,death=b[0x2b]==0,win=b[7]==0)
  elif k=='contact':checks.update(death=b[0x2b]==36,latch=b[0x2e]==1,timer=b[0x2d]==0,disarmed=b[0x31]==0,win=b[7]==0)
  else:checks.update(pose=list(b[:3])==s,timer=b[0x2d]==t-1,latch=b[0x2e]==(1 if k=='expiry' else 3),armed=b[0x31]==(0 if k=='expiry' else c['armed']),no_move=b[8]==0 and b[7]==0)
  rr=[b.hex()]
  if k=='expiry':
   x1,_=sample(['frame #1'],f'{idx:03}_1');x2,_=sample(release+['frame #1'],f'{idx:03}_2');x3,_=sample(['joy0'+direction+' 0','frame #1'],f'{idx:03}_3');checks.update(no_queued=list(x1[:3])==s and x1[8]==0 and x1[0x31]==0,neutral_rearm=list(x2[:3])==s and x2[8]==0 and x2[0x31]==1 and x2[0x0a]==0,fresh_input=x3[8]==1 and x3[0]==edge['to'][0]);rr += [x1.hex(),x2.hex(),x3.hex()]
  res.append({'index':idx,**{k:c[k] for k in ('timer','armed','prev','action','kind')},'checks':checks,'pass':all(checks.values()),'ram':rr});(D/'results.json').write_text(json.dumps({'rom_sha256':sha,'cases':res},indent=2));print(room,idx,c['action'],k,all(checks.values()),[k for k,v in checks.items() if not v],flush=True)
finally:p.terminate();p.wait(timeout=10);log.close()
