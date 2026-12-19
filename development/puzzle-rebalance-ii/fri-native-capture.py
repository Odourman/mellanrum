"""Actual Stella NTSC BGRA/stereo PCM and visible RAM, no instrumentation of ROM."""
import sys, pathlib, hashlib, json, gzip, wave, os
P=pathlib.Path
frontend,core_path,bin_path,tape_path,out_path=sys.argv[1:];dest=P(out_path)
dest.mkdir(exist_ok=True,parents=True)
text=P(frontend).read_text().split('pcm=wave.open',1)[0].replace('out=pathlib.Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)','out=None')
sys.argv=['replay',core_path,bin_path,'unused','1','unused'];exec(text)
core.retro_get_memory_data.restype=C.c_void_p
core.retro_health_scanlines.restype=C.c_uint
ram=core.retro_get_memory_data(2);assert ram
pcm=wave.open(str(dest/'audio.wav'),'wb');pcm.setnchannels(2);pcm.setsampwidth(2);pcm.setframerate(31440)
rows=[]
selected=set(int(i) for i in os.environ.get("FRI_TRACE","").split())
core.health_start.argtypes=[C.c_char_p];core.health_finish.argtypes=[C.c_char_p];core.health_frame.argtypes=[C.c_uint]
with gzip.open(dest/'frames.bgra.gz','wb',compresslevel=1) as g:
 for i,u in enumerate(P(tape_path).read_bytes()):
  keys={key:1 for bit,key in enumerate((0,10,2,3,4,5,6,7)) if u>>bit&1}
  if i in selected:
   core.health_start(str(dest/f"bus-{i}.bin").encode());core.health_frame(0)
  core.retro_run()
  if i in selected:core.health_finish(b"/dev/null")
  if geometry!=[160,228] or not last:raise ValueError((i,geometry))
  state=C.string_at(ram,128);n=core.retro_health_scanlines()
  rows.append([i,n,state.hex(),u,pcm_samples,hashlib.sha256(last).hexdigest()])
  g.write(last)
pcm.close()
(dest/'frames.json').write_text(json.dumps(rows))
print(hashlib.sha256(P(bin_path).read_bytes()).hexdigest(),len(rows),pcm_samples)
