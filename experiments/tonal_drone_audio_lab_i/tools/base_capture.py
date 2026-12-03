from pathlib import Path
import sys,json,wave
R=Path(__file__).parent;sys.path.insert(0,str(R/'ref/test_tools'));from libretro_stella_capture import Core
v=sys.argv[1]; b=R/v/'build1/MELLANRUM_16K_NTSC_F6.bin' if v!='pitch' else R/'pitch/pitch_F6.bin';o=R/v/'base' if v!='pitch' else R/'pitch';o.mkdir(parents=True,exist_ok=True);n=11460 if v!='pitch' else 19201
c=Core(str(R/'TOOLS/bin/stella_libretro.so'),str(b),o,n);print(c.info,flush=True)
for i in range(n):
 c.run(set(),i)
 if i%3000==0:print(i,flush=True)
 if v!='pitch':assert c.memory()[0x38]==0
c.close()
with wave.open(str(o/'tia_audio.wav')) as q: z={'sampleframes':q.getnframes(),'rate':q.getframerate(),'seconds':q.getnframes()/q.getframerate(),'core':c.info,'callbacks':n,'counters':c.counters}
(o/'result.json').write_text(json.dumps(z,indent=2));print(z,flush=True)
