"""Generate G's editable terrain/sprite/text data from art_g.json and exact R3 maps.
No reference ROM, delta patching or external package required. Address layout is intentional.
"""
import json, hashlib
from pathlib import Path
R=Path(__file__).resolve().parent
A=json.loads((R/'art_g.json').read_text()); M=json.loads((R/'locked_maps.json').read_text())
def num(s):return int(s.replace('#','1').replace('.','0'),2)
def reverse(v):return int(f'{v:08b}'[::-1],2)
def emit(name,vals):
 vals=list(vals);return name+':\n'+''.join(' byte '+','.join(f'${v:02x}' for v in vals[i:i+16])+'\n' for i in range(0,len(vals),16))
def refs(name,vals):return name+':\n'+''.join(' byte '+','.join(vals[i:i+8])+'\n' for i in range(0,len(vals),8))
def pad(n):return f' ds {n},0\n' if n else ''
# PF1 bits are high-to-low; PF2 bits reverse. Two adjacent cells form one register.
# Template order fixed by original pointer layout (32-byte strides, page-safe Y=0..29).
T=A['terrain'];tf=[num(x)<<4 for x in T['tree_first'][::-1]];ts=[num(x) for x in T['tree_second'][::-1]];sf=[num(x)<<4 for x in T['stone_first'][::-1]];ss=[num(x) for x in T['stone_second'][::-1]]
Z=[0]*30; pair=lambda a,b:[x|y for x,y in zip(a,b)]
keys=['Blank','TreeFirst','TreeSecond','TwoTrees','StoneFirst','StoneFirstTreeSecond','StoneSecond','TreeFirstStoneSecond']
patterns=[Z,tf,ts,pair(tf,ts),sf,pair(sf,ts),ss,pair(tf,ss)]
s='; Generated from art_g.json and locked_maps.json; do not hand-edit.\nMapPF: byte '+','.join(str(i*6) for i in range(24))+'\nPrepXPosG: byte 24,40,56,72,104,120,136,152\n align 256\n'
for prefix, rev in [('Normal',False),('Reverse',True)]:
 for i,(key,v) in enumerate(zip(keys,patterns)):
  # The normal TS slot is unused by every locked map. Reuse it for the
  # column-5 tree touching a column-6 stone in 12/12B, retaining all 30 lines.
  if not rev and i==7:key='TreeSecondEdgeGap';v=[x&0x0e for x in ts]
  s+=emit('Terrain'+prefix+key,[reverse(x) if rev else x for x in v])+pad(2)
for i,name in enumerate(['PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo']):
 prefix='Reverse' if i%2 else 'Normal'; table=[]
 for m in M+[{'trees':[],'stone':-1}]:
  for row in range(6):
   def kind(cell):return 'S' if cell==m['stone'] else 'T' if cell in m['trees'] else '.'
   a,b=kind(row*8+2*i),kind(row*8+2*i+1)
   index={('.','.'):0,('T','.'):1,('.','T'):2,('T','T'):3,('S','.'):4,('S','T'):5,('.','S'):6,('T','S'):7}[(a,b)]
   if prefix=='Normal':assert index!=7, 'normal TS template not available in G1'
   if i==2 and m['stone']==row*8+6 and (a,b)==('.','T'):
    table.append('<TerrainNormalTreeSecondEdgeGap')
   else:table.append('<Terrain'+prefix+keys[index])
 s+=refs(name,table)
# Preserve original page padding and ten 32-byte color ramps.
s+=' align 256\n'
for name,arr in A['palettes'].items():s+=emit('Color'+name,arr[::-1])+pad(2)
s+=refs('ColorProfileLo',['<Color'+k for k in A['palettes']])+refs('ColorProfileHi',['>Color'+k for k in A['palettes']]);(R/'terrain_g.inc').write_text(s)
s='; Generated from recovered editable sprite bitmaps, bottom-up in ROM.\n align 256\n'
for i,(name,rows) in enumerate(A['sprites'].items()):
 if i in (2,4,6):s+=' align 256\n'
 s+=pad(32)+emit(name,[num(x) for x in rows[::-1]])+pad(32)
(R/'sprites_g.inc').write_text(s)
# Glyph low, high, reverse, reverse high. Original glyph nibble uses left-aligned 3 pixels.
glyph=[num(row)<<1 for digit in A['text']['digits'] for row in digit]
s='; Generated 3x5 glyphs, static text and packed BCD lookup tables.\n'+emit('Glyph',glyph)+emit('GlyphHigh',[v<<4 for v in glyph])+emit('GlyphReverse',[reverse(v)>>4 for v in glyph])+emit('GlyphRevHigh',[reverse(v) for v in glyph]);legacy=A['text']['legacy_code_label'];s+=emit('CodeL1',[num(x[:8]) for x in legacy])+emit('CodeL2',[num(x[8:][::-1]) for x in legacy])
def pack(x):return [num(x[:4][::-1])<<4,num(x[4:12]),num(x[12:20][::-1])]
rows=[pack(row[:20])+pack(row[20:]) for mode in ('title','win','result') for band in A['text'][mode] for row in band]
s+=' align 256\n'
for i,name in enumerate(['LabelL0','LabelL1','LabelL2','LabelR0','LabelR1','LabelR2']):
 if i==5:s+=' align 256\n'
 s+=emit(name,[r[i] for r in rows])
s+=' align 256\n';bcd=lambda n:int(f'{n%100:02d}',16)
s+=emit('LowBCD0',[bcd(x) for x in range(256)])+emit('LowBCD1',[bcd(x//100) for x in range(256)])+emit('HighBCD0',[bcd(x*256) for x in range(59)])+emit('HighBCD1',[bcd(x*256//100) for x in range(59)])+emit('HighBCD2',[bcd(x*256//10000) for x in range(59)])
(R/'text_data_g.inc').write_text(s)
