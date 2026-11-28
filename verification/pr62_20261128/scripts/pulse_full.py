"""Independent 18,714 authentic Stella callbacks; same-mode1 same-room full crop metric.
Not based on precomputed developer pixel metrics. Original source-guided controller route only.
"""
import sys,pathlib,hashlib,json
import numpy as np
root=pathlib.Path('/mnt/data/PR62_VERIFY');sys.path.insert(0,str(root/'developer/SOURCE'))
from libretro_stella_capture import Core,mapping_for
v=sys.argv[1];rom={'PR61':root/'developer/SOURCE/POLISH/build/MELLANRUM_16K_NTSC_F6.bin','PR62':root/'BUILD_C/MELLANRUM_16K_NTSC_F6.bin'}[v];sym={'PR61':root/'developer/SOURCE/POLISH/build/bank3.sym','PR62':root/'BUILD_C/bank3.sym'}[v];out=root/'PULSE_FULL'/v;out.mkdir(parents=True,exist_ok=True)
syms={s[0]:int(s[1],16)-128 for ln in sym.read_text().splitlines() if len(s:=ln.split())>1 and all(c in '0123456789abcdefABCDEF' for c in s[1])}
route=json.load(open(root/'developer/SOURCE/FP2B/final_campaign/controller_frame_events.json'))
c=Core(str(root/'developer/SOURCE/base/work/tools/stella_libretro.so'),str(rom),out,0);mp=mapping_for(c.desc);rows=[];previous=None;previous_mode=None;previous_room=None;total=0;counts={'I':0,'II':0,'III':0}
for e in route['events']:
 for f in range(e['start'],e['end']):
  c.run({mp[b] for b in e['buttons']},f);ram=c.memory();mode=ram[syms['mode']];room=ram[syms['room']]
  picture=np.frombuffer(c.pixels,dtype=np.uint8).reshape(228,c.pitch)[:,:640].reshape(228,160,4)[30:190,:,:3].copy()
  delta=int(np.count_nonzero(np.any(picture!=previous,axis=2))) if previous is not None else 0
  eligible=previous is not None and mode==previous_mode==1 and room==previous_room
  large=bool(eligible and delta>10000)
  if large:total+=1;counts['I' if room<5 else 'II' if room<10 else 'III']+=1
  rows.append([f,room,mode,delta,int(large)])
  previous=picture;previous_mode=mode;previous_room=room
c.close();res={'variant':v,'rom_sha256':c.info['rom_sha256'],'frames':len(rows),'valid_same_room_large_gt10000':total,'by_act':counts,'video_callbacks':c.counters['video'],'rows':rows};(out/'result.json').write_text(json.dumps(res,separators=(',',':')));print({k:v for k,v in res.items() if k!='rows'},flush=True)