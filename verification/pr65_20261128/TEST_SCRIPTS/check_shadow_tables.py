import json,hashlib
from pathlib import Path
r=Path('/mnt/data/PR65_INDEPENDENT');dev=r/'developer_original';br=r/'newbuild/clean1';ref=r/'newbuild/pr62_reference_rebuild'
def sym(path):
 d={};
 for line in path.read_text().splitlines():
  col=line.split()
  if len(col)>1:
   try:d[col[0]]=int(col[1],16)
   except:pass
 return d
A=sym(br/'bank3.sym');B=sym(ref/'bank3.sym');ra=(br/'bank3.bin').read_bytes();rb=(ref/'bank3.bin').read_bytes();
rows=[]
for name,n in [('ShadowCrownOr',33),('ShadowCrownAnd',33),('ShadowStemOr',32),('ShadowStemAnd',32)]:
 a,b=A[name],B[name];va=ra[a-0xf000:a-0xf000+n];vb=rb[b-0xf000:b-0xf000+n];row={'label':name,'count':n,'candidate_addr':f'0x{a:04x}','reference_addr':f'0x{b:04x}','cand_first_last':[hex(va[0]),hex(va[-1])],'ref_first_last':[hex(vb[0]),hex(vb[-1])],'same_values':va==vb,'candidate_crosses_page':(a>>8)!=((a+n-1)>>8),'mismatch_indexes':[i for i,(x,y) in enumerate(zip(va,vb)) if x!=y]};rows.append(row);print(row)
assert sum(x['count'] for x in rows)==130 and all(x['same_values'] and not x['candidate_crosses_page'] for x in rows)
(r/'newtests/shadow_130_original_rom_bytes.json').write_text(json.dumps({'pr65_rom_sha256':hashlib.sha256((br/'MELLANRUM_16K_NTSC_F6.bin').read_bytes()).hexdigest(),'pr62_rom_sha256':hashlib.sha256((ref/'MELLANRUM_16K_NTSC_F6.bin').read_bytes()).hexdigest(),'rows':rows,'number_of_compared_valid_read_slots':130},indent=2))