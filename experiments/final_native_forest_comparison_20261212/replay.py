from pathlib import Path
import hashlib,os,subprocess as sp,time,signal,sys,json
R=Path(__file__).resolve().parent;tag=sys.argv[1];display=sys.argv[2];K=R/'kit/kit';source=next((R/'old_evidence/capture/control_gopher').glob('recording_*'));rec=source.read_text().splitlines();events=rec[5:];rom=R/'builds'/tag/'r3.bin';d=R/'replays'/tag;d.mkdir(parents=True,exist_ok=True);p=d/'replay.txt';p.write_text('\n'.join(rec[:2]+[str(rom),hashlib.sha1(rom.read_bytes()).hexdigest(),'NTSC']+events)+'\n');(d/'home').mkdir(exist_ok=True);(d/'config/gopher2600').mkdir(parents=True,exist_ok=True);(d/'config/gopher2600/preferences').write_text((R/'base/capture/prefs_input.txt').read_text());env={**os.environ,'HOME':str(d/'home'),'XDG_CONFIG_HOME':str(d/'config'),'SDL_AUDIODRIVER':'dummy','SDL_VIDEODRIVER':'x11','DISPLAY':display,'LD_LIBRARY_PATH':str(K/'lib'),'LD_PRELOAD':str(R/'runs'/tag/'capture/sdlhost.so'),'PATH':str(K/'bin')+':'+os.environ['PATH']};f=d/'gopher.log';args=[str(K/'bin/gopher2600'),'RUN','-mapping','F6','-tv','NTSC','-left','STICK','-playbackIgnoreDigest='+('false' if tag=='A' else 'true'),'-video','-wav',str(p)];print(tag,hashlib.sha256(rom.read_bytes()).hexdigest(),len(events),flush=True)
with f.open('w') as log:
 q=sp.Popen(args,cwd=d,stdout=log,stderr=sp.STDOUT,env=env)
 try:
  for _ in range(80):
   if q.poll() is not None:break
   try:w=sp.check_output(['xdotool','search','--onlyvisible','--pid',str(q.pid)],env=env,stderr=sp.DEVNULL,timeout=3).decode().split()[-1];break
   except:time.sleep(.2)
  if q.poll() is None:
   sp.run(['xdotool','windowfocus',w],env=env);sp.run(['xdotool','mousemove','400','300','click','1'],env=env)
  q.wait(timeout=550)
 except sp.TimeoutExpired:q.send_signal(signal.SIGINT);q.wait(timeout=45);raise
print('exit',q.returncode,flush=True);assert q.returncode==0
