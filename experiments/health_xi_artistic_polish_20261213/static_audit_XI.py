"""Exact ROM delta, placement, all-position pointer contract, path cycle delta.
Not a global WCET proof; old kernels and code retained, new selector enumerated.
"""
from pathlib import Path
import hashlib,re,json,collections
R=Path(__file__).resolve().parent;A=R/'variants/baseline';B=R/'variants/polish';rom0=(A/'r3.bin').read_bytes();rom=(B/'r3.bin').read_bytes();sha=lambda a:hashlib.sha256(a).hexdigest();S=lambda d:{k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(d/'r3.sym').read_text(),re.M)};s=S(A);t=S(B);moved={k:[hex(s[k]),hex(t[k])] for k in s.keys()&t.keys() if s[k]!=t[k]};assert set(moved)=={'DataEnd','PrepEnd'},moved
loc=lambda bank,a:bank*4096+a-0xf000
art=json.loads((R.parent/'art/DATA/EXACT_ARTISTIC_PROPOSALS_SOURCE_ONLY.json').read_text());allowed3={loc(3,s['ActBG'])+1}
for x in art['intrusions']['11_byte_replacements']:
 p=loc(3,s[x['name']])+x['index'];assert (rom0[p],rom[p])==(x['from'],x['to']);allowed3.add(p)
assert rom[loc(3,s['ActBG']):loc(3,s['ActBG'])+3]==bytes(art['palettes']['candidate_A_ActBG']);allowed3.update(range(loc(3,s['DataEnd']),loc(3,t['DataEnd'])))
# Actual selector JMP replacement plus five unreachable filler bytes; only 2 operand words change in common prep code.
allowed2=set(range(0x2096,0x209e))|set(range(0x20b2,0x20b4))|set(range(0x20b7,0x20b9))|set(range(loc(2,s['PrepEnd']),loc(2,t['PrepEnd'])))
delta={i for i,(a,b) in enumerate(zip(rom0,rom)) if a!=b};assert delta<=allowed2|allowed3,[(hex(i),rom0[i],rom[i]) for i in delta-allowed2-allowed3];assert rom[:8192]==rom0[:8192];assert rom[0x2f93:0x3000]==rom0[0x2f93:0x3000];assert rom[0x3f90:]==rom0[0x3f90:];assert rom[0x2000+0x200:0x2000+(s['PrepEnd']-0xf000)]==rom0[0x2200:0x2000+(s['PrepEnd']-0xf000)]
mask_names=['OwlMask','OwlMask1','OwlMask2','DeathFragment','DeathFragmentThin','DeathFragmentVanish','ShadeE','ShadeS','ShadeW','ShadeN','ShadeE1','ShadeS1','ShadeW1','ShadeN1']
reads=0;positions=0;bit_counts={};minmax={}
for name in mask_names:
 a=t[name];base=a&255;page=a&0xff00;mask=rom[loc(3,a):loc(3,a)+30];bit_counts[name]=sum(x.bit_count() for x in mask);lo=999;hi=-1
 for y in range(256):
  p=[base-32]*6
  if y<192:
   i,k=divmod(y,32);p[i]=base+k
   if k and i<5:p[i+1]=base+k-32
  for band,x in enumerate(p):
   assert 0<=x<256
   for j in range(30):
    assert x+j<256,(name,y,band,j,x);lo=min(lo,x+j);hi=max(hi,x+j)
    expected=j+y-band*32;expected=mask[expected] if y<192 and 0<=expected<30 else 0
    assert rom[loc(3,page+x+j)]==expected,(name,y,band,j,x);reads+=1
  positions+=1
 minmax[name]=[hex(page+lo),hex(page+hi)]
# Enumerate actual emitted instruction paths from $f096 for death countdown values 1..28, no page crossing on all short branches.
# Old cmp/bcc/lda/bne; new JMP + CMP/BCS chain + JMP. Compare exact bytes to expected opcodes.
assert rom0[0x2096:0x209e]==bytes.fromhex('e0119010a903d012');assert rom[0x2096:0x2099]==bytes.fromhex('4c40fc');assert rom[0x2c40:0x2c58]==bytes.fromhex('e011b0034caaf0a903e018b008a904e014b002a9054cb0f0')
paths={str(n):{'old':5 if n<17 else 9,'new':10 if n<17 else 18 if n>=24 else 24 if n>=20 else 25} for n in range(1,29)}
for p in paths.values():p['delta']=p['new']-p['old']
# Both indexed pointer lookup tables occupy one page and each selected index 0..5 legal.
for l in ['OwlMaskLoXI','OwlMaskHiXI']:assert (t[l]&255)+5<=255
jsrs=lambda d:len(re.findall(r'^\s*\d+\s+[0-9a-f]{4}\s+20 [0-9a-f]{2} [0-9a-f]{2}\s+jsr\b',(d/'r3.lst').read_text(),re.M|re.I));
result={'rom_sha256':sha(rom),'baseline_sha256':sha(rom0),'common_symbol_count':len(s.keys()&t.keys()),'moved_symbols':moved,'changed_bytes_per_bank':[sum(i//4096==j for i in delta) for j in range(4)],'only_authorized_delta':True,'bank0_1_exact':True,'all_gateways_vectors_exact':True,'new_allocated_bytes':{'bank2':t['PrepEnd']-s['PrepEnd'],'bank3':t['DataEnd']-s['DataEnd']},'remaining_contiguous_bytes':{'bank2':0xff93-t['PrepEnd'],'bank3':0xff90-t['DataEnd']},'pointer_reads':reads,'mask_y_positions':positions,'bit_counts':bit_counts,'pointer_ranges':minmax,'selector_cycles':paths,'max_selector_delta':max(x['delta'] for x in paths.values()),'no_new_ram_symbols':all(v>=0xf000 for k,v in t.items() if k not in s),'jsrs_old':jsrs(A),'jsrs_new':jsrs(B),'scope':'exhaustive changed pointer windows for all unsigned Y, unchanged old addresses, conditional selector worst-case delta; not a global legal-path RAM-liveness or WCET proof'}
(R/'static_audit_XI.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k not in ('selector_cycles','pointer_ranges','bit_counts')},indent=2))
