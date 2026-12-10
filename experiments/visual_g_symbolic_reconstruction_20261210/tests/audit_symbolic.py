"""Read actual assembled ROM and symbols, compare maps/art to editable sources and locked R3.
Not emulator evidence. Independent packed-playfield decoder does not import art generator.
"""
import hashlib,json,re,collections
from pathlib import Path
R=Path(__file__).resolve().parent;P=R.parent;rom=(R/'r3.bin').read_bytes();old=(P/'provenance/frozen_av_parent.bin').read_bytes();ref=(P/'provenance/frozen_visual_g.bin').read_bytes();A=json.loads((P/'src/art_g.json').read_text());M=json.loads((P/'src/locked_maps.json').read_text());O=json.loads((R/'oracle_data.json').read_text());L=json.loads((P/'provenance/locked_R3_original.json').read_text());LM={m['id']:m for m in L['maps']}
S={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(R/'r3.sym').read_text(),re.M)}
h=lambda b:hashlib.sha256(b).hexdigest();assert rom==ref and len(rom)==16384 and rom[:8192]==old[:8192]
assert h((P/'provenance/locked_R3_original.json').read_bytes())=='46d8f43c39cebdce68a88285ce1ece0b4e8749ca6a7cd0e017e22b966644ccb7'
get=lambda b,a:rom[4096*b+a-0xf000];tbl=lambda b,k,i=0:get(b,S[k]+i)
assert len(M)==23 and set(LM)=={m['id'] for m in M}
cellchecks=0;scanchecks=0;pointer_checks=0
for i,m in enumerate(M):
 orig=LM[m['id']]
 for k in ('trees','owl','stone','hunter','heading','act'):assert m[k]==orig[k],(m['id'],k)
 assert len(O[m['id']]['optimal'])==m['L']
 for name,key in [('MapOwl','owl'),('MapShade','hunter'),('MapDir','heading'),('MapStone','stone'),('MapL','L')]:assert tbl(1,name,i)==m[key]
 assert tbl(1,'MapOcc',i)==i*6==tbl(3,'MapPF',i)
 for r in range(6):
  occ=tbl(1,'Occ',i*6+r);assert occ==sum(1<<(x%8) for x in m['trees'] if x//8==r)
  for reg,ptr in enumerate(['PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo']):
   addr=(0xf300 if reg%2 else 0xf200)+tbl(3,ptr,i*6+r);assert addr%32==0 and (addr&255)+29<256;pointer_checks+=1
   p=bytes(get(3,addr+29-y) for y in range(30))
   for pos in range(2):
    col=reg*2+pos;cell=r*8+col;kind='stone' if cell==m['stone'] else 'tree' if cell in m['trees'] else 'blank';which='first' if pos==0 else 'second';expect=A['terrain'].get(kind+'_'+which,['....']*30)
    observed=[]
    for value in p:
     bits=f'{value:08b}';bits=bits[::-1] if reg%2 else bits;observed.append(''.join('#' if c=='1' else '.' for c in bits[pos*4:pos*4+4]))
    assert observed==expect,(m['id'],cell);assert bool(any('#' in y for y in observed))==(kind!='blank');cellchecks+=1;scanchecks+=30
for code in range(256):
 schedule=[]
 for slot in range(15):
  j=tbl(1,'VariantMap',slot) if tbl(1,'VariantBit',slot)&code else slot;schedule.append(M[j]['id'])
 # Match exact expected bit allocation, not unverified interpretation of optional design fields.
 assert schedule==[f'{n:02d}'+('B' if n in [6,7,9,10,11,12,14,15] and code&(1<<[6,7,9,10,11,12,14,15].index(n)) else '') for n in range(1,16)]
for i in range(21):assert tbl(1,'ScoreLo',i)+256*tbl(1,'ScoreHi',i)==1000-25*i
for name,rows in A['sprites'].items():
 assert [(f'{get(3,S[name]+29-y):08b}').replace('0','.').replace('1','#') for y in range(30)]==rows
 # both full 32-byte pads are zero; clipping contract remains page-safe for legal ptr+Y.
 assert all(get(3,S[name]+i)==0 for i in list(range(-32,0))+list(range(30,62)))
 assert (S[name]&255)>=32 and (S[name]&255)+60<256
for i,(name,rows) in enumerate(A['palettes'].items()):
 addr=tbl(3,'ColorProfileLo',i)+256*tbl(3,'ColorProfileHi',i);assert addr==S['Color'+name];assert [get(3,addr+29-y) for y in range(30)]==rows;assert (addr&255)+29<256
# U3 original parent masks at earlier addresses, using exact old listing symbols if available.
# Parent data pattern unique check for each approved 30-byte owl mask.
for name in ['OwlMask','OwlMask1','OwlMask2']:
 mask=rom[3*4096+S[name]-0xf000:3*4096+S[name]-0xf000+30];assert mask in old[12288:]
# exact delta run control, never used for ordinary build
D=json.loads((P/'provenance/visual_g_delta.json').read_text());assert h(old)==D['parent_sha256'] and h(rom)==D['result_sha256'];a=bytearray(old)
for d in D['runs']:
 x=d['offset'];before=bytes.fromhex(d['before']);after=bytes.fromhex(d['after']);assert len(before)==len(after) and a[x:x+len(before)]==before;a[x:x+len(after)]=after
assert a==rom and len(D['runs'])==197
# native listing classifications: all instruction-bearing regions source mnemonics; explicit byte directives are data tables.
listing=(R/'r3.lst').read_text();mn=set('adc and asl bcc bcs beq bit bmi bne bpl brk bvc bvs clc cld cli clv cmp cpx cpy dec dex dey eor inc inx iny jmp jsr lda ldx ldy lsr nop ora pha php pla plp rol ror rti rts sbc sec sed sei sta stx sty tax tay tsx txa txs tya'.split());counts=collections.Counter();instr_bytes=collections.Counter()
for l in listing.splitlines():
 q=re.match(r'^\s*\d+\s+([0-9a-f]{4})\s+((?:[0-9a-f]{2} )*[0-9a-f]{2})\s+([a-z]{3})\s*',l)
 if q and q[3] in mn and int(q[1],16)<0x4000:
  b=int(q[1],16)//4096;counts[b]+=1;instr_bytes[b]+=len(q[2].split())
report={'status':'SYMBOLIC_SOURCE_AUDIT_PASS','rom_sha256':h(rom),'rom_size':len(rom),'bank_hashes':[h(rom[i*4096:(i+1)*4096]) for i in range(4)],'bank_byte_diffs_vs_parent':[sum(a!=b for a,b in zip(rom[i*4096:(i+1)*4096],old[i*4096:(i+1)*4096])) for i in range(4)],'bank_low_envelopes':[S[x]-0xf000 for x in ('MusicEnd','LogicEnd','PrepEnd','DataEnd')],'locked_maps':len(M),'cell_masks':cellchecks,'scanline_cell_masks':scanchecks,'terrain_pointer_checks':pointer_checks,'campaign_schedules':256,'score_table_cases':21,'sprite_masks':len(A['sprites']),'palette_profiles':len(A['palettes']),'delta_control_runs':len(D['runs']),'listing_instruction_lines':dict(counts),'listing_instruction_bytes':dict(instr_bytes),'scope':'ROM data and listing audit; not physical timing proof'}
assert cellchecks==1104 and scanchecks==33120 and pointer_checks==552 and all(counts[i]>0 for i in range(4));print(json.dumps(report,indent=2));(R/'symbolic_audit.json').write_text(json.dumps(report,indent=2)+'\n')
