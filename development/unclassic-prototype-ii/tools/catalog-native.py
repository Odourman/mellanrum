"""Generate a contact sheet from untouched native pixels; no synthetic game assets."""
import json,sys,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from collections import Counter
w=Path(sys.argv[1]);maps=json.loads((w/'model/maps.json').read_text())
d=w/'evidence'/'directed'/'snapshot'
M=Image.new('RGB',(1408,1176),'#111b24');D=ImageDraw.Draw(M)
fp='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold=ImageFont.truetype(fp.replace('.ttf','-Bold.ttf'),24);reg=ImageFont.truetype(fp,18)
D.text((32,28),'MELLANRUM  /  UNCLASSIC — ÅTTA KARTOR',font=bold,fill='#dce8f1')
D.text((32,63),'Oförändrade bildpunkter från Stella • lugn renderingsfas • träd, hål och Bristningen',font=reg,fill='#aabecb')
report=[]
for i,m in enumerate(maps):
 src=d/str(i)/'native-start.png'; im=Image.open(src).convert('RGB'); assert im.size==(160,228)
 frame=json.loads((src.parent/'result.json').read_text())
 p=(32+344*(i%4),105+530*(i//4))
 M.paste(im.resize((320,456),Image.Resampling.NEAREST),p)
 D.text((p[0],p[1]+466),f'{i+1:02}  {m["tag"]}   •   {m["budget"]} glid',font=reg,fill='#dce8f1')
 gray=[(x,y) for y in range(228) for x in range(160) if im.getpixel((x,y))==(132,132,131)]
 assert len(gray)==104
 bounds=[min(v[0] for v in gray),min(v[1] for v in gray),max(v[0] for v in gray),max(v[1] for v in gray)]
 assert 64<=bounds[0]<bounds[2]<=80 and 120<=bounds[1]<bounds[3]<=145
 green=(40,121,39)
 counts=[Counter(im.crop((x-8,8+r*32,x+8,36+r*32)).get_flattened_data()).get(green,0) for r in range(6) for x in (24,40,56,72,88,104,120,136)]
 report.append(dict(index=i,tag=m['tag'],rom=frame['rom'],frame=frame['frames']-1,grey_pixels=len(gray),grey_bbox=bounds,green_pixels_per_cell=counts,expected_tree_cells=m['trees'],sha256=hashlib.sha256(src.read_bytes()).hexdigest()))
out=w/'evidence'/'media';out.mkdir(exist_ok=True,parents=True)
M.save(out/'NATIVE_KARTKATALOG.png');M.save(out/'NATIVE_KARTKATALOG.pdf',resolution=140)
(out/'NATIVE_PIXELS.json').write_text(json.dumps(report,indent=2))
