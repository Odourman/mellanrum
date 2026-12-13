from pathlib import Path
import json,re
R=Path(__file__).parent; B=R/'combined_folded';D=R/'combined_width'; A=json.load(open(R/'art/DATA/ART_TARGET_16x32_UNQUALIFIED.json'))['phase_masks_16strings_32rows'];profiles=[]
# Width-only variant: pale 2-clock seam at static phase-specific origin, black tear width 1/2/4/8 clocks per scanline. Exact TIA player copy bits stay zero.
for phase,rows in enumerate(A):
 best=None
 for p0 in range(15):
  for p1 in range(9):
   seq=[];cost=0
   for row in rows[2:]:
    cs=[]
    for w in [1,2,4,8]:
     pix=['.']*16;pix[p1:p1+w]=['V']*w;pix[p0:p0+2]=['S']*2
     c=sum(0 if a==b else 1 if a=='E' and b in 'SV' else 2 if (a in 'SVE')==(b in 'SV') else 3 for a,b in zip(row,pix));c+=2 if all(c!='V' for c in pix) else 0;cs.append((c,w))
    c,w=min(cs);seq.append(w);cost+=c
   cand=(cost,p0,p1,seq)
   if best is None or cand<best:best=cand
 cost,p0,p1,seq=best;profiles.append({'phase':phase,'score':cost,'pale_x':p0,'void_x':p1,'void_widths':seq});print(profiles[-1])
(D/'width_profiles.json').write_text(json.dumps(profiles,indent=2));s=(B/'sprites_g.inc').read_text();
for i,r in enumerate(profiles):s=re.sub(r'RuptureMotion'+str(i)+r':\n(?: byte [^\n]*\n)+','RuptureMotion'+str(i)+':\n byte '+','.join(f'${(w.bit_length()-1)*16:02x}' for w in r['void_widths'][::-1])+'\n',s)
(D/'sprites_g.inc').write_text(s)
s=(B/'rupture.inc').read_text();s=s.replace(' lda #4\n clc\n adc RuptureX\n sta RuptureX',' lda WidthVoidX,x\n clc\n adc RuptureX\n sta RupturePhase\n lda WidthPaleX,x\n clc\n adc RuptureX\n sta RuptureX').replace(' lda RuptureX\n clc\n adc #2\n ldx #3',' lda RupturePhase\n ldx #3')
a=s.index('Rupture0Start:');b=s.index('HazardRows:');s=s[:a]+'''Rupture0Start:
 lda #$72
 sta ENAM0
 sta ENAM1
 lda (MotionPtr),y
 tax
 lda (optr),y
 sta WSYNC
Rupture0Core:
 stx NUSIZ1
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 lda (PFRight1Ptr),y
 nop
 nop
 nop
 nop
 nop
 sta PF2
 lda (PFRight2Ptr),y
 sta.w PF1
 dey
 bmi Rupture0Done
 lda (MotionPtr),y
 tax
 lda (optr),y
 jmp Rupture0Core
Rupture0Done:
 lda #0
 sta ENAM0
 sta ENAM1
 jmp NextRow
RuptureStone0Start:
 lda #$72
 sta ENAM0
 sta ENAM1
 lda (MotionPtr),y
 tax
 lda (optr),y
 sta WSYNC
RuptureStone0Core:
 stx NUSIZ1
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft2Ptr),y
 sta PF2
 lda Gray
 sta COLUPF
 lda (PFRight1Ptr),y
 nop
 nop
 nop
 nop
 nop
 nop
 sta PF2
 lda Green
 nop
 sta.w COLUPF
 dey
 bmi RuptureStone0Done
 lda (MotionPtr),y
 tax
 lda (optr),y
 jmp RuptureStone0Core
RuptureStone0Done:
 lda #0
 sta ENAM0
 sta ENAM1
 jmp NextRow
'''+s[b:];s+='WidthPaleX: byte '+','.join(str(r['pale_x']) for r in profiles)+'\nWidthVoidX: byte '+','.join(str(r['void_x']) for r in profiles)+'\n';(D/'rupture.inc').write_text(s)
p=(B/'bank3.inc').read_text().replace(' lda #$80\n sta HMP0\n sta HMP0+1\n','');(D/'bank3.inc').write_text(p)
