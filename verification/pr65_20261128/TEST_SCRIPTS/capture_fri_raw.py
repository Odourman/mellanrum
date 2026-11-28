from pathlib import Path
import sys,json,hashlib,wave,time
r=Path('/mnt/data/PR65_INDEPENDENT'); dev=r/'developer_original';sys.path.insert(0,str(dev/'TOOLS/SOURCE'));from libretro_stella_capture import Core
name=sys.argv[1];phase=int(sys.argv[2]);roms={'P65':r/'newbuild/clean1/MELLANRUM_16K_NTSC_F6.bin','P62':dev/'REFERENCE/FP2B/build/MELLANRUM_16K_NTSC_F6.bin','P58':dev/'REFERENCE/GH15/build/MELLANRUM_16K_NTSC_F6.bin'}
rom=roms[name];core=dev/'TOOLS/bin/stella_libretro.so';out=r/'newtests'/f'fri_raw_{phase}_{name}';out.mkdir(exist_ok=True)
masks=[int(v,16) for v in (dev/'TOOLS/lab/profiles'/f'fri{phase}_12000.mask').read_text().splitlines()]; assert len(masks)==12000
c=Core(str(core),str(rom),out,len(masks));start=time.monotonic();counts=[];audio=0
for i,m in enumerate(masks):
 c.run({j for j in range(16) if m&(1<<j)},i)
 if i in (0,240,6000,11999):c.snapshot(i)
 counts.append(c.counters['audio_samples']-audio);audio=c.counters['audio_samples']
c.close();wav=(out/'tia_audio.wav').read_bytes();h=hashlib.sha256(wav).hexdigest()
with wave.open(str(out/'tia_audio.wav')) as w:frames=w.getnframes();ch=w.getnchannels();rate=w.getframerate()
result={'ROM':name,'ROM_SHA256':hashlib.sha256(rom.read_bytes()).hexdigest(),'core_SHA256':hashlib.sha256(core.read_bytes()).hexdigest(),'phase':phase,'callbacks':len(masks),'audio_frames':frames,'channels':ch,'rate':rate,'WAV_SHA256':h,'audio_callback_samplecounts_sha256':hashlib.sha256(bytes().join(x.to_bytes(4,'little') for x in counts)).hexdigest(),'seconds':round(time.monotonic()-start,2)}
(out/'result.json').write_text(json.dumps(result,indent=2));print(result,flush=True)