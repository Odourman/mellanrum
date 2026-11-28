#!/usr/bin/env python3
"""Independent actual Stella cold campaign, source-guided input only, no POKE and no other ROM's savestates."""
import sys,pathlib,json,hashlib,zlib,argparse
ROOT=pathlib.Path('/mnt/data/PR62_VERIFY');sys.path.insert(0,str(ROOT/'developer/SOURCE'))
from libretro_stella_capture import Core,mapping_for
p=argparse.ArgumentParser();p.add_argument('--rom',required=True);p.add_argument('--sym',required=True);p.add_argument('--out',required=True);p.add_argument('--route',required=True);a=p.parse_args()
out=pathlib.Path(a.out);out.mkdir(parents=True,exist_ok=True)
rom=pathlib.Path(a.rom);sha=hashlib.sha256(rom.read_bytes()).hexdigest();assert sha=='4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace'
S={s[0]:int(s[1],16)-128 for ln in pathlib.Path(a.sym).read_text().splitlines() if len(s:=ln.split())>=2 and all(c in '0123456789abcdefABCDEF' for c in s[1])};route=json.load(open(a.route));assert route['rom_sha256']==sha
c=Core(str(ROOT/'developer/SOURCE/base/work/tools/stella_libretro.so'),str(rom),out,0);mapping=mapping_for(c.desc)
frame=0;data=[];first=[];wins=[];title_after=False;snap=[];last_room=None;mode_prev=None
for e in route['events']:
 for f in range(e['start'],e['end']):
  if f!=frame:raise ValueError((f,frame))
  frame+=1;c.run({mapping[k] for k in e['buttons']},f)
  m=c.memory();mode=m[S['mode']];room=m[S['room']];fsha=hashlib.sha256(c.pixels).hexdigest() if c.pixels else None
  data.append([f,mode,room,fsha,m[S['owlX']],m[S['owlY']],m[S['cursorX']],m[S['cursorY']]])
  if mode==1 and room!=last_room and 0<=room<15:
   first.append([f,room]);snap.append([f,c.snapshot(f)]);last_room=room
  if mode==2 and (mode_prev!=2 or (wins and room!=wins[-1][1])):
   wins.append([f,room]);snap.append([f,c.snapshot(f)])
  if mode==0 and f>15000:title_after=True
  mode_prev=mode
c.close()
raw=json.dumps({'rom_sha':sha,'core':c.info,'route_sha256':hashlib.sha256(pathlib.Path(a.route).read_bytes()).hexdigest(),'rows':data,'starts':first,'wins':wins,'title_after':title_after,'screenshots':snap},separators=(',',':')).encode()
(out/'trace.json.zlib').write_bytes(zlib.compress(raw,6))
res={'rom_sha':sha,'frames':frame,'video_callbacks':c.counters['video'],'input_polls':c.counters['input_polls'],'rooms_won':len(set(w[1] for w in wins)),'unique_wins':sorted(set(w[1] for w in wins)),'title_after':title_after,'trace_sha256':hashlib.sha256((out/'trace.json.zlib').read_bytes()).hexdigest()}
(out/'result.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res),flush=True)