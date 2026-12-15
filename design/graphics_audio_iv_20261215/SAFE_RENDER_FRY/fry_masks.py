#!/usr/bin/env python3
"""Read-only source oracle; never builds or patches a ROM."""
from pathlib import Path
import hashlib, json, zipfile, re, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/mnt/data'); out=root/'GA_IV_FRY';out.mkdir(exist_ok=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def openzip(n,h):
 p=root/n;assert sha(p.read_bytes())==h;z=zipfile.ZipFile(p);assert z.testzip() is None;return z
z=openzip('MELLANRUM_RD_XII_EXACT_DF_BUILD.zip','233ad3b28a7dfb6335fca58667aaab74a9b9e72472f42bf7f1b8bc0cc7b4a657')
r2=openzip('MELLANRUM_GRAPHICS_AUDIO_IV_R2_SOURCE_ONLY.zip','3a1cee8d0e7dc4bcf3f3985e9e57bbc0a07d25ee0994f0b5d06ea8c4553bb0d1')
r3=openzip('MELLANRUM_GRAPHICS_AUDIO_IV_R3_SOURCE_ONLY.zip','e592ed2a05d8cd4aab43b607006864d007ebbb487fb7691227046e296671ce2b')
rom=z.read('build1/r3.bin');assert rom==z.read('build2/r3.bin') and sha(rom)=='a9ec383118fb2e178417de5a9e95f2ab68d9f4453f397c3f675f0e475e6b4284'
sym={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',z.read('build1/r3.sym').decode(),re.M)}
def data(b,k,n):
 if isinstance(k,str):k=sym[k]
 a=b*4096+k-0xf000;return list(rom[a:a+n])
p=json.loads(r2.read('packed_page_and_pointer_oracle.json'));e=json.loads(r2.read('EARTH_LOCKED.json'));assert e['pattern']==[0,2,7,5,5,5,5,5,5,7,7,7,2]
normal=p['page_design_values'];reverse=data(3,0xf400,256)
for name,v in e['original_table_sketches'].items():
 if name.startswith('TerrainReverse'):
  low=sym[name]&255;assert reverse[low:low+30]==v['old'];reverse[low:low+30]=v['new']
# Correct R3 ordering. Actual bank3 VBlankContinue sets left1/right1=F3, left2/right2=F4.
labels=['PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo'];pages=[normal,reverse,normal,reverse];high=[0xf3,0xf4,0xf3,0xf4]
assert 'sta PFLeft1Ptr+1\n sta PFRight1Ptr+1' in z.read('rom/src/bank3.inc').decode()
low=[p['pointer_table_substitutions'][lab]['new'] for lab in labels];old=[data(3,lab,114) for lab in labels];assert all(old[q]==p['pointer_table_substitutions'][lab]['old'] for q,lab in enumerate(labels))
orig=[data(3,h<<8,256) for h in high];maps=data(3,'MapPF',16);haz=data(3,'HazardRows',15);assert maps==list(range(0,96,6));assert all(pages[q][:30]==[0]*30 and low[q][90]==0 for q in range(4))
count=diff=0
for q,lab in enumerate(labels):
 for idx in range(114):
  a=orig[q][old[q][idx]:old[q][idx]+30];b=pages[q][low[q][idx]:low[q][idx]+30];assert len(a)==len(b)==30
  names=[n for n in e['original_table_sketches'] if (sym[n]&255)==old[q][idx] and n.startswith('TerrainNormal' if q%2==0 else 'TerrainReverse')]
  expected=e['original_table_sketches'][names[0]]['new'] if names else a
  assert b==expected,(lab,idx,old[q][idx],low[q][idx]);count+=30;diff+=sum(x!=y for x,y in zip(a,b))
# R3 corrected static selection against independently resolved baseline.
r3j=json.loads(r3.read('static_mapping.json'));r3counts={k:{'bytes':0,'blank':0,'original':0} for k in ['STRATA','FRACTURE']}
for rec in r3j['row_index_choices']:
 i,r=rec['slot'],rec['row'];c=r3counts[rec['variant']]
 for q,idx in enumerate(rec['indices']):
  ref=pages[q][low[q][maps[i]+r]:low[q][maps[i]+r]+30];v=pages[q][low[q][idx]:low[q][idx]+30]
  assert (idx==90 and v==[0]*30 and r!=haz[i]) or (idx==maps[i]+r and v==ref);c['bytes']+=30;c['blank' if idx==90 else 'original']+=30
# R2 coda exact, separate high override for left2; verify all four streams.
coda=0
for q in range(4):
 for idx in range(84,90):
  a=orig[q][old[q][idx]:old[q][idx]+30]; pg=normal if q==1 else pages[q];b=pg[low[q][idx]:low[q][idx]+30];assert a==b;coda+=30
# A: 18 existing alternative index slots (3 maps). No new PF data. Prefer nonempty strict AND subsets, choose an existing named mask rather than arbitrary offset.
valid=[sorted(set(low[q][:96])) for q in range(4)]
# Existing normal fragment is only used in legacy alt; include exact layout position.
for q in [0,2]:valid[q]=sorted(set(valid[q]+[0xdd]))
alt=[x.copy() for x in low];alt_changes=[]
for i in [12,13,14]:
 for r in range(6):
  idx=maps[i]+r;dst=96+(i-12)*6+r
  for q in range(4):
   a=pages[q][low[q][idx]:low[q][idx]+30];n=sum(v.bit_count() for v in a);opts=[]
   for off in valid[q]:
    b=pages[q][off:off+30];nb=sum(v.bit_count() for v in b)
    if 0<nb<n and all((v&w)==w for v,w in zip(a,b)):opts.append((nb,off))
   # never alter hazard row (includes goal overlap); use original if no partial candidate.
   off=max(opts)[1] if opts and r!=haz[i] else low[q][idx];alt[q][dst]=off
   b=pages[q][off:off+30];assert all((v&w)==w for v,w in zip(a,b));alt_changes.append({'slot':i,'row':r,'group':q,'source_low':low[q][idx],'alt_low':off,'bits_before':n,'bits_after':sum(v.bit_count() for v in b),'hazard_protected':r==haz[i]})
# R3 row schedule with more irregular holds. Bit 1 = keep. 8-tick existing phase clock.
A_delete=[0,4,22,55,59,41,8,0]
B_groups=[[0]*6,[0,2,9,0,4,0],[3,15,9,12,6,0],[15,11,15,13,7,15],[15,15,14,15,15,9],[5,15,2,12,15,1],[0,8,2,0,4,0],[0]*6]
# In B, 8 exact byte masks by phase (normal, reverse bit order). Per-line table, constant across all rooms, rotation by group/row in artistic model.
B_and=[0xff,0xdb,0xb6,0x66,0x24,0x7e,0xed,0xff]
rev8=lambda x:int(f'{x:08b}'[::-1],2)
# Per-stage 30-byte graphics mask; 4-6 scanline bands, bit direction follows PF encoding.
B_windows=[];unique=[set(),set()];b_reads=0;deleted_bits=0
for i in range(15):
 for st in range(8):
  for r in range(6):
   for q in range(4):
    a=pages[q][low[q][maps[i]+r]:low[q][maps[i]+r]+30]
    mm=[]
    for y in range(30):
     # bottom-up byte; phase and 5-line block produce varied incomplete shapes.
     m=0xff if r==haz[i] or st in (0,7) else 0 if B_groups[st][r]&(1<<q) else B_and[(st+q+r+(29-y)//5)%6+1]
     if q%2:m=rev8(m)
     mm.append(m)
    b=[v&m for v,m in zip(a,mm)];assert all(v&w==w for v,w in zip(a,b));b_reads+=30;deleted_bits+=sum(v.bit_count()-w.bit_count() for v,w in zip(a,b));
    if b!=a and any(b):unique[q%2].add(bytes(b))
    B_windows.append({'slot':i,'stage':st,'row':r,'group':q,'and_mask':mm,'data':b})
# Correct carry schedule in CPU logic: keep bit0=current row; guard hazard. For all 16 maps (coda map15 protected), masks shift each row.
keep_checks=0
for i in range(16):
 for st in range(8):
  keep=0xff if i==15 else (0xff^A_delete[st])|(1<<haz[i]);s=keep
  for r in range(6):
   c=s&1;s>>=1;idx=maps[i]+r if c else 90
   assert idx<96 and (i==15 or r!=haz[i] or c);keep_checks+=1
# Exact source byte checks; design-only address mapping, no assembled output.
assert data(3,0xf174,14)==list(bytes.fromhex('8502a930850da69ab5ca859da69f'))
assert data(3,0xf1c7,3)==[0x4c,0xca,0xf1] and data(3,0xf1d2,2)==[0xd0,0x82] and data(3,0xf1d8,2)==[0xa0,0x00]
assert data(3,0xf1fd,2)==[0xd0,0xdb] and data(3,0xf22e,2)==[0,0]
assert data(3,0xf129,3)==[0x20,0xdf,0xfd];assert data(3,0xff16,4)==[0xa5,0xae,0x29,0x02]
# Retire old alternate table ranges only under explicit later implementation; A keeps them for partial maps, so no reclaimed 72B.
# Use old gate FF16..33 for a 30B helper; wrapper and mask tables require placement separately if alt entries are retained.
res={'classification':'SOURCE_ONLY_STATIC_NOT_ASSEMBLED','ROM_sha256':sha(rom),'r3_correction':{'actual_high_bytes':[hex(x) for x in high],'R3_incorrect_high_bytes':['0xf3','0xf4','0xf4','0xf3'],'corrected_R3_reads':r3counts,'R2_normal_reference_bytes':count,'R2_changed_goal_byte_reads':diff,'R2_coda_exact_bytes':coda},'A':{'delete_masks':A_delete,'keep_masks':[0xff^m for m in A_delete],'hazard_keep_bits':[1<<x for x in haz],'carry_cases':keep_checks,'alt_pointer_tables':dict(zip(labels,alt)),'alt_map_slots':[12,13,14],'alt_window_records':alt_changes,'nonzero_partial_windows':sum(0<x['bits_after']<x['bits_before'] for x in alt_changes),'new_PF_bitmap_bytes':0},'B':{'group_delete_masks':B_groups,'base_AND_values':B_and,'windows':B_windows,'bytes_checked':b_reads,'bits_cleared':deleted_bits,'distinct_nonzero_damaged_windows_by_page':[len(s) for s in unique],'naive_unpacked_damaged_bytes':sum(len(s)*30 for s in unique),'note':'Counts for artistic per-group variants, not optimal packed lower bound. Full B renderer not fit.'}}
# Encode mask and common sprite hide in existing phase bytes. $40..7F mild, $80..FF severe.
# Distinct codes by act prevent changing stable normal act palette. Stage masks can differ slightly.
ends=data(1,'PresenceEnd',15);acts=data(3,'ActBySlot',15);bg=data(1,'PresenceBG',256);newbg=bg.copy();used={};encoded=[];max_hd=0;changes=0
for i in range(15):
 origph=data(1,'PresenceRoom'+str(i),ends[i]+1);new=[]
 for age,v in enumerate(origph):
  st=age&7;desired=A_delete[st]&~(1<<haz[i]);hide=st in (3,4)
  if v<64:code=v
  elif not desired:code=acts[i] # full visual recovery stage, phase clock unchanged
  else:
   opts=[]
   for maskv in range(1,64):
    if maskv&(1<<haz[i]):continue
    for top in ([0x80,0xc0] if hide else [0x40]):
     code=top|maskv
     if code in used and used[code]!=acts[i]:continue
     opts.append(((maskv^desired).bit_count(),abs(maskv.bit_count()-desired.bit_count()),0 if code in used else 1,code))
   hd,_,_,code=min(opts);max_hd=max(max_hd,hd);used[code]=acts[i];newbg[code]=bg[acts[i]]
   assert code>=64 and bool(code&128)==hide and (code&63)&(1<<haz[i])==0
  new.append(code);changes+=code!=v
 encoded.append({'slot':i,'address':hex(sym['PresenceRoom'+str(i)]),'old':origph,'new':new})
assert encoded[0]['new']==[0] and encoded[1]['new']==[0]
# Valid original BreathTry table: two volume codes, actual selector (phase&F8)|(frame&7).
breath=data(0,'BreathCode',192);newbreath=breath.copy()
for code in used:
 start=(code&0xf8)-64
 pat=[0,0x1b,0,0x17,0,0,0,0] if code<128 else [0,0x1b,0x93,0,0x15,0,0x11,0]
 newbreath[start:start+8]=pat
res['A'].update(phase_tables=encoded,phase_entries_changed=changes,phase_code_count=len(used),max_rowmask_hamming_adjustment=max_hd,palette_old=bg,palette_new=newbg,breath_old=breath,breath_new=newbreath,breath_entries_changed=sum(a!=b for a,b in zip(breath,newbreath)),palette_entries_changed=sum(a!=b for a,b in zip(bg,newbg)))
# Exact 30B old alt gate: skip old alt selector; wrapper consumes same span.
wrapper=bytes.fromhex('f0 1c a5 91 c9 40 b0 04 a9 ff d0 0d 49 ff a6 84 e0 0c 90 05 bc ee f5 84 9f 85 a0 4c df fd');assert len(wrapper)==30
for pc,disp,target in [(0xff16,0x1c,0xff34),(0xff1c,4,0xff22),(0xff20,0x0d,0xff2f),(0xff28,5,0xff2f)]:assert pc+2+disp==target
assert data(1,0xf634,10)==list(bytes.fromhex('c9 c0 90 06 a5 8f d0 02 e6 8f'))
assert data(1,0xffd0,3)==[255]*3 and data(3,0xffd3,3)==[0x4c,0x82,0xff]
assert data(2,0xf193,2)==[0x85,0xc1] and data(2,0xf1a3,6)==list(bytes.fromhex('a5 c1 c9 c0 b0 22')) and data(2,0xf1d9,8)==[255]*8
res['sketches']={'bank3_F129_call':'20 18 ff','bank3_FF16_to_FF33':wrapper.hex(' '),'bank1_F634_jump':'4c 3e f6','bank3_row_setup':{'insert_F174':'46 a0','remove_old_F17A_LDX_row':'a6 9a','insert_after_LDX_pfindex':'b0 02 a2 5a','remove_old_F1C7_jump':'4c ca f1','replace_old_F1D8_LDY_zero':'c8','new_NextRow':'F1CB','new_KernelStart':'F1A1','new_kernel':'F1A3','new_BNE_RowSetupBody':'D0 81','bottom_addresses_unchanged':True},'bank2_F193':'a8','bank2_new_F1A2':'98 c9 c0 b0 26 24 91 30 22','bank2_new_PrepXPos':'F1D3','bank2_new_LegacyOwlFree_bytes':6,'bank2_wing':'a6 a6 d0 1f a5 8e 4a 4a 29 03 c9 03 d0 01 4a a6 ab f0 27 e0 1d b0 11 4c '+f'{sym["OwlDeathFragmentSelect"]&255:02x} {sym["OwlDeathFragmentSelect"]>>8:02x}','bank2_F099':'a9 00 4c 64 fc','modal_gateway_bank1_FFD0':'2c f9 ff','modal_gateway_bank3_FFD3_existing':'4c 82 ff'}
(out/'fry_mask_oracle.json').write_text(json.dumps(res,separators=(',',':'))+'\n');print({k:v for k,v in res['r3_correction'].items()});print('A partial windows',res['A']['nonzero_partial_windows'],'carry',keep_checks,'B unique',res['B']['distinct_nonzero_damaged_windows_by_page'],'bytes',res['B']['naive_unpacked_damaged_bytes'])
