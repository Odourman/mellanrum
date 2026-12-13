"""Generate one natural controller schedule, identical across three native ROMs.
Gopher playback digests are intentionally unchecked (new visual ROMs). Actual TIA PCM is Gopher's WAV.
"""
from pathlib import Path
import os,hashlib,json,sys,subprocess as sp
R=Path(__file__).resolve().parent;K=R.parent/'kit/kit';O=R.parent/'oracle/results';W=json.loads((O/'witnesses.json').read_text());Q=json.loads((O/'oracle_states.json').read_text());C=json.loads((R/'variants/polish/password_table.json').read_text());print('password file shape',type(C),flush=True)
if isinstance(C,dict):C=C['codes']
# Use a natural death in 01, physical reset, password entry to 13, actual event, then ordinary FIRE cues at both indices.
# 0..15 wait after power-on; events at frame boundary; six-frame separation for menu operations.
E=[];F=20
def input(k,at=None,hold=2,settle=4):
 global F
 if at is not None:F=at
 E.append(('Left',k,'true',F,1,0));E.append(('Left',k,'false',F+hold,1,0));F+=hold+settle
# code password from exact table, index11 corresponds room13 (slot12)
input('Fire');input('Fire');input('Down',hold=2,settle=60)
# reset switch (panel event names from actual Gopher recording or Gopher docs); avoid unsupported reset by reboot via power-on separate replay.
# Natural room01 death then FIRE restarts room; for password selection use separate replay starting from title.
E_death=E[:];E=[];F=20
input('Fire');input('Down');input('Fire')
code=str(C[11]['code']);assert len(code)==4
for i,d in enumerate(map(int,code)):
 for _ in range(min(d,10-d)):input('Up' if d<=5 else 'Down')
 if i<3:input('Right')
input('Fire',settle=8)
w=next(x for x in W['events'] if x['room']=='13');s=next(x['state'] for x in W['initial'] if x['room']=='13');Q={tuple(x['state']):x for x in Q['13']};ks={'E':'Right','S':'Down','W':'Left','N':'Up'}
for a in w['prefix']:
 e=Q[tuple(s)]['edges']['ESWN'.index(a)];assert e['kind']=='safe';input(ks[a],hold=2,settle=e['safe_settle_frames']+3);s=e['to']
assert s==w['pose'];event_end=F+50
# Natural FIRE restarts generate even-ID CueF. Align to pages 12..15 and 28..31, modulo 3200.
cue1=650
while cue1<event_end+15:cue1+=3200
cue2=1450+(cue1-650)
input('Fire',at=cue1);input('Fire',at=cue2);end=cue2+45
schedule={'room':'13','code':code,'event_prefix':w['prefix'],'event_end_estimate':event_end,'cue1_frame':cue1,'cue2_frame':cue2,'end':end,'events':E}
(R/'audio_schedule_XI.json').write_text(json.dumps(schedule,indent=2));print({k:v for k,v in schedule.items() if k!='events'},flush=True)
for name in sys.argv[1:]:
 B=R/'variants'/name;rom=B/'r3.bin';D=R/'audio'/name;D.mkdir(parents=True,exist_ok=True);h=D/'home';h.mkdir(exist_ok=True);config=D/'config/gopher2600';config.mkdir(parents=True,exist_ok=True);(config/'preferences').write_text((R/'variants/polish/route/prefs_input.txt').read_text().replace('/mnt/data/g1/work/r3.bin',str(rom)).replace('128, 90, 820, 614','128, 90, 320, 240'))
 rec=D/'input.replay';header=['gopher2600playback','1.2',str(rom),hashlib.sha1(rom.read_bytes()).hexdigest(),'NTSC'];lines=header+[', '.join(map(str,(*e,'0'*40))) for e in E]+[f'Panel, PanelPowerOff, , {end}, 1, 0, '+('0'*40)];rec.write_text('\n'.join(lines)+'\n');env={**os.environ,'HOME':str(h),'XDG_CONFIG_HOME':str(config.parent),'XDG_DATA_HOME':str(D/'data'),'SDL_AUDIODRIVER':'dummy','SDL_VIDEODRIVER':'x11','LD_LIBRARY_PATH':str(K/'lib'),'LD_PRELOAD':str(R/'variants/polish/route/sdlhost.so'),'GOMAXPROCS':'2'}
 args=[str(K/'bin/gopher2600'),'RUN','-fpscap=false','-mapping','F6','-tv','NTSC','-left','STICK','-wav','-playbackIgnoreDigest'];
 if name=='polish':args+=['-video']
 args+=[str(rec)]
 with (D/'run.log').open('wb') as f:r=sp.run(args,cwd=D,env=env,stdout=f,stderr=sp.STDOUT,timeout=900)
 print(name,'exit',r.returncode,'files',[(p.name,p.stat().st_size) for p in D.glob('*.wav')],flush=True)
