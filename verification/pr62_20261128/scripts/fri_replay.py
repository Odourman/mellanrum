#!/usr/bin/env python3
"""Independent native Stella/libretro FRI cold process replay. Uses exact original natural input schedule.
Different ROMs and repetitions MUST launch as separate OS processes. No RAM POKE, no savestates.
"""
import argparse,sys,pathlib,json,zlib,hashlib,wave
root=pathlib.Path('/mnt/data/PR62_VERIFY');src=root/'developer/SOURCE';sys.path.insert(0,str(src));from libretro_stella_capture import Core,mapping_for
p=argparse.ArgumentParser();p.add_argument('--rom',required=True);p.add_argument('--sym',required=True);p.add_argument('--out',required=True);p.add_argument('--phase',type=int,required=True);p.add_argument('--frames',type=int,default=12000);p.add_argument('--audio-frames',type=int,default=0);p.add_argument('--savepng',action='store_true');a=p.parse_args()
assert 0<=a.phase<=3
out=pathlib.Path(a.out);out.mkdir(parents=True,exist_ok=True)
rom=pathlib.Path(a.rom);rom_sha=hashlib.sha256(rom.read_bytes()).hexdigest();expected={'4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace','ef23e846b6b5ed9ba120ffbced01670d1bd29cf7b8cb2d0dcce841820bb81bf8','4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5'};assert rom_sha in expected
syms={s[0]:int(s[1],16)-128 for ln in pathlib.Path(a.sym).read_text().splitlines() if len(s:=ln.split())>1 and all(c in '0123456789abcdefABCDEF' for c in s[1])}
fields=['mode','room','owlX','owlY','owlDir','renderDir','polarity','phase','phaseAge','beat','beatFrames','introFrames','cursorX','cursorY','ackType','ackFrames','slot0Key','slot1Key','prevFire','waitFrames','presence']
idx=[syms[k] for k in fields]
c=Core(str(src/'base/work/tools/stella_libretro.so'),str(rom),out,a.audio_frames);mapping=mapping_for(c.desc)
records=[];events=[];prev=None;start=0;snaps=[];audio_counts=[];framecalls=[]
for f in range(a.frames):
 b=set()
 if f<3:b={'Left Difficulty A'}
 elif 30+a.phase<=f<32+a.phase:b={'Fire'}
 elif f>=160:
  if f in (4500,4501,9000,9001):b={'Select'}
  elif (f-160)%101<2:b={'Fire'}
  elif (f-160)%57<5:b={('Up','Left','Down','Right')[(f//57)%4]}
 if b!=prev:
  if prev is not None:events.append([start,f,sorted(prev)])
  prev=b;start=f
 c.run({mapping[k] for k in b},f)
 if a.savepng and f in (36+a.phase,390,391,392,600,1200,3600,6000,a.frames-1):snaps.append([f,c.snapshot(f)])
 if f>=36+a.phase:
  ram=c.memory();records.append([f,[ram[i] for i in idx],hashlib.sha256(c.pixels).hexdigest() if c.pixels else None,ram[:56].hex()])
 if f%60==0:audio_counts.append([f,c.counters['audio_samples']])
 if f%60==0:framecalls.append([f,c.counters['video']])
events.append([start,a.frames,sorted(prev)])
c.close()
raw=json.dumps({'rom_sha':rom_sha,'phase':a.phase,'keys':fields,'rows':records,'inputs':events,'core':c.info,'audio_offsets':audio_counts,'video_calls':framecalls,'screens':snaps},separators=(',',':')).encode()
(out/'trace.json.zlib').write_bytes(zlib.compress(raw,7))
res={'rom_sha':rom_sha,'phase':a.phase,'frames':a.frames,'input_ranges':len(events),'core':c.info,'observed_rows':len(records),'video_callbacks':c.counters['video'],'input_polls':c.counters['input_polls'],'audio_stereo_frames':c.counters['audio_samples'],'trace_sha':hashlib.sha256((out/'trace.json.zlib').read_bytes()).hexdigest()}
if a.audio_frames:
 w=out/'tia_audio.wav';res['wav_bytes']=w.stat().st_size;res['pcm_sha']=hashlib.sha256(wave.open(str(w),'rb').readframes(a.audio_frames*700)).hexdigest()
(out/'summary.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res),flush=True)