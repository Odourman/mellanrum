"""Actual Gopher TIA register-write clocks incl WSYNC; sampled each stone column."""
from gopher_harness import *
import sys
out=[]
for i in [14,7,3,9,11]:
 m=M[i];state={0x80:m['owl'],0x81:m['hunter'],0x82:m['heading'],0x83:m['stone'],0x84:i,0x85:int(m['id'][:2])-1,0x87:0,0x88:0,0x89:0,0x8b:0xf0,0x93:i*6,0x97:m['owl'],0x98:m['hunter'],0x99:m['heading'],0xa6:0,0xac:m['L']+20}
 s=go(['STEP FRAME']*4+poke(state)+['STEP FRAME']*2+[f'TRACE STRICT ${v:02x}' for v in (2,8,0xe,0xf,0x1b,0x1c)]+['ONTRACE TV','STEP FRAME','TV FRAME'],f'kernel_beam_{m["id"]}')
 w=[(int(fr),int(sl),int(cl),int(v,16),reg) for fr,sl,cl,v,reg in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([0-9a-f]{2}) to 0x[0-9a-f]+ \((\w+)\)',s)];assert w;origin=next(sl for fr,sl,cl,v,reg in w if reg=='COLUPF');line=origin+(m['stone']//8)*32+2+20;writes=[(cl,reg,v) for fr,sl,cl,v,reg in w if sl==line];ws=[cl for fr,sl,cl,v,reg in w if reg=='WSYNC' and origin<=sl<origin+192];rec={'map':m['id'],'col':m['stone']%8,'origin':origin,'sample_stone_line':line,'writes':writes,'wsync_count_visible':len(ws),'max_wsync_clock_visible':max(ws),'wsync_clocks':dict(collections.Counter(ws)),'raster':[int(x) for x in re.findall(r'total: (\d+)',s)]};out.append(rec);print(json.dumps(rec),flush=True)
(R/'kernel_beam_summary.json').write_text(json.dumps(out,indent=2));assert all(r['raster']==[262] for r in out)
