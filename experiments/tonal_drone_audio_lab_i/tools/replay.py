from pathlib import Path
import sys,hashlib,json,csv,subprocess,wave
R=Path(__file__).parent
sys.path.insert(0,str(R/'ref/test_tools'))
from libretro_stella_capture import Core,mapping_for
v,profile=sys.argv[1:3]; video='video' in sys.argv; o=R/v/profile;o.mkdir(parents=True,exist_ok=True)
b=R/v/('build' if v=='ref' else 'build1')/'MELLANRUM_16K_NTSC_F6.bin'
if profile in ('main','recovery','alternate'):
 e=json.load(open(R/'old/FRI12'/profile/'controller_frame_events.json'))['events']; n=e[-1]['end']; masks=[[] for _ in range(n)]
 for z in e:masks[z['start']:z['end']]=[z['buttons']]*(z['end']-z['start'])
elif profile=='base': n=11460;masks=[[]]*n
elif profile=='stone':
 n=720;masks=[[] for _ in range(n)];masks[2]=['Fire'];masks[390]=['Fire']
 for f in (190,194,198): masks[f]=['Right']
elif profile.startswith('fri'):
 n=1200; shift=int(profile[-1]);masks=[[] for _ in range(n)];masks[0]=['Left Difficulty A'];masks[2+shift]=['Fire']
 for f in range(50,n):
  if f%90<12:masks[f]=[['Up','Down','Left','Right'][f//90%4]]
  elif f%90==40:masks[f]=['Fire']
else:raise Exception(profile)
c=Core(str(R/'TOOLS/bin/stella_libretro.so'),str(b),o,n); mp=mapping_for(c.desc);print(v,profile,c.info,mp,flush=True)
keys=['mode','room','act','renderDir','owlX','owlY','owlDir','stoneX','stoneY','exitX','exitY','polarity','phase','phaseAge','beat','beatFrames','introFrames','waitFrames','codaLo','codaHi','cursorX','cursorY','moveDir','moveWait','prevFire','prevSelect','pending','usedFire','ackFrames','ackType','slot0Key','slot0Due','slot1Key','presence','presenceEnd','intercepted','soundStep','shadowOn','fireX','fireY']
sy={x.split()[0]:int(x.split()[1],16) for x in (R/'ref/build/bank3.sym').read_text().splitlines() if len(x.split())>=2 and all(z in '0123456789abcdefABCDEF' for z in x.split()[1])}
p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','bgra','-video_size','160x228','-framerate','30','-i','pipe:0','-vf','scale=640:456:flags=neighbor','-c:v','libx264','-threads','1','-preset','ultrafast','-crf','20','-pix_fmt','yuv420p','-an',str(o/'video_only.mp4')],stdin=subprocess.PIPE) if video else None
wins=set();presence=[];hold=0;last=0;release=None;won=None
with (o/'frames.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['f','input','fb_sha256',*keys,'stack_F6','stack_F7'])
 for i,buttons in enumerate(masks):
  c.run({mp[x] for x in buttons if x in mp},i);ram=c.memory();m={k:ram[sy[k]-128] for k in keys}; mode=m['mode'];room=m['room']
  if mode==2:wins.add(room)
  if m['presence']!=last:presence.append([i,room,last,m['presence']]);last=m['presence']
  if mode==1 and m['polarity']==0 and (m['owlX'],m['owlY'])==(m['stoneX'],m['stoneY']):hold+=1
  if profile=='stone' and mode==1 and m['polarity']==1 and release is None:release=i
  if profile=='stone' and mode==2 and room==0 and won is None:won=i
  w.writerow([i,'+'.join(buttons),hashlib.sha256(c.pixels or b'').hexdigest(),*[m[k] for k in keys],ram[118],ram[119]])
  if p and i%2==0:
   assert (c.width,c.height,c.pixfmt)==(160,228,1),(c.width,c.height,c.pixfmt)
   p.stdin.write(c.pixels if c.pitch==640 else b''.join(c.pixels[y*c.pitch:y*c.pitch+640] for y in range(228)))
  if i%3000==0:print(v,profile,i,room,mode,len(wins),flush=True)
  if i in (0,100,320,394,450,700,4000,8000,10000):c.snapshot(i)
c.close()
if p:
 p.stdin.close();assert p.wait()==0
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(o/'video_only.mp4'),'-i',str(o/'tia_audio.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',str(o/'gameplay.mp4')],check=True)
 (o/'video_only.mp4').unlink()
with wave.open(str(o/'tia_audio.wav')) as q: audio={'sampleframes':q.getnframes(),'rate':q.getframerate(),'seconds':q.getnframes()/q.getframerate()}
r={'variant':v,'profile':profile,'core':c.info,'frames':n,'wins':sorted(wins),'final_mode':mode,'presence_transitions':presence,'hold_callbacks':hold,'release':release,'win':won,'audio':audio,'counters':c.counters};(o/'result.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
