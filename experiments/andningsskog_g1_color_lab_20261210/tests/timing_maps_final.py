"""Injected legal map starts, sampled actual raster and guard checks. Not full WCET."""
from gopher_harness import *
import sys
win=int(len(sys.argv)>1 and sys.argv[1]=='win')
cmds=['STEP FRAME']*4
for i,m in enumerate(M):
 state={0x80:m['stone'] if win else m['owl'],0x81:m['hunter'],0x82:m['heading'],0x83:m['stone'],0x84:i,0x85:int(m['id'][:2])-1,0x87:win,0xa7:90 if win else 0,0x88:0,0x89:0,0x8b:0xf0,0x93:i*6,0x97:m['stone'] if win else m['owl'],0x98:m['hunter'],0x99:m['heading'],0xa6:0,0xac:m['L']+20}
 # Warm active kernel before writing guard bytes outside both sprite prep and terrain pointers.
 cmds+=poke(state)+['STEP FRAME']*2+poke({j:0xa5 for j in range(0xe1,0xfe)})+['STEP FRAME','TV FRAME']*3+['RAM']
s=go(cmds,'capacity_final_win' if win else 'capacity_final_normal');raster=[int(x) for x in re.findall(r'total: (\d+)',s)];rows=re.findall(r'^000000[0-7][0]  (.*?)  \|',s,re.M);assert len(rows)==8*23,len(rows);rams=[bytes.fromhex(' '.join(rows[i:i+8])) for i in range(0,len(rows),8)];errors=[l for l in s.splitlines() if l.startswith('*')];states=sum(a[:3]==bytes([m['stone'] if win else m['owl'],m['hunter'],m['heading']]) for a,m in zip(rams,M));guards=sum(a[0x61:0x7e]==bytes([0xa5])*29 for a in rams);res={'rom_sha256':hashlib.sha256((R/'r3.bin').read_bytes()).hexdigest(),'maps':23,'raster_samples':len(raster),'raster_values':dict(collections.Counter(raster)),'guard_bytes':29,'guard_samples':guards,'unchanged_states':states,'errors':errors,'scope':'native Gopher injected map starts, three sampled rasters per map, guard $e1-$fd'};print(json.dumps(res,indent=2));(R/('map_timing_win.json' if win else 'map_timing_normal.json')).write_text(json.dumps(res,indent=2));assert len(raster)==69 and set(raster)=={262} and guards==states==23 and not errors
