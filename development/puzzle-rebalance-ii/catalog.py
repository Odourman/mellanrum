"""Spoiler-light screenshots from authentic Stella BGRA, not model art."""
import gzip,json,sys
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
w=Path(sys.argv[1]);out=w/'catalog';out.mkdir(exist_ok=True)
def image(b):return Image.frombytes('RGB',(160,228),b,'raw','BGRX')
def frame(d,f):
 p=w/d; step=160*228*4
 with gzip.open(p/'frames.bgra.gz','rb') as g:
  g.seek(f*step);b=g.read(step)
 j=json.loads((p/'frames.json').read_text());assert len(b)==step and j[f][0]==f
 return image(b)
def pick(d,fn):
 for x in json.loads((w/d/'frames.json').read_text()):
  if fn(x,bytes.fromhex(x[2])):return x[0]
 raise ValueError(d)
tiles=[]
for r in range(1,16):
 b=(w/'campaign'/f'room-{r:02}.bgra').read_bytes();tiles.append((f'Rum {r:02}',image(b)))
tiles.append(('Titelskärm',frame('side/coda-new',5)))
for j in range(3):
 f=pick('side/coda-new',lambda x,r:r[0x26]==2 and x[0]>=8572+(50,260,660)[j])
 tiles.append((f'Coda {j+1}',frame('side/coda-new',f)))
b=json.loads((w/'side/budget14.json').read_text())
for title,k in [('Glidvarning','P2'),('Budgetkollaps','collapse'),('Samma rum, full budget','restart')]:
 tiles.append((title,frame('side/budget14',b[k])))
for rn in (11,14):
 f=pick('side/coda-new',lambda x,r:r[5]==rn-1 and r[0x26]==0 and 4<=r[0x2d]<=12)
 tiles.append((f'P2-intrång, rum {rn:02}',frame('side/coda-new',f)))
tiles.append(('Bristningen: kontakt',frame('side/fatal14',int((w/'side/fatal14.json').read_text())-12)))
for j in range(4):
 d=f'fri/new-{j}'
 f=pick(d,lambda x,r:x[0]>=135 and r[0x39] in range(10,14))
 tiles.append((f'FRI SKOG, miljö {j+1}',frame(d,f)))
for i,(title,im) in enumerate(tiles,1):im.save(out/f'{i:02}.png')
def font(name,size):return ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/{name}.ttf',size)
pages=[]
for n,i in enumerate(range(0,len(tiles),6),1):
 page=Image.new('RGB',(1080,1210),'#111815');draw=ImageDraw.Draw(page)
 draw.text((40,26),'MELLANRUM',font=font('DejaVuSans-Bold',38),fill='#e5eadc')
 draw.text((41,80),'PUZZLE REBALANCE II   /   BILDER FRÅN STELLA',font=font('DejaVuSans',18),fill='#a5bba8')
 for j,(label,im) in enumerate(tiles[i:i+6]):
  x=40+(j%3)*340;y=131+(j//3)*505
  draw.text((x,y),label,font=font('DejaVuSans',21),fill='#e5eadc')
  page.paste(im.resize((320,456),resample=Image.Resampling.NEAREST),(x,y+32))
 draw.text((42,1170),f'NTSC F6   /   d9f851101a209e43   /   {n}',font=font('DejaVuSans',16),fill='#a5bba8')
 pages.append(page)
pages[0].save(out/'MELLANRUM_REBALANCE_II_BILDKATALOG.pdf',save_all=True,append_images=pages[1:],resolution=122)
pages[0].resize((540,605)).save(out/'preview.png')
