from pathlib import Path
import sys,wave,json
R=Path(__file__).parent;sys.path.insert(0,str(R/'ref/test_tools'));from libretro_stella_capture import Core
O=R/'sfx_diag';n=1441;c=Core(str(R/'TOOLS/bin/stella_libretro.so'),str(O/'SFX_DIAGNOSTIC_F6.bin'),O,n)
rows=[]
for i in range(n):
 c.run(set(),i);m=c.memory();rows.append(dict(callback=i,case=m[0],slot_frame=m[1],samples=c.counters["audio_samples"]))
(O/"capture_offsets.json").write_text(json.dumps(rows))
c.close()
with wave.open(str(O/'tia_audio.wav')) as q: print(c.info,q.getnframes(),q.getframerate(),q.getnframes()/q.getframerate())
