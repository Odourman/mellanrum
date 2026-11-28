#!/usr/bin/env python3
"""Independent cold process real native libretro Stella I-01 1300-frame trace.
Exact developer original controller source is used as stimulus, not accepted oracle.
All input callback values are logged; all controller-driven RAM samples are authentic.
"""
import argparse,ctypes as C,hashlib,json,os,pathlib,random,sys,zlib
S=pathlib.Path('/mnt/data/PR62_VERIFY/developer/SOURCE')
sys.path.insert(0,str(S));from libretro_stella_capture import Core,mapping_for,INPUT
p=argparse.ArgumentParser();p.add_argument('--rom',required=True);p.add_argument('--out',required=True);p.add_argument('--seed',type=int,default=2601);p.add_argument('--frames',type=int,default=1300);p.add_argument('--model',action='store_true');p.add_argument('--profile',choices=['random','idle','paced'],default='random');a=p.parse_args()
rom=pathlib.Path(a.rom);out=pathlib.Path(a.out);out.mkdir(exist_ok=True,parents=True)
romsha=hashlib.sha256(rom.read_bytes()).hexdigest();assert romsha in ('4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace','ef23e846b6b5ed9ba120ffbced01670d1bd29cf7b8cb2d0dcce841820bb81bf8')
syms={x.split()[0]:int(x.split()[1],16)-128 for x in pathlib.Path('/mnt/data/PR62_VERIFY/BUILD_C/bank3.sym').read_text().splitlines() if len(x.split())>1 and all(c in '0123456789abcdefABCDEF' for c in x.split()[1])}
if romsha.startswith('ef23'):
 syms={x.split()[0]:int(x.split()[1],16)-128 for x in (S/'POLISH/build/bank3.sym').read_text().splitlines() if len(x.split())>1 and all(c in '0123456789abcdefABCDEF' for c in x.split()[1])}
fields=['mode','room','cursorX','cursorY','prevFire','ackType','ackFrames','introFrames','beatFrames','presence','waitFrames','moveWait']
fields=[f for f in fields if f in syms]
core=Core(str(S/'base/work/tools/stella_libretro.so'),str(rom),out,0);mapping=mapping_for(core.desc)
actual_inputs=[];curr=[]
@INPUT
def callback(port,device,index,id):
 val=int(port==0 and device==1 and index==0 and id in core.pressed)
 actual_inputs.append((port,device,index,id,val))
 return val
core.lib.retro_set_input_state(callback);core.refs.append(callback)
prefix=json.loads((S/'FP2B/final_campaign/controller_frame_events.json').read_text())['events'];start=37
rng=random.Random(a.seed);timeline=[]
for e in prefix:
 for f in range(e['start'],min(e['end'],start)):
  timeline.append(e['buttons'])
 if len(timeline)==start:break
assert len(timeline)==start,len(timeline)
for j in range(a.frames):
 if a.profile=='idle':b=[]
 elif a.profile=='paced':
  k=j%60
  b=['Fire'] if k<8 else ['Right'] if 20<=k<32 else ['Left'] if 38<=k<50 else []
 elif j<65:b=['Fire']
 elif j in (180,181):b=['Select','Fire']
 elif j in (500,501):b=['Reset','Fire']
 else:b=rng.choice([[],[],['Up'],['Left'],['Right'],['Down'],['Fire'],['Up','Right'],['Down','Left','Fire'],['Fire','Right']])
 timeline.append(b)
records=[];input_events=[];input_err=[]
for f,b in enumerate(timeline):
 actual_inputs.clear();core.run({mapping[k] for k in b},f)
 ram=core.memory();row=[ram[syms[k]] for k in fields]
 # Save the complete 128-byte true emulator read-only RAM, the original framebuffer sha and controller callback values
 records.append([f,row,ram.hex(),hashlib.sha256(core.pixels).hexdigest() if core.pixels else None,core.counters['video'],core.counters['input_polls']])
 input_events.append([f,b,list(actual_inputs)])
core.close()
raw=json.dumps({'rom_sha':romsha,'core':core.info,'mapping':mapping,'fields':fields,'frame_records':records,'input_callback_records':input_events,'timeline':timeline},separators=(',',':')).encode()
(out/'trace.json.zlib').write_bytes(zlib.compress(raw,9))
summary={'rom_sha':romsha,'core':core.info,'frames':len(timeline),'end_status':dict(zip(fields,records[-1][1])),'video_callbacks':core.counters['video'],'input_polls':core.counters['input_polls'],'unique_input_callbacks':sorted(set((str(p),str(d),str(idx),str(id)) for f,b,cbs in input_events for p,d,idx,id,v in cbs)), 'trace_sha256':hashlib.sha256((out/'trace.json.zlib').read_bytes()).hexdigest(),'trace_uncompressed_sha256':hashlib.sha256(raw).hexdigest()}
(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary),flush=True)