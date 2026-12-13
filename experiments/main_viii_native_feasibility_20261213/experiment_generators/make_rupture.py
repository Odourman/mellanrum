from pathlib import Path
import shutil,json,re,subprocess as sp,hashlib
R=Path(__file__).parent; B=R/'baseline'; D=R/'rupture';D.mkdir(exist_ok=True)
for p in B.iterdir():
 if p.is_file() and p.suffix not in ('.lst','.sym','.bin'):shutil.copy2(p,D/p.name)
A=json.load(open(R/'art/DATA/ART_TARGET_16x32_UNQUALIFIED.json'))['phase_masks_16strings_32rows']; C=json.load(open(R/'oracle/inputs/FINAL_CAMPAIGN_DESIGN.json')); M=json.load(open(D/'locked_maps.json')); H=[x['hazard_cell'] for x in C['rooms']]; assert H==[16,22,19,36,19,46,12,11,33,34,10,32,26,6,25]
assert all(all(m[k]==g[k] for k in ('id','trees','owl','hunter','heading','stone','act')) for m,g in zip(M,C['geometry'])) and len(M)==len(C['geometry'])==15
# Fixed width 2-clock pale M0 and 8-clock black M1, synchronized relative motion.
# Dynamic programming chooses a phase-specific centerline minimizing weighted mismatch to the original 3-color target.
profiles=[];scores=[]
for ph,rows in enumerate(A):
 costs=[]
 for row in rows:
  cc=[]
  for p in range(7):
   t=['.']*16;t[p:p+2]=['S']*2;t[p+2:p+10]=['V']*8
   cost=sum((0 if a==b else 1 if a=='E' and b in 'SV' else 2 if (a in 'SVE')==(b in 'SV') else 3) for a,b in zip(row,t));cc.append(cost)
  costs.append(cc)
 dp=[(costs[0][p],[p]) for p in range(4,7)]
 for j,row in enumerate(costs[1:],1):dp=[min((c+row[p]+abs(path[-1]-p),path+[p]) for c,path in dp if path[-1]>=p) for p in range(4 if j<3 else 0,7)]
 score,ps=min((c,path) for c,path in dp if path[-1]<=2 and path[2]>=4);profiles.append(ps);scores.append(score)
# First setup row is still blank; second setup row and first kernel line share same initial position.
# Use p[2] initially; next 30 lines use p[2:32] exactly.
print('profiles',profiles,'costs',scores)
(D/'motion_profiles.json').write_text(json.dumps({'target_source':'ART_TARGET_16x32_UNQUALIFIED.json','profiles':profiles,'approximation_cost':scores,'missile_widths':[2,8],'setup_rows':'first blank; second uses first kernel position','phase_frames':8,'actual_cell_x_calibration':'pending'},indent=2))
# Recover two sprite pages by sharing 32-byte zero regions and fitting 3 masks/page.
p=D/'generate_art.py';s=p.read_text();start=s.index("s='; Generated from recovered editable sprite bitmaps")
end=s.index("(R/'sprites_g.inc').write_text(s)",start)
s=s[:start]+'''s='; 3 clipped sprite masks per page, shared zero padding, bottom-up in ROM.\\n'
for i,(name,rows) in enumerate(A['sprites'].items()):
 if i%3==0:s+=' align 256\\n'+pad(32)
 s+=emit(name,[num(x) for x in rows[::-1]])+pad(32)
 if i%3==2 or i==len(A['sprites'])-1:
  ph=i//3;p=json.loads((R/'motion_profiles.json').read_text())['profiles'][ph]
  diffs=[((8-(p[j+1]-p[j]))&15)<<4 for j in range(2,31)]+[128]
  s+=emit('RuptureMotion'+str(ph),diffs[::-1])
'''+s[end:];p.write_text(s)
p=D/'r3.asm';s=p.read_text();s=s.replace('HMP0=$20','HMP0=$20\nHMM0=$22\nHMM1=$23\nENAM0=$1d\nENAM1=$1e');s=s.replace('; $df-$fd game-only guard area','''; Experiment scratch, dead outside game kernel; text arrays overlay $df-$fb.
RowKLo=$df ; 6 bytes
RowKHi=$e5 ; 6 bytes
RowColors=$eb ; 6 bytes
RuptureRow=$f1
RuptureK=$f2
RuptureX=$f4
RupturePhase=$f5
; $f6-$fb guard area, stack uses at least FC-FF (unqualified)''');p.write_text(s)
p=D/'prep.inc';s=p.read_text().replace(' jmp TextScreen',' lda #0\n sta ENAM0\n sta ENAM1\n jmp TextScreen',1);p.write_text(s)
# add per-phase kernel code with identical last PF2 deadline as baseline normal.
def emit(n,a):return n+': byte '+','.join(f'${v&255:02x}' for v in a)+'\n'
code='''; M0/M1 share a row-dependent displacement. Player graphics and positions stay independent.
; All setup runs in existing VBLANK timer; no bank-switch during visible scanlines.
RupturePosition:
 lda #$ff
 sta RuptureRow
 lda #0
 sta ENAM0
 sta ENAM1
 lda title
 cmp #2
 beq RuptureNoPosition
 ldx map
 lda HazardRows,x
 sta RuptureRow
 lda HazardX,x
 sta RuptureX
 lda frame
 lsr
 lsr
 lsr
 and #3
 tax
 lda InitialOffset,x
 clc
 adc RuptureX
 sta RuptureX
 ldy map
 lda HazardStone,y
 beq RuptureNormalSelect
 txa
 ora #4
 tax
RuptureNormalSelect:
 lda RuptureKernelLo,x
 sta RuptureK
 lda RuptureKernelHi,x
 sta RuptureK+1
 lda #$10
 sta NUSIZ0
 lda #$30
 sta NUSIZ1
 lda RuptureX
 ldx #2
 jsr Position
 lda RuptureX
 clc
 adc #2
 ldx #3
 jsr Position
RuptureNoPosition:
 rts
RupturePrepareRows:
 lda #<KernelStart
 sta RowKLo+0
 sta RowKLo+1
 sta RowKLo+2
 sta RowKLo+3
 sta RowKLo+4
 sta RowKLo+5
 lda #>KernelStart
 sta RowKHi+0
 sta RowKHi+1
 sta RowKHi+2
 sta RowKHi+3
 sta RowKHi+4
 sta RowKHi+5
 lda Green
 sta RowColors+0
 sta RowColors+1
 sta RowColors+2
 sta RowColors+3
 sta RowColors+4
 sta RowColors+5
 ldx StoneRow
 cpx #6
 bcs RuptureNoStone
 lda StoneK
 sta RowKLo,x
 lda StoneK+1
 sta RowKHi,x
 lda StoneXMode
 sta RowColors,x
RuptureNoStone:
 ldx RuptureRow
 cpx #6
 bcs RuptureRowsDone
 lda RuptureK
 sta RowKLo,x
 lda RuptureK+1
 sta RowKHi,x
 lda Green
 sta RowColors,x
RuptureRowsDone:
 rts
'''
# branch page crossings checked against assembled listing and emulator traces.
for stone in [False,True]:
 for ph in range(4):
  n=f'Rupture{"Stone" if stone else ""}{ph}'
  code+=f'{n}Start:\n lda #$72\n sta ENAM0\n sta ENAM1\n lda (optr),y\n sta WSYNC\n jmp {n}Core\n{n}Late:\n sta HMOVE\n nop\n bit Green\n{n}Core:\n sta GRP0\n lda (hptr),y\n sta GRP1\n'
  if not stone:code+=' lda (PFLeft1Ptr),y\n sta PF1\n lda (PFLeft2Ptr),y\n sta PF2\n'
  else:code+=' lda (PFLeft2Ptr),y\n sta PF2\n lda Gray\n sta COLUPF\n'
  code+=f' lda RuptureMotion{ph},y\n sta HMM0\n sta HMM1\n lda (PFRight1Ptr),y\n'
  if stone:code+=' nop\n'
  code+=' sta PF2\n'
  if not stone:code+=' lda (PFRight2Ptr),y\n sta PF1\n'
  else:code+=' lda Green\n nop\n sta COLUPF\n'
  code+=f' dey\n bmi {n}Done\n lda (optr),y\n bit Green\n jmp {n}Late\n{n}Done:\n lda #0\n sta ENAM0\n sta ENAM1\n jmp NextRow\n'
code+=emit('HazardRows',[h//8 for h in H]+[255])+emit('HazardX',[20+16*(h%8) for h in H]+[0])+emit('HazardStone',[int(h//8==m['stone']//8) for h,m in zip(H,M)]+[0])+emit('InitialOffset',[p[2] for p in profiles]);labels=[f'Rupture{s}{p}' for s in ('','Stone') for p in range(4)]
code+='RuptureKernelLo: byte '+','.join('<'+x+'Start' for x in labels)+'\nRuptureKernelHi: byte '+','.join('>'+x+'Start' for x in labels)+'\n'
(D/'rupture.inc').write_text(code)
p=D/'bank3.inc';s=p.read_text();s=s.replace(' lda hx\n ldx #1\n jsr Position\n sta WSYNC',' lda hx\n ldx #1\n jsr Position\n jsr RupturePosition\n sta WSYNC',1);s=s.replace('StoneColorReady:\n sta StoneXMode','StoneColorReady:\n sta StoneXMode\n sta HMCLR',1)
# Precompute 6 row kernel pointers/colors in VBLANK. No late conditional branch in row setup.
s=s.replace(' sta StoneXMode\n sta HMCLR',' sta StoneXMode\n sta HMCLR\n lda #$80\n sta HMP0\n sta HMP0+1\n jsr RupturePrepareRows',1)
a=s.index(' ; All row kernels restore green');b=s.index('KernelSelected:',a)
s=s[:a]+" lda RowKLo,x\n sta RowKernel\n lda RowKHi,x\n sta RowKernel+1\n lda RowColors,x\n sta RowXColor\n"+s[b:]
s=s.replace(' ldx RowXColor\n lda (optr),y\n jmp (RowKernel)',' ldx RowXColor\n jmp (RowKernel)',1)
for name in ['Kernel','KernelStone2','KernelStone3','KernelStone3a','KernelStone4','KernelStone6']:
 # Stone6 loads mask itself after WSYNC, so entry may skip prefetch.
 s=s.replace('\n'+name+':\n','\n'+name+'Start:\n'+('' if name=='KernelStone6' else ' lda (optr),y\n')+name+':\n',1)
for part in ['<KernelStone','>KernelStone']:
 import re
 s=re.sub(r'('+re.escape(part)+r'[2346]a?)(?=[,\n])',r'\1Start',s)
# Border data fits in the former alignment gap before the two terrain pages.
a=s.index(' align 256\nSidePF:');b=s.index('\nDataEnd:',a);border=s[a+len(' align 256\n'):b]
s=s[:a]+' include "rupture.inc"\n'+s[b:]
s=s.replace('\nPosition:\n','\n align 16\nPosition:\n',1)
s=s.replace('RenderEnd:\n include "terrain_g.inc"','RenderEnd:\n'+border+'\n include "terrain_g.inc"',1)
p.write_text(s)
with (D/'build.log').open('w') as f:
 for args in [['python3','generate_logic.py'],['python3','generate_art.py'],[str(R/'kit/kit/bin/dasm'),'r3.asm','-f3','-DDAMAGE=0','-or3.bin','-lr3.lst','-sr3.sym']]:
  q=sp.run(args,cwd=D,stdout=f,stderr=sp.STDOUT);assert q.returncode==0,(args,q.returncode)
print('SHA',hashlib.sha256((D/'r3.bin').read_bytes()).hexdigest());assert (D/'r3.bin').stat().st_size==16384
