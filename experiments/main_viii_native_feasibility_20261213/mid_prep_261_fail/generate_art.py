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
s='; Generated from art_g.json and locked_maps.json; do not hand-edit.\nMapPF: byte '+','.join(str(i*6) for i in range(len(M)+1))+'\nPrepXPosG: byte 24,40,56,72,104,120,136,152\n align 256\n'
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
(R/'terrain_g.inc').write_text(s)
s='; 3 clipped sprite masks per page, shared zero padding, bottom-up in ROM.\n'
for i,(name,rows) in enumerate(A['sprites'].items()):
 if i%3==0:s+=' align 256\n'+pad(32)
 s+=emit(name,[num(x) for x in rows[::-1]])+pad(32)
 if i%3==2 or i==len(A['sprites'])-1:
  ph=i//3;p=json.loads((R/'motion_profiles.json').read_text())['profiles'][ph]
  diffs=[((8-(p[j+1]-p[j]))&15)<<4 for j in range(2,31)]+[128]
  s+=emit('RuptureMotion'+str(ph),diffs[::-1])
(R/'sprites_g.inc').write_text(s)
# Fixed campaign UI: 3x5 glyphs, static bands and packed four-digit renderer.
exec((R/'generate_ui.py').read_text())
