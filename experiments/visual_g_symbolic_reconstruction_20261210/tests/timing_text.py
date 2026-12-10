from pathlib import Path
# use actual Gopher debugger harness from timing_r3.py, isolate functions before diagnostic suite
from gopher_harness import *
res={};n=0
# sample legal high score/code combinations and all modes; not natural input. reset after each injected case.
cases=[('title_000',1,0,0,0,0,0,0),('title_255',1,0,0,0,15000,255,255),('win_low',0,1,500,500,0,0,0),('win_high',0,1,1000,15000,15000,255,255),('win_digit_stress',0,1,975,9975,9975,199,255),('result_high',3,0,0,15000,15000,255,255),('result_digit_stress',3,0,0,9975,9975,199,255),('coda',2,1,1000,15000,15000,255,255)]
for name,title0,won0,room0,total0,record0,code,recordcode in cases:
 d={0xa6:title0,0x87:won0,0xa7:0,0x88:0,0x85:14,0xb6:room0&255,0xb7:room0>>8,0xad:total0&255,0xae:total0>>8,0xaf:record0&255,0xb0:record0>>8,0xb1:recordcode,0x86:code,0xb2:code,0xb3:1,0xb4:0xd0,0xb5:2}
 cmds=['STEP FRAME']*4+poke(d)+['STEP FRAME','TV FRAME']*5
 s=go(cmds,'text_'+name);raster=[int(x) for x in re.findall(r'total: (\d+)',s)];res[name]={'raster':raster,'errors':[l for l in s.splitlines() if l.startswith('*')]};n+=sum(x==262 for x in raster);print(name,raster,flush=True)
print(json.dumps({'rom_sha256':hashlib.sha256((R/'r3.bin').read_bytes()).hexdigest(),'cases':res,'samples262':n},indent=2));(R/'text_timing.json').write_text(json.dumps(res,indent=2))
