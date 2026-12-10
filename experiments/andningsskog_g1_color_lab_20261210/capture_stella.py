"""Actual Stella 6.7.1 debugger saveSnap, legal map starts and injected win views.
Run inside live X display; no change to ROM. SaveSnap is emulator output, 320x228.
"""
import os,sys,time,json,subprocess as sp,shutil,hashlib
from pathlib import Path
R=Path(__file__).resolve().parent; T=R/'test'; H=T/'stella_debug_home'; O=T/'snapshots';O.mkdir(exist_ok=True)
M=json.loads((R/'work/locked_maps.json').read_text()); W=sys.argv[1]; start=int(sys.argv[2]);stop=int(sys.argv[3]); mode=sys.argv[4]
for i in range(start,stop):
 m=M[i];won=int(mode=='win'); owl=m['stone'] if won else m['owl'];state={0x80:owl,0x81:m['hunter'],0x82:m['heading'],0x83:m['stone'],0x84:i,0x85:int(m['id'][:2])-1,0x87:won,0x88:0,0x89:0,0x8b:0xf0,0x93:i*6,0x97:owl,0x98:m['hunter'],0x99:m['heading'],0xa6:0,0xa7:90 if won else 0,0xac:m['L']+20}
 # legal static starts; win snapshot is an injected display state, not a witnessed solution.
 script=O/(m['id']+'_'+mode+'.script');script.write_text('\n'.join(f'ram #{k} #{v}' for k,v in state.items())+'\nframe #3\nsaveSnap\n'); before=set(H.glob('*.png'))
 sp.run(['xdotool','windowfocus',W],check=True);sp.run(['xdotool','type','--delay','1','exec '+str(script)],check=True);sp.run(['xdotool','key','Return'],check=True)
 for _ in range(60):
  fresh=set(H.glob('*.png'))-before
  if len(fresh)==1:break
  time.sleep(.05)
 else:raise RuntimeError(('snapshot not found',m['id'],mode))
 p=fresh.pop();time.sleep(.07);dst=O/(m['id']+'_'+mode+'.png');shutil.move(p,dst); print(m['id'],mode,hashlib.sha256(dst.read_bytes()).hexdigest(),flush=True)
