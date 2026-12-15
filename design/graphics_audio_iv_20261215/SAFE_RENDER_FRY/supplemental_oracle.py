#!/usr/bin/env python3
"""Read-only enumeration, no code execution or ROM write."""
import json,zipfile,re,hashlib,sys
from pathlib import Path
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/mnt/data');out=root/'GA_IV_FRY'
j=json.loads((out/'fry_mask_oracle.json').read_text());z=zipfile.ZipFile(root/'MELLANRUM_RD_XII_EXACT_DF_BUILD.zip');rom=z.read('build1/r3.bin');assert hashlib.sha256(rom).hexdigest()==j['ROM_sha256'];sym={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',z.read('build1/r3.sym').decode(),re.M)}
def data(b,k,n):
 if isinstance(k,str):k=sym[k]
 p=b*4096+k-0xf000;return list(rom[p:p+n])
haz=data(3,'HazardRows',15);maps=data(3,'MapPF',16);A=j['A'];n=0;deleted=0;late=0
for p in A['phase_tables']:
 i=p['slot']
 for old,code in zip(p['old'],p['new']):
  assert old>=64 or code==old
  keep=255 if code<64 else code^255;idx=maps[i] if code<64 or i<12 else 96+6*(i-12)
  for r in range(6):
   carry=keep&1;keep>>=1;sel=idx+r if carry else 90
   assert 0<=sel<114 and (r!=haz[i] or carry)
   if sel>=96:late+=1
   deleted+=not carry;n+=1
# B sprite partial artwork: bit clearing at row granularity, nonzero unique changed windows.
S=[0xff,0xbd,0xd5,0x52,0x24,0x6d,0xdb,0xff];H=[[0,0,0,1,0,0,0,0],[0,0,1,0,1,0,0,0]];names=[['OwlMask','OwlMask1','OwlMask2'],['ShadeE','ShadeS','ShadeW','ShadeN','ShadeE1','ShadeS1','ShadeW1','ShadeN1']];sprite=[];counts=[];existing={bytes(data(3,k,30)) for group in names for k in group}
for s,group in enumerate(names):
 u=set()
 for k in group:
  a=data(3,k,30)
  for st in range(8):
   m=[255 if st in (0,7) else 0 if H[s][st] else S[1+(st+s+(29-y)//4)%6] for y in range(30)]
   b=bytes(x&y for x,y in zip(a,m));assert all(x&y==y for x,y in zip(a,b));sprite.append({'sprite':s,'source':k,'stage':st,'and_mask':m,'data':list(b)})
   if any(b) and b!=bytes(a) and b not in existing:u.add(b)
 counts.append(len(u))
# Local cycle accounting, includes WSYNC store, excludes wait to raster end. No CPU emulation.
# R3 earlier 68c later row setup; LSR adds 5. Second setup normal keep: remove LDX row 3, add BCS 3; erase adds 1.
paths={'first_setup_first_row':{'baseline':53,'A':58},'first_setup_later_rows':{'baseline':68,'A':73},'second_setup_normal':{'baseline':64,'A_keep':64,'A_blank':65},'second_setup_rupture0':{'baseline':72,'A_keep':72},'second_setup_rupture_stone':{'baseline':73,'A_keep':73},'second_setup_rupture_late':{'baseline':76,'A_keep':76}}
assert data(3,0xf174,14)==list(bytes.fromhex('8502a930850da69ab5ca859da69f'))
# Source labels and branch placements in proposal, not actual assembled instruction stream.
assert 0xf156-(0xf1d3+2)==-127
# Old lock tail path at FF16 = LDA zp, AND imm, BEQ not taken, TYA, CMP imm, BCC taken, RTS.
old=3+2+2+2+2+3+6;new=3+2+3+4*(4+3)+3+6
assert old==20 and new==45
result={'classification':'READ_ONLY_SOURCE_ENUMERATION','actual_phase_row_selections':n,'blank_selections':deleted,'late_alternate_selected_rows':late,'all_hazard_rows_kept':True,'B_sprite_records':sprite,'B_new_distinct_sprite_windows_by_sprite':counts,'B_unpacked_sprite_bytes':sum(counts)*30,'B_total_unpacked_new_PF_and_sprite_bytes':sum(counts)*30+j['B']['naive_unpacked_damaged_bytes'],'local_cycle_sketch':paths,'old_lock_tail_gate_cycles':old,'A_lock_tail_gate_cycles':new,'lock_tail_delta':new-old,'A_top_wrapper_cycles':[18,24,30],'A_combined_lock_tail_top_delta_cycles':[43,49,55],'bounded_top_margin':34,'notes':['all ordinary setup arithmetic assumes page-local pointer reads; not native WCET','hazard special path has no blank branch because hazard bit retained','B window sizes are naive independent storage, not compressed lower bounds or fit claim','A non-play must publish phase zero and sprite input posY validity proved later']}
(out/'supplemental_oracle.json').write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items() if k!='B_sprite_records'})
