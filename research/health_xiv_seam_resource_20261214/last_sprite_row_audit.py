#!/usr/bin/env python3
"""Read-only last Y=0 mask check. Legal superset y<=160 plus hidden y>=192."""
import re,json,sys,hashlib
from pathlib import Path
D=Path(sys.argv[1]);o=Path(sys.argv[2]);b=(D/'r3.bin').read_bytes();s={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(D/'r3.sym').read_text(),re.M)}
assert hashlib.sha256(b).hexdigest()=='9b28cbf5350d80948ce817fb53af6f8fa722fafe77fe1de0527e962133c556ea'
read=lambda bank,a:b[bank*4096+(a&4095)]
masknames=['OwlMask','OwlMask1','OwlMask2','DeathFragment','DeathFragmentThin','DeathFragmentVanish','ShadeE','ShadeS','ShadeW','ShadeN','ShadeE1','ShadeS1','ShadeW1','ShadeN1']
assert [read(2,s['OwlMaskLoXI']+i)|(read(2,s['OwlMaskHiXI']+i)<<8) for i in range(6)]==[s[x] for x in masknames[:6]]
assert [read(2,s['ShadeMaskLo']+i)|(read(2,s['ShadeMaskHi']+i)<<8) for i in range(8)]==[s[x] for x in masknames[6:]]
rows=[];bad=[];allbad=[]
for k in masknames:
 a=s[k];base=a&255;blank=(base-32)&255;hi=a&0xff00
 for y in range(256):
  p=blank
  if y<192:
   r,off=divmod(y,32)
   if r==5:p=(base+off)&255
   if r==4 and off:p=(base+off-32)&255
  v=read(3,hi|p)
  if v:allbad.append([k,y,hex(hi|p),v])
  if y<=160 or y>=192:
   rows.append([k,y,f'{hi|p:04X}',v]);
   if v:bad.append(rows[-1])
assert len(rows)==3150 and not bad and len(allbad)==224
out={'scope':'FillRowPointers static last-row Y=0 mask byte; all 14 sprite variants and all y 0..160 or clipped 192..255, all 161..191 outside legal board also recorded separately. No proof of runtime GRP/TIA latch without trace.','cases':len(rows),'legal_nonzero':bad,'out_of_range_nonzero':allbad,'rows':rows};o.write_text(json.dumps(out,indent=2));print('3150/3150 legal-superset zero, 224 out-of-range nonzero controls')
