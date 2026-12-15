#!/usr/bin/env python3
"""Native Gopher directed event matrix; no emulated CPU model. Explicit injection of legal settled poses + timer and mode, then actual TIA traces and top-prep checkpoint."""
from pathlib import Path
import json, hashlib, subprocess, re, os, sys, collections
R=Path(__file__).resolve().parent; variant=sys.argv[1]; room=sys.argv[2]; P=R/variant; O=R/'event_native'/variant/room; O.mkdir(parents=True,exist_ok=True)
D=json.loads((R/'reference/design/design.json').read_text()); W=json.loads((R/'reference/ci/results/witnesses.json').read_text()); M=json.loads((R/'Bplus_v4/locked_maps.json').read_text()); S={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(P/'r3.sym').read_text(),re.M)}; E=D['events'][room]; i=E['map']; w=next(w for w in W['events'] if w['room']==room); eframes=E['duration'];
# Full legal persistent pose, explicit guards; start at a frame boundary. Only renderer reads tested; injected states not claims of reachability.
def state(t,slot,mode='event',pose=None):
 s=w['pose'] if pose is None else pose; d={x:0 for x in range(0x80,0xbd)}; d.update({0x80:s[0],0x81:s[1],0x82:s[2],0x83:M[i]['stone'],0x84:i,0x85:i,0x8b:240,0x8e:slot*2,0x93:i*6,0x97:s[0],0x98:s[1],0x99:s[2],0xad:t,0x8f:t,0x94:[0xb2,0x72,0xa2][i//5],0xae:(3 if E['lock'] and t else 1),0xb1:0 if E['lock'] else 1,0xb8:4,0xba:40,**{x:0xa5 for x in range(0xf6,0xfc)}})
 if mode=='tail':d[0xae]=5
 if mode=='contact':d[0xac]=3
 if mode=='death':d[0xab]=18
 if mode=='won':d[0x87]=1
 return d
cases=[]
for t in range(eframes+1):cases.append(dict(timer=t,slot=t%8,mode='event'))
# all slots at all transition/peak points; all three protection paths.
peak=E['interior_timer']; special={0,1,6,7,eframes}
if i>=12:special.update([peak[0]-1,peak[0],peak[1],peak[1]+1])
for t in sorted(x for x in special if x<=eframes):
 for slot in range(8):cases.append(dict(timer=t,slot=slot,mode='event'))
for mode in ('contact','death','won'):
 for slot in range(8):cases.append(dict(timer=max(1,peak[1],eframes//2),slot=slot,mode=mode))
if E['tail']:
 for t in range(1,E['tail']+1):cases.append(dict(timer=t,slot=t%8,mode='tail'))
cases=list({(c['timer'],c['slot'],c['mode']):c for c in cases}.values()); cmds=['STEP FRAME']*4+['STICK LEFT NOUP','STICK LEFT NODOWN','STICK LEFT NOLEFT','STICK LEFT NORIGHT']+[f'TRACE STRICT ${x:02x}' for x in (0,0x15,0x16,0x17,0x18,0x19,0x1a)]+['ONTRACE TV']
for c in cases:
 cmds += [f'POKE ${k:02x} ${v:02x}' for k,v in state(c['timer'],c['slot'],c['mode']).items()]
 cmds += [f'BREAK PC ${S["TopPrepWait"]:04x} & BANK 3','RUN','RIOT TIMER','CPU','RAM','CLEAR BREAKS','STEP FRAME','TV FRAME']
script=O/'test.script';script.write_text('\n'.join(cmds+['QUIT'])+'\n');(O/'cases.json').write_text(json.dumps(cases,indent=2)); home=O/'home';home.mkdir(exist_ok=True)
env={**os.environ,'HOME':str(home),'XDG_CONFIG_HOME':str(home/'config'),'XDG_DATA_HOME':str(home/'data'),'GOMAXPROCS':'1'}
with (O/'run.log').open('wb') as f: r=subprocess.run([str(R/'kit/kit/bin/gopher2600'),'DEBUG','-fpscap=false','-term','plain','-mapping','F6','-tv','NTSC',str(P/'r3.bin')],input=f'SCRIPT {script}\n'.encode(),stdout=f,stderr=subprocess.STDOUT,env=env,timeout=240)
z=(O/'run.log').read_text(errors='replace');rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);ram=[bytes.fromhex(' '.join(rr[j:j+8])) for j in range(0,len(rr),8)];ti=[(int(x,16),int(y,16),c=='true') for x,y,c in re.findall(r'INTIM=0x([\da-f]+) remn=0x([\da-f]+) intv=TIM64T TIMINT=(true|false)',z)];ra=list(map(int,re.findall(r'total: (\d+)',z)));ev=[(int(f),int(y),int(x),int(v,16),n) for f,y,x,v,n in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z)];sync=[y+1 for f,y,x,v,n in ev if n=='VSYNC' and v==0];au=collections.defaultdict(dict)
for f,y,x,v,n in ev:
 if n.startswith('AUD'):au[f][n]=v
assert r.returncode==0 and len(cases)==len(ram)==len(ti)==len(ra),(r.returncode,len(cases),len(ram),len(ti),len(ra))
# top-prep state is sampled on actual native CPU, check observed timer and flags, not inferred post frame.
rows=[]
for c,b,t,n in zip(cases,ram,ti,ra):
 obs=b[0x2d]; flags=b[0x2e]; protected=bool(b[0x2b] or b[0x2c] or b[7]); exp=E['border_original'] if obs else [255]*4; idx=i*6
 if variant!='C' and obs and not protected:
  if flags&2 and obs<=6:exp=[255]*4
  else:
   exp=E['border_proposed'];lo,hi=peak
   if flags&2 and i>=12 and lo<=obs<=hi:idx=E['compact_pfindex']
 chk={'mask':list(b[0x3f:0x43])==exp,'index':b[0x1f]==idx,'raster':n==262,'timer':not t[2],'guard':b[0x76:0x7c]==b'\xa5'*6}; rows.append({**c,'actual_timer':obs,'actual_flags':flags,'actual_frame':b[0xe],'protected':protected,'expected_border':exp,'expected_index':idx,'actual_index':b[0x1f],'actual_border':list(b[0x3f:0x43]),'timer_ticks':t[0]*64+t[1],'checks':chk,'ram':b.hex()})
res={'rom_sha256':hashlib.sha256((P/'r3.bin').read_bytes()).hexdigest(),'exit':r.returncode,'cases':rows,'raster_samples':dict(collections.Counter(sync)),'audio_frames':sorted(au.items()),'pass':all(all(x['checks'].values()) for x in rows) and set(sync)=={262}}
(O/'results.json').write_text(json.dumps(res,indent=2)); print(variant,room,len(rows),res['pass'], 'min timer',min(c['timer_ticks'] for c in rows), 'failures',[(c['timer'],c['slot'],c['mode'],c['actual_timer'],c['checks']) for c in rows if not all(c['checks'].values())][:10],flush=True)
