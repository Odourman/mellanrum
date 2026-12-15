#!/usr/bin/env python3
# Read-only design oracle. No assembly, no modified ROM, no emulator.
import hashlib,json,re,zipfile,sys
from pathlib import Path
root=Path(sys.argv[1]);out=root/'GA_IV_R3';z=zipfile.ZipFile(root/'MELLANRUM_RD_XII_EXACT_DF_BUILD.zip');r2=zipfile.ZipFile(root/'MELLANRUM_GRAPHICS_AUDIO_IV_R2_SOURCE_ONLY.zip');rom=z.read('build1/r3.bin')
assert hashlib.sha256(rom).hexdigest()=='a9ec383118fb2e178417de5a9e95f2ab68d9f4453f397c3f675f0e475e6b4284' and rom==z.read('build2/r3.bin')
sym={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',z.read('build1/r3.sym').decode(),re.M)}
def get(b,a,n):
 if isinstance(a,str):a=sym[a]
 start=b*4096+a-0xf000;return list(rom[start:start+n])
p=json.loads(r2.read('packed_page_and_pointer_oracle.json'));m=json.load(open(out/'model_checks.json'));earth=json.loads(r2.read('EARTH_LOCKED.json'));assert earth['pattern']==[0,2,7,5,5,5,5,5,5,7,7,7,2]
labels=['PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo'];maps=get(3,'MapPF',16);haz=get(3,'HazardRows',15);acts=get(3,'ActBySlot',15);assert maps==list(range(0,96,6)) and acts==[0]*5+[1]*5+[2]*5
# R2 approved art future data windows: abstract bytes only, never create a new ROM.
for lab in labels:assert get(3,lab,114)==p['pointer_table_substitutions'][lab]['old']
rev=get(3,0xf400,256)
for name,v in earth['original_table_sketches'].items():
 if name.startswith('TerrainReverse'):
  low=sym[name]&255;assert rev[low:low+30]==v['old'];rev[low:low+30]=v['new']
windows=[p['page_design_values'],rev,rev,p['page_design_values']]
# Actual high bytes in Bank3 set by normal rendering (normal/reverse/reverse/normal).
# Validate the low pointer table window contents using R2's own approved layout.
low=[p['pointer_table_substitutions'][lab]['new'] for lab in labels]
for q in range(4):assert low[q][90:96]==[0]*6 and windows[q][:30]==[0]*30
checks={};rows=[]
for variant in ['STRATA','FRACTURE']:
 n=deleted=kept=0
 for i in range(15):
  for st in range(8):
   groups=[15 if m['A_row_masks'][st]&(1<<r) else 0 for r in range(6)] if variant=='STRATA' else m['B_group_masks'][st].copy();groups[haz[i]]=0
   for r in range(6):
    inds=[90 if groups[r]&(1<<q) else maps[i]+r for q in range(4)];rows.append(dict(variant=variant,slot=i,stage=st,row=r,indices=inds))
    for q,idx in enumerate(inds):
     assert idx<96 and low[q][idx]+29<256
     got=windows[q][low[q][idx]:low[q][idx]+30];ref=windows[q][low[q][maps[i]+r]:low[q][maps[i]+r]+30]
     if idx==90:assert got==[0]*30 and r!=haz[i];deleted+=30
     else:assert got==ref;kept+=30
     n+=30
 checks[variant]={'read_windows_bytes':n,'blank_selected_bytes':deleted,'unchanged_selected_bytes':kept,'hazard_row_no_deletion':True}
# Encode A mask into phase values, preserving threshold and exact table lengths.
ends=get(1,'PresenceEnd',15);phases=[];used={};changed=0;bg=get(1,'PresenceBG',256);newbg=bg.copy()
for i in range(15):
 old=get(1,'PresenceRoom'+str(i),ends[i]+1);new=[]
 for age,v in enumerate(old):
  k=v if v<64 else 64+64*acts[i]+(m['A_row_masks'][age&7]&~(1<<haz[i]));assert (k>=64)==(v>=64);new.append(k)
  if v>=64:used[k]=acts[i]
  changed+=v!=k
 phases.append({'slot':i,'address':hex(sym['PresenceRoom'+str(i)]),'old':old,'proposal':new})
for k,a in used.items():newbg[k]=bg[a]
# Check exact old instruction bytes, candidate manual size/relative-displacement sketch.
assert get(3,0xf100,5)==[0xbd,0xc1,0xf2,0x85,0x9f];assert get(3,0xf1d0,4)==[0xe6,0x9f,0xd0,0x82];assert get(3,0xf22e,2)==[0,0];assert get(1,0xf634,10)==[0xc9,0xc0,0x90,6,0xa5,0x8f,0xd0,2,0xe6,0x8f]
assert 0xf156-(0xf1d4+2)==-128
for lab in labels:assert len(get(3,sym[lab]+96,18))==18
builder=[0xbc,0xc1,0xf2,0x84,0x9f]+sum(([0xc8,0x84,addr] for addr in range(0xa0,0xa5)),[])+[0x4c,0x05,0xf1];assert len(builder)==23
seg1=[0xa5,0x8f,0x30,3,0x4c,0x34,0xff,0xa2,0x5a,0x4a,0x90,2,0x86,0x9f,0x4c,0xd2,0xf5,0xea];seg2=sum(([0x4a,0x90,2,0x86,a] for a in range(0xa0,0xa3)),[])+[0x4c,0x60,0xf6];seg3=sum(([0x4a,0x90,2,0x86,a] for a in range(0xa3,0xa5)),[])+[0xa2,0xff,0x86,0xf5,0x60,0xea,0xea,0xea];assert all(len(s)==18 for s in [seg1,seg2,seg3])
d={'classification':'STATIC_DESIGN_ORACLE_NOT_ASSEMBLED','ROM_sha256':hashlib.sha256(rom).hexdigest(),'checks':checks,'R2_coda_prior_checks_not_rerun':720,'blank_index':90,'normal_index_max':95,'retired_old_alt_indices':[96,102,108],'phase_entries_changed':changed,'active_phase_codes':len(used),'palette_entries_changed':sum(a!=b for a,b in zip(bg,newbg)),'phase_proposals':phases,'palette_proposal':newbg,'row_index_choices':rows,'byte_sketches':{'bank1_F634':[0xc9,0x40,0x90,6,0x29,0x3f,0x09,0x80,0x85,0x8f],'bank3_F100':[0x4c,0x19,0xff,0xea,0xea],'bank3_FF16':[0x4c,0x60,0xf5],'bank3_FF19':builder,'bank3_F560':seg1,'bank3_F5D2':seg2,'bank3_F660':seg3,'row_insert_before_F174':[0xb5,0x9f,0x85,0xc3],'replace_LDX_pfindex':[0xa6,0xc3],'delete_F1D0_INC_pfindex':[0xe6,0x9f],'new_BNE_at_F1D4':[0xd0,0x80]},'branch_displacement':-128,'limitations':['only abstract PF windows, not raster or actual processor execution','A encoding changes P2 audio phase semantics; palette proposal intentionally constant unlike archived preview background','retired alt mapping and hazard latch changes need verification including collision and PF0; all native fit open','R2 coda remapping remains a required independent check','B edge wipe not represented by group index oracle']}
(out/'static_mapping.json').write_text(json.dumps(d,indent=2)+'\n');print({k:d[k] for k in ['checks','phase_entries_changed','active_phase_codes','palette_entries_changed','branch_displacement']})
