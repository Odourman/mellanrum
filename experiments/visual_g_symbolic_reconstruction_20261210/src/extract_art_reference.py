"""One-time recovery of editable G art from frozen ROM. Not required at build time.
The output describes bitmaps, palette profiles, and text pixels; generator never reads ROM.
"""
from pathlib import Path
import hashlib,json,sys
p=Path(sys.argv[1]); rom=p.read_bytes();assert hashlib.sha256(rom).hexdigest()=='29f7e97d9c5ad1a510530d07a1abed835b529126c5c2c6bdf3212716e882a25d'
b2,b3=rom[8192:12288],rom[12288:]
def bits(b,w=8):return ''.join('#' if b&(1<<(w-1-i)) else '.' for i in range(w))
def unpack(p0,p1,p2):return bits(p0>>4,4)[::-1]+bits(p1)+bits(p2)[::-1]
# Templates are stored with Y=29..0. Upper and lower nibbles have different silhouettes in G.
art={'schema':'visual_g_reconstructed_art_v1','terrain':{},'palettes':{},'sprites':{},'text':{}}
for name,off,shift in [('tree_first',0x220,4),('tree_second',0x240,0),('stone_first',0x280,4),('stone_second',0x2c0,0)]:art['terrain'][name]=[bits((v>>shift)&15,4) for v in b3[off:off+30][::-1]]
for i,name in enumerate(['Act1','Act2','Act3','Win1','Win2','Win3','Coda0','Coda1','Coda2','Coda3']):art['palettes'][name]=list(b3[0x700+i*32:0x71e+i*32][::-1])
for name,off in [('OwlMask',0x920),('OwlMask1',0x97e),('OwlMask2',0xa20),('ShadeE',0xa7e),('ShadeS',0xb20),('ShadeW',0xb7e),('ShadeN',0xc20)]:art['sprites'][name]=[bits(v) for v in b3[off:off+30][::-1]]
# 3 modes, 3 label bands of 5 rows. Decode actual asymmetric PF bit ordering.
for mode in range(3):
 bands=[]
 for band in range(3):
  rows=[]
  for y in range(5):
   i=mode*15+band*5+y
   rows.append(unpack(*[b2[x+i] for x in (0x700,0x72d,0x75a)])+unpack(*[b2[x+i] for x in (0x787,0x7b4,0x800)]))
  bands.append(rows)
 art['text'][['title','win','result'][mode]]=bands
art['text']['digits']=[[bits(v>>1,3) for v in b2[0x591+d*5:0x596+d*5]] for d in range(10)]
art['text']['legacy_code_label']=[bits(b2[0x659+y])+bits(b2[0x65e+y])[::-1] for y in range(5)]
Path(sys.argv[2]).write_text(json.dumps(art,indent=2)+'\n')
