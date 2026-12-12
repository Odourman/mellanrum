import json,shutil,re,subprocess as sp,hashlib, pathlib,os
R=pathlib.Path(__file__).resolve().parent
P=json.loads((R/'art/DATA/EXACT_NATIVE_TABLE_REPLACEMENT_SOURCE_ONLY.json').read_text());K=R/'kit/kit';base=R/'base/work'; A=json.loads((base/'art_g.json').read_text());M=json.loads((base/'locked_maps.json').read_text())
sha=lambda x:hashlib.sha256(x).hexdigest()
assert (R/'smoke.exit').read_text().strip()=='0' and 'SMOKE_PASS' in (R/'smoke.log').read_text()
assert all([int(x.replace('#','1').replace('.','0'),2) for x in A['terrain'][k]]==P['masks_top_down_4bit']['CONTROL_'+k] for k in ('tree_first','tree_second'))
for k,v in P['native_border_tables_existing_90bytes'].items(): assert [int(x,16) for x in re.search(r'^'+k+r': byte (.*)$',(base/'bank3.inc').read_text(),re.M)[1].replace('$','').split(',')]==v
# C2: same four PF bits, consistent one-bit right gap; two tapered tiers, short trunk.
# Full side width occurs in native order at rows 11,12,21,22. No leftmost lit edge on those rows.
# Preserve P border itself. Shapes never touch vertical neighbor (first and last row blank).
C2=[0]*3+[4]*4+[6]*4+[6]*2+[14]*3+[4]*2+[6]*3+[6]*2+[14]*3+[4]*3+[0]
assert len(C2)==30
report={}
for tag in ['A','B','C','C2']:
 dest=R/'builds'/tag;dest.mkdir(exist_ok=True)
 for p in base.iterdir():
  if p.suffix not in ['.bin','.lst','.sym'] and p.is_file():shutil.copy2(p,dest/p.name)
 art=json.loads((dest/'art_g.json').read_text());bank=(dest/'bank3.inc').read_text()
 if tag!='A':
  for k,v in P['proposal_border_tables_same_90bytes'].items():bank=re.sub(r'^'+k+r': byte .*$',k+': byte '+','.join(f'${x:02x}' for x in v),bank,flags=re.M)
 if tag in ['C','C2']:
  for k in ['tree_first','tree_second']:
   v=P['masks_top_down_4bit']['P_'+k] if tag=='C' else C2
   art['terrain'][k]=[format(x,'04b').replace('1','#').replace('0','.') for x in v]
 if tag in ['C','C2']:(dest/'art_g.json').write_text(json.dumps(art,indent=2)+'\n')
 (dest/'bank3.inc').write_text(bank)
 with (dest/'build.log').open('w') as f:
  for cmd in [['python3','generate_logic.py'],['python3','generate_art.py'],['python3','generate_logic.py','--check'],[str(K/'bin/dasm'),'r3.asm','-f3','-DDAMAGE=0','-or3.bin','-lr3.lst','-sr3.sym']]:sp.run(cmd,cwd=dest,stdout=f,stderr=sp.STDOUT,check=True)
 rom=(dest/'r3.bin').read_bytes();assert len(rom)==16384
 if tag=='A': original=rom;assert sha(rom)==P['CONTROL_SHA256']
 else:assert rom[:12288]==original[:12288]
 sp.run([str(K/'bin/dasm'),'r3.asm','-f3','-DDAMAGE=0','-or3.second.bin','-lr3.second.lst','-sr3.second.sym'],cwd=dest,stdout=sp.DEVNULL,check=True);assert (dest/'r3.second.bin').read_bytes()==rom
 syms=lambda p:{k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',p.read_text(),re.M)}
 S=syms(dest/'r3.sym');assert S==syms(R/'builds/A/r3.sym')
 # Only border tables and terrain 16*32 bytes may differ.
 allowed=set();
 for k,v in P['proposal_border_tables_same_90bytes'].items():allowed.update(range(12288+S[k]-0xf000,12288+S[k]-0xf000+len(v)))
 if tag in ['C','C2']:allowed.update(range(12288+S['TerrainNormalBlank']-0xf000,12288+S['TerrainNormalBlank']-0xf000+512))
 diff={i for i,(a,b) in enumerate(zip(original,rom)) if a!=b};assert diff<=allowed
 # calculate exact native table boundary rows including trim
 masks={k:[int(x.replace('#','1').replace('.','0'),2) for x in art['terrain'][k]] for k in ['tree_first','tree_second','stone_first','stone_second']};side=P['native_border_tables_existing_90bytes' if tag=='A' else 'proposal_border_tables_same_90bytes']['SidePF'][::-1]
 tt=ts=st=vert=0; per=[]
 for m in M:
  t=set(m['trees']);stone=m['stone'];get=lambda c:masks[('stone' if c==stone else 'tree')+('_second' if c%2 else '_first')];a=b=c=d=0
  for z in t:
   p=get(z);p=[x&14 for x in p] if z%8==5 and stone==z+1 and z-1 not in t else p
   if z%8<7 and z+1 in t:a+=sum(bool(x&1 and y&8) for x,y in zip(p,get(z+1)))
   if z%8==0:b+=sum(bool(x&8 and y&128) for x,y in zip(p,side))
   if z%8==7:b+=sum(bool(x&1 and y&128) for x,y in zip(p,side))
   if z%8<7 and z+1==stone:c+=sum(bool(x&1 and y&8) for x,y in zip(p,get(stone)))
   if z%8>0 and z-1==stone:c+=sum(bool(x&8 and y&1) for x,y in zip(p,get(stone)))
  tt+=a;ts+=b;st+=c;per.append({'map':m['id'],'tree_tree':a,'tree_side':b,'tree_stone':c})
 report[tag]={'sha256':sha(rom),'rom_diff':len(diff),'size':len(rom),'bank3_data_end':hex(S['DataEnd']),'tree_tree':tt,'tree_side':ts,'tree_stone':st,'per_map':per,'symbol_addresses_equal':True,'non_art_bytes_equal':True};print(tag,report[tag],flush=True)
(R/'build_report.json').write_text(json.dumps(report,indent=2)+'\n')
