import sys,collections
from pathlib import Path
R0=Path(__file__).parent.resolve(); room=sys.argv[1];sys.argv=[sys.argv[0],'--rom-dir',str(R0/'Bplus'),'--oracle',str(R0/'prior/ci'),'--gopher',str(R0/'kit/kit/bin/gopher2600'),'--out',str(R0/'active_cues'/room),'--timeout','240']
exec(compile((R0/'qualify.py').read_text().split('\nsuites=[]')[0],str(R0/'qualify.py'),'exec'))
i=midx[room]; m=M[i];e=D['rooms'][i]['intrusion'];w=next((x for x in W['events'] if x['room']==room),None);s=w['pose'] if w else [m['owl'],m['hunter'],m['heading']];
# Actual design age 24 is phase 2/3 depending on room; choose each allowed age from published ROM tables.
rombytes=rom.read_bytes(); a0=S['Presence'+str(i)]-0xf000+4096;lim=rombytes[S['PresenceLimit']-0xf000+4096+i];ages=[next((j for j in range(lim+1) if rombytes[a0+j]&0x60==p*32),0) for p in range(4)]
cmd=step(4)+traces((0,0x15,0x16,0x17,0x18,0x19,0x1a)); cases=[]
for age in sorted(set(ages)):
 for mode in ('normal','cue','death','event','event_cue','event_death'):
  if mode.startswith('event') and not e:continue
  for remain in (2,4):
   d=pose(i,s,1); d.update({0xb9:age,0x8e:1,0xb8:4,0xba:40,0xa5:remain if mode in ('cue','death','event_cue','event_death') else 0,0xbb:1})
   if 'death' in mode:d[0xab]=18
   if mode.startswith('event'):d[0xad]=e['frames'];d[0xae]=3 if e['blocking'] else 1
   cmd+=release()+sample(d)+[f'BREAK PC ${S["WaitTimer"]:04x} & BANK 3','RUN','RIOT TIMER','CPU','RAM','CLEAR BREAKS','STEP FRAME','TV FRAME'];cases.append({'age':age,'mode':mode,'sound':d[0xa5]})
r=run(cmd,'active_cues');au=collections.defaultdict(dict)
for f,y,x,v,k in r['ev']:
 if k.startswith('AUD'):au[f][k]=v
# Each breakpoint is after one overscan, frame trace sampled at VSYNC. The test trace groups actual writes by frame; final sound registers from each case are taken by their ordinal, not by screenshot.
au=[v for f,v in sorted(au.items()) if 'AUDV0' in v];ti=[(int(x,16),int(y,16),z=='true') for x,y,z in re.findall(r'INTIM=0x([\da-f]+) remn=0x([\da-f]+) intv=TIM64T TIMINT=(true|false)',r['raw'])];
rows=[]
for c,b,v,t,ra in zip(cases,r['ram'],au,ti,r['ra']):
 mode=c['mode']; checks={'bass':v.get('AUDV0',0)>0,'guard':b[0x76:0x7c]==guard,'raster':ra==262,'timer':not t[2]};
 if mode in ('cue','event_cue'):checks['cue']=(v.get('AUDC1'),v.get('AUDF1'),v.get('AUDV1'))==(12,23,1 if c['sound']<3 else 2) and b[0x25]==c['sound']-1
 if 'death' in mode:checks['deathcue']=(v.get('AUDC1'),v.get('AUDF1'),v.get('AUDV1'))==(8,12,2) and b[0x25]==c['sound']-1
 rows.append({**c,'audio':v,'timer':t,'ram':b.hex(),'checks':checks,'pass':all(checks.values())})
# Audio frame association is itself checked by exact count; failures retained.
res=save('summary',{'pass':r['exit']==0 and len(cases)==len(r['ram'])==len(au)==len(ti)==len(r['ra']) and all(x['pass'] for x in rows) and set(r['sync'])=={262},'room':room,'counts':[len(cases),len(r['ram']),len(au),len(ti),len(r['ra'])],'cases':rows,'min_timer_ticks':min((x*64+y for x,y,z in ti),default=-1),'raster':dict(collections.Counter(r['sync']))});print(room,res['counts'],[(x['mode'],x['checks'],x['audio']) for x in rows if not x['pass']][:5],flush=True)
