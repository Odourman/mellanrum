#!/usr/bin/env python3
'''Native directed lock controls; compare explicit expectations, then C/closure differential.''' 
import sys
from pathlib import Path
R0=Path(__file__).resolve().parent
variant,room=sys.argv[1:3]; sys.argv=[sys.argv[0],'--rom-dir',str(R0/variant),'--oracle',str(R0/'reference/ci'),'--gopher',str(R0/'kit/kit/bin/gopher2600'),'--out',str(R0/'lock_edges'/variant/room),'--timeout','240']
src=(R0/'qualify.py').read_text().split('\nsuites=[]')[0].replace("'bd80fd767375861167d2e3172ff4041d1f02ea5e59f0fd0d28408b03f38d5280'","'543b459718c8c5f28ae13a8c073ecbfd416e1f44bde3218bee438439f1e14be1'")
exec(compile(src,str(R0/'qualify.py'),'exec'))
i=midx[room];m=M[i];w=next(x for x in W['events'] if x['room']==room);e=D['rooms'][i]['intrusion'];s=w['pose'];duration=e['frames'];s0=[m['owl'],m['hunter'],m['heading']];
assert e['blocking']; legal=next(x for x in next(x for x in Q[room] if x['state']==s)['edges'] if x['kind']=='safe' and not x['win']);direction=keys[legal['direction']]
T=sorted({1,2,6,7,duration-1,duration,*[t for t in (duration//2,) if 1<=t<=duration]})
def release():return ['STICK LEFT NO'+x for x in keys.values()]
cmd=step(4)+traces();cases=[]
# Full cross-product over directed boundary inputs, arm state, and previous FIRE state.
for timer in T:
 for armed in (0,1):
  for prev in (0,1):
   for action in ('neutral','UP','DOWN','LEFT','RIGHT','RESET'):
    d=pose(i,s,3);d.update({0xad:timer,0xb1:armed,0x8a:prev,0xb7:prev,0xaf:1,0x8e:8,0xb9:17});cmd+=release()+['PANEL RELEASE RESET']+sample(d)
    if action=='RESET':cmd+=['PANEL HOLD RESET']
    elif action!='neutral':cmd+=['STICK LEFT '+x for x in action.split('_')]
    cmd+=step(1)+['RAM','TV FRAME']; typ='reset' if action=='RESET' else 'restart' if armed and not prev and 'FIRE' in action else 'expiry' if timer==1 else 'locked';samples=1
    if typ=='expiry':
     # Same control held; then release and rearm; then fresh legal move.
     cmd+=step(1)+['RAM']+release()+step(1)+['RAM','STICK LEFT '+direction]+step(1)+['RAM','STICK LEFT NO'+direction];samples=4
    cases.append(dict(timer=timer,armed=armed,prev=prev,action=action,kind=typ,samples=samples))
# Fatal has priority over lock, including held FIRE and direction.
for timer in (1,6,duration):
 for action in ('LEFT','neutral'):
  for priority in ('contact','death'):
   d=pose(i,s,3);d.update({0xad:timer,0xb1:1,0x8a:0,0xaf:1,0x8e:8,0xac:1 if priority=='contact' else 0,0xab:1 if priority=='death' else 0,0x89:1,0xb9:17});cmd+=release()+['PANEL RELEASE RESET']+sample(d)
   if action!='neutral':cmd+=['STICK LEFT '+action]
   cmd+=step(1)+['RAM','TV FRAME'];cases.append(dict(timer=timer,armed=1,prev=0,action=action,kind=priority,samples=1))
r=run(cmd,'cases');ram=r['ram'];pos=0;rows=[]
for j,c in enumerate(cases):
 n=c['samples'];samples=ram[pos:pos+n];pos+=n
 if len(samples)!=n:break
 b=samples[0];t=c['timer'];k=c['kind'];chk={'guard':all(x[0x76:0x7c]==guard for x in samples),'raster':j<len(r['ra']) and r['ra'][j]==262}
 if k in ('restart','death'):
  chk.update(pose=list(b[:3])==s0,room=b[4:6]==bytes((i,i)),latch=b[0x2e]==1,timer=b[0x2d]==0,disarmed=b[0x31]==0,death=b[0x2b]==0,win=b[7]==0)
 elif k=='reset':chk.update(title=b[0x26]==1,room=b[4:6]==b'\0\0',latch=b[0x2e]==0,timer=b[0x2d]==0,disarmed=b[0x31]==0)
 elif k=='contact':chk.update(death=b[0x2b]==36,latch=b[0x2e]==1,timer=b[0x2d]==0,disarmed=b[0x31]==0,win=b[7]==0)
 else:
  chk.update(pose=list(b[:3])==s,room=b[4:6]==bytes((i,i)),timer=b[0x2d]==t-1,latch=b[0x2e]==(1 if k=='expiry' else 3),armed=b[0x31]==(0 if k=='expiry' else int(c['armed'] or c['action']=='neutral')),no_move=b[8]==0 and b[7]==0)
  if k=='expiry':
   x,y,z=samples[1:];chk.update(no_queued=list(x[:3])==s and x[8]==0,neutral_rearm=list(y[:3])==s and y[8]==0 and y[0x31]==1,fresh_input=z[8]==1 and z[0]==legal['to'][0])
 rows.append({**c,'pass':all(chk.values()),'checks':chk,'ram':[x.hex() for x in samples]})
result=save('summary',{'pass':r['exit']==0 and len(rows)==len(cases) and pos==len(ram) and len(r['ra'])==len(cases) and set(r['sync'])=={262} and all(x['pass'] for x in rows),'room':room,'requested':len(cases),'completed':len(rows),'raster_samples':dict(collections.Counter(r['sync'])),'cases':rows,'fresh_direction':legal['direction'],'exit':r['exit']});print([(x['timer'],x['action'],x['kind'],x['armed'],x['prev'],x['checks']) for x in rows if not x['pass']][:10],flush=True)
