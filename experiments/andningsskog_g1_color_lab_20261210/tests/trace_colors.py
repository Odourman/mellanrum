"""Native Gopher strict register trace with TV beam position. No synthetic TIA emulation.
Compare actual COLUPF writes to every lit terrain color clock in the expected G1 mask.
This covers sampled static frames (normal and win), not all transient states."""
from gopher_harness import *
import sys
A=json.loads((R.parent/'work/art_g.json').read_text());X=[16,32,48,64,96,112,128,144]
win=int(sys.argv[1]);start=int(sys.argv[2]);stop=int(sys.argv[3]);out=[]
for i in range(start,stop):
 m=M[i];owl=m['stone'] if win else m['owl'];state={0x80:owl,0x81:m['hunter'],0x82:m['heading'],0x83:m['stone'],0x84:i,0x85:int(m['id'][:2])-1,0x87:win,0xa7:90 if win else 0,0x88:0,0x89:0,0x8b:0xf0,0x93:i*6,0x97:owl,0x98:m['hunter'],0x99:m['heading'],0xa6:0,0xac:m['L']+20}
 s=go(['STEP FRAME']*4+poke(state)+['STEP FRAME']*2+['TRACE STRICT $08','ONTRACE TV','STEP FRAME','TV FRAME'],f'beam_{m["id"]}_{win}')
 w=[(int(fr),int(sl),int(cl),int(v,16)) for fr,sl,cl,v in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([0-9a-f]{2}) to 0x0008',s)];assert w and len(set(a[0] for a in w))==1,(m['id'],w[:3]);frames=re.findall(r'total: (\d+)',s);assert frames==['262'],frames
 # All visible rows begin with two setup lines. First traced setup write identifies native SL origin.
 origin=w[0][1]; green=0xc6 if m['act']<3 else 0xc4;gray=(10 if win else 8) if m['act']<3 else (8 if win else 6)
 writes=collections.defaultdict(list)
 for fr,sl,cl,v in w:writes[sl].append((cl,v))
 current=w[0][3];pix={};intervals=[]
 for y in range(192):
  sl=origin+y;line=writes[sl];j=0;line.sort()
  for x in range(160):
   while j<len(line) and line[j][0]<=x:current=line[j][1];j+=1
   pix[y,x]=current
  while j<len(line):current=line[j][1];j+=1
  if y//32==m['stone']//8 and y%32>=2:intervals.append({'scanline':sl,'writes':line})
 fail=[];checked=collections.Counter()
 for cell in m['trees']+[m['stone']]:
  r,c=divmod(cell,8);typ='stone' if cell==m['stone'] else 'tree';mask=A['terrain'][typ+('_second' if c%2 else '_first')];want=gray if typ=='stone' else green
  if typ=='tree' and c==5 and m['stone']==r*8+6 and r*8+4 not in m['trees']:mask=[p[:3]+'.' for p in mask]
  for y,line in enumerate(mask):
   for k,b in enumerate(line):
    if b=='#':
     for x in range(X[c]+k*4,X[c]+k*4+4):
      yy=r*32+2+y;checked[typ]+=1
      if pix[yy,x]!=want:fail.append([yy,x,want,pix[yy,x]])
 rec={'map':m['id'],'win':win,'col':m['stone']%8,'origin':origin,'trace_writes':len(w),'checks':dict(checked),'mismatches':len(fail),'first_fail':fail[:8],'stone_line_writes':intervals,'raster':frames};out.append(rec);print(m['id'],win,len(w),dict(checked),'fail',len(fail),fail[:2],flush=True)
 (R/f'beam_summary_{win}_{start}_{stop}.json').write_text(json.dumps(out,indent=2))
assert not any(x['mismatches'] for x in out)
