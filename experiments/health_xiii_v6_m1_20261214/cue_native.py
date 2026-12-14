#!/usr/bin/env python3
"""Native sound arbitration and mode transition checks: before audio / after native audio at bank0 gateway. No synthetic sound."""
from pathlib import Path
import hashlib,subprocess,re,json,os,collections,sys
R=Path(__file__).parent; V=sys.argv[1]; P=R/V; O=R/'cue_native'/V.replace('/','_');O.mkdir(exist_ok=True,parents=True);M=json.load(open(P/'locked_maps.json'));S={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(P/'r3.sym').read_text(),re.M)};rom=P/'r3.bin';B=rom.read_bytes();base=V=='base/lab';design=json.load(open(R/'design/data/presence.json'));score=json.load(open(R/'design/data/score.json'))
def rd(k,i):return B[(S[k]&4095)+i]
def release():return ['STICK LEFT NO'+x for x in ('UP','DOWN','LEFT','RIGHT')]+['PANEL RELEASE RESET']
def pose(i,mode=0,age=17,ef=0,flags=1,sound=0,sfx=0,death=0,page=0,rem=50):
 m=M[i];d={x:0 for x in range(0x80,0xbd)};d.update({0x80:m['owl'],0x81:m['hunter'],0x82:m['heading'],0x83:m['stone'],0x84:i,0x85:i,0x8b:240,0x8e:1,0x93:i*6,0x94:design['background_registers'][i//5][0],0x97:m['owl'],0x98:m['hunter'],0x99:m['heading'],0xa5:sound,0xa6:mode,0xab:death,0xad:ef,0xae:flags,0xb1:1,0xb8:page,0xb9:age,0xba:rem,0xbb:sfx,**{x:0xa5 for x in range(0xf6,0xfc)}});return d
cases=[]
# Title/menu baseline cold and cue-bearing, across multiple score clock positions.
for mode in [1,3,4,6,7]:
 for page,rem,sound,sfx in [(0,50,0,0),(7,49,4,6),(15,25,2,7),(63,1,1,2)]:cases.append({'name':f'mode{mode}_{page}_{rem}','d':pose(0,mode=mode,age=0,page=page,rem=rem,sound=sound,sfx=sfx),'kind':'mode'})
# 8 old effects, all legal remaining timers with normal cue absence, one or two competing cues and death.
if not base:
 for i,dur in enumerate(design['legacy_short_events_frames']):
  if not dur:continue
  for t in range(1,dur+1):
   for cue,sfx,death in [(0,0,0),(4,6,0),(4,11,0),(4,6,18)]:
    cases.append({'name':f'r{i+1}_t{t}_s{cue}_{sfx}_d{death}','d':pose(i,ef=t,flags=3 if i>=10 else 1,sound=cue,sfx=sfx,death=death,page=3,rem=3),'kind':'event'})
cmd=['STEP FRAME']*4+release()+[f'TRACE STRICT ${x:02x}' for x in range(0x15,0x1b)]+['ONTRACE TV'];
for c in cases:
 cmd+=release()+[f'POKE ${k:02x} ${v:02x}' for k,v in c['d'].items()]+[f'BREAK PC ${S["MusicFrame"]:04x} & BANK 0','RUN','RAM','CPU','CLEAR BREAKS',f'BREAK PC ${S["MusicReturn"]:04x} & BANK 0','RUN','RAM','CPU','CLEAR BREAKS','STEP FRAME','TV FRAME']
f=O/'test.script';f.write_text('\n'.join(cmd+['QUIT'])+'\n');h=O/'home';h.mkdir(exist_ok=True);env={**os.environ,'HOME':str(h),'XDG_CONFIG_HOME':str(h/'config'),'XDG_DATA_HOME':str(h/'data'),'GOMAXPROCS':'1'}
with (O/'run.log').open('wb') as log:r=subprocess.run([str(R/'kit/kit/bin/gopher2600'),'DEBUG','-fpscap=false','-term','plain','-mapping','F6','-tv','NTSC',str(rom)],input=f'SCRIPT {f}\n'.encode(),stdout=log,stderr=subprocess.STDOUT,env=env,timeout=240)
z=(O/'run.log').read_text(errors='replace');rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);ram=[bytes.fromhex(' '.join(rr[j:j+8])) for j in range(0,len(rr),8)];ra=list(map(int,re.findall(r'total: (\d+)',z)));ev=[(int(f),int(y),int(x),int(v,16),k) for f,y,x,v,k in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z)];au=collections.defaultdict(dict)
for fr,y,x,v,k in ev:au[fr][k]=v
print('raw',r.returncode,len(cases),len(ram),len(ra),len(au),flush=True)
assert r.returncode==0 and len(ram)==len(cases)*2 and len(ra)==len(cases) and len(au)==len(cases),(r.returncode,len(ram),len(ra),len(au))
rows=[];keys=['AUDC0','AUDF0','AUDV0','AUDC1','AUDF1','AUDV1'];allregs={k:0 for k in keys}
for c,pre,post,vals,n in zip(cases,ram[::2],ram[1::2],au.values(),ra):
 allregs.update(vals);actual=[allregs[k] for k in keys];mode=pre[0x26];i=pre[4];t=pre[0x2d];flag=pre[0x2e];snd=pre[0x25];sf=pre[0x3b];death=pre[0x2b];page=pre[0x38];rem=pre[0x3a] or 50;checks={'raster':n==262,'guard':pre[0x76:0x7c]==post[0x76:0x7c]==b'\xa5'*6};owner='mode';expect=None
 if mode==0 and not base:
  # critical SFX retains exact pre-existing pitch and volume curve, death retains noise profile.
  if snd and death:expect=[8,12,2];owner='death'
  elif snd and sf<11:
   k=page//4;f=rd('CueAltF' if sf&1 else 'CueF',k);cc=rd('CueAltC' if sf&1 else 'CueC',k);expect=[cc,f,2 if snd>=3 else 1];owner='cue'
  elif t and not flag&4:
   idx=B[((rd('EventSoundHi',i)<<8|rd('EventSoundLo',i))&4095)+t-1];vv=rd('ProfileV',idx)
   if vv:expect=[rd('ProfileC',idx),rd('ProfileF',idx),vv];owner='old_event'
   else:owner='melody_or_breath'
  elif snd:
   k=page//4;expect=[rd('CueAltC' if sf&1 else 'CueC',k),rd('CueAltF' if sf&1 else 'CueF',k),2 if snd>=3 else 1];owner='cue'
  else:owner='melody_or_breath'
  checks['CH0_audible']=actual[2]>0
  if expect is not None:checks['critical_or_event_pitch_volume']=actual[3:]==expect
  if owner in ('death','cue'):checks['cue_duration']=post[0x25]==snd-1
 rows.append({'name':c['name'],'mode':mode,'owner':owner,'pre':pre.hex(),'post':post.hex(),'actual':actual,'writes':vals,'expected_CH1':expect,'checks':checks,'pass':all(checks.values())})
res={'rom_sha256':hashlib.sha256(B).hexdigest(),'count':len(rows),'pass':all(x['pass'] for x in rows),'owners':dict(collections.Counter(x['owner'] for x in rows)),'cases':rows};(O/'results.json').write_text(json.dumps(res,indent=2));print(V,res['count'],res['pass'],res['owners'],[(x['name'],x['checks'],x['actual'],x['expected_CH1']) for x in rows if not x['pass']][:10])
