from pathlib import Path
import sys,hashlib,json,subprocess,time
r=Path('/mnt/data/PR65_INDEPENDENT');dev=r/'developer_original';o=r/'newtests/independent_full_video';o.mkdir(exist_ok=True)
sys.path.insert(0,str(dev/'TOOLS/SOURCE'));from libretro_stella_capture import Core
corepath=dev/'TOOLS/bin/stella_libretro.so';rom=r/'newbuild/clean1/MELLANRUM_16K_NTSC_F6.bin';maskpath=dev/'TOOLS/lab/profiles/final_campaign_stock.mask'
rawsha=hashlib.sha256(rom.read_bytes()).hexdigest();assert rawsha=='59d5f48aff316794d10f6c80813c62e5dd1ef45b6bd1ba3ead4cb89f61f0b498'
masks=[int(x,16) for x in maskpath.read_text().splitlines() if x.strip()];assert len(masks)==18714
cmd=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','160x228','-r','60','-i','pipe:0','-vf','scale=640:456:flags=neighbor','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','24','-pix_fmt','yuv420p','-an',str(o/'video_only.mp4')]
c=Core(str(corepath),str(rom),o,len(masks));t=time.monotonic();p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=(o/'ffmpeg_rawvideo.stderr').open('wb'))
shots=[0,34,729,11727,11728,18448,18449,17985,18705,18713];audio_before=0;audio_per=[]
try:
 for f,m in enumerate(masks):
  c.run({i for i in range(16) if m&(1<<i)},f)
  if c.width!=160 or c.height!=228 or c.pixfmt!=1:raise RuntimeError((f,c.width,c.height,c.pixfmt))
  if f in shots:c.snapshot(f)
  p.stdin.write(b''.join(c.pixels[y*c.pitch:y*c.pitch+640] for y in range(228)))
  audio_per.append(c.counters['audio_samples']-audio_before);audio_before=c.counters['audio_samples']
  if (f+1)%3000==0:
   (o/'progress.json').write_text(json.dumps({'frames':f+1,'audio_sampleframes':audio_before,'elapsed':round(time.monotonic()-t,2)}));print('frames',f+1,flush=True)
finally:
 c.close();p.stdin.close();code=p.wait()
if code:raise RuntimeError(('ffmpeg exit',code))
res={'origin':'new_real_stella_8.0pre_independent_capture','rom_sha256':rawsha,'core_sha256':hashlib.sha256(corepath.read_bytes()).hexdigest(),'frames':len(masks),'width':160,'height':228,'audio_sampleframes':audio_before,'audio_rate':31440,'raw_video_sha256':hashlib.sha256((o/'video_only.mp4').read_bytes()).hexdigest(),'tia_audio_sha256':hashlib.sha256((o/'tia_audio.wav').read_bytes()).hexdigest(),'shots':sorted(x.name for x in o.glob('frame*.png')),'elapsed_seconds':round(time.monotonic()-t,2)}
(o/'capture_result.json').write_text(json.dumps(res,indent=2))
cmd2=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-i',str(o/'video_only.mp4'),'-i',str(o/'tia_audio.wav'),'-c:v','copy','-c:a','aac','-b:a','128k','-ar','32000','-movflags','+faststart','-shortest',str(o/'MELLANRUM_PR65_VERIFICATION_REAL_STELLA_PLAYTHROUGH.mp4')]
subprocess.run(cmd2,check=True);print(res,flush=True)