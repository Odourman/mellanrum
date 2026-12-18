"""Lossless emulator input provenance; video shows real TIA RGB and stereo PCM."""
from pathlib import Path
import ctypes as C,sys,subprocess,wave,hashlib,json
from PIL import Image
front,core_path,bin_path,tape_path,out_path,start,stop=sys.argv[1:]
dest=Path(out_path);dest.mkdir(exist_ok=True,parents=True);start,stop=int(start),int(stop)
text=Path(front).read_text().split('pcm=wave.open',1)[0].replace('out=pathlib.Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)','out=None')
# Discard audio outside requested elapsed frames without changing emulation.
text=text.replace(" pcm.writeframesraw(struct.pack('<hh',l,r));pcm_samples+=1",'\n if keep:pcm.writeframesraw(struct.pack("<hh",l,r))\n pcm_samples+=1').replace(' pcm.writeframesraw(C.string_at(data,n*4));pcm_samples+=n','\n if keep:pcm.writeframesraw(C.string_at(data,n*4))\n pcm_samples+=n')
sys.argv=['replay',core_path,bin_path,'unused','1','unused'];exec(text)
core.retro_get_memory_data.restype=C.c_void_p
core.retro_health_scanlines.restype=C.c_uint
ram=core.retro_get_memory_data(2);assert ram
pcm=wave.open(str(dest/'TIA.wav'),'wb');pcm.setnchannels(2);pcm.setsampwidth(2);pcm.setframerate(31440)
seq=Path(tape_path).read_bytes();end=len(seq) if stop<0 else stop;assert 0<=start<end<=len(seq)
v=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','2','-f','rawvideo','-pix_fmt','bgr0','-s','160x228','-framerate','60','-i','-','-vf','scale=640:456:flags=neighbor,setsar=1','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(dest/'silent.mp4')],stdin=subprocess.PIPE)
snap={};changes=[];lastt=None
for i,u in enumerate(seq[:end]):
 keep=i>=start
 keys={key:1 for bit,key in enumerate((0,10,2,3,4,5,6,7)) if u>>bit&1}
 core.retro_run();assert geometry==[160,228] and last
 raster=core.retro_health_scanlines();assert raster==262 or i==0,(i,raster)
 if keep:
  v.stdin.write(last)
  r=C.string_at(ram,128);state=(r[0x5],r[0x26],r[0x7]) if not dest.name.startswith('free') else (r[0x39],r[0x38],r[0x46]>>2)
  if state!=lastt:
   changes.append([i,*state]);lastt=state
   if state not in snap:
    snap[state]=i
    Image.frombytes('RGB',(160,228),last,'raw','BGRX').save(dest/(f'{i:05d}-'+ '-'.join(map(str,state))+'.png'))
v.stdin.close();assert v.wait()==0;pcm.close()
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(dest/'silent.mp4'),'-i',str(dest/'TIA.wav'),'-c:v','copy','-c:a','aac','-b:a','112k','-af','apad','-shortest','-movflags','+faststart',str(dest/'real.mp4')],check=True)
(dest/'metadata.json').write_text(json.dumps(dict(rom=hashlib.sha256(Path(bin_path).read_bytes()).hexdigest(),input=hashlib.sha256(seq).hexdigest(),from_frame=start,to_frame_exclusive=end,recorded_frames=end-start,observed_states=changes),indent=2))
