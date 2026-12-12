from pathlib import Path
import json,collections,numpy as np
from PIL import Image,ImageDraw
R=Path(__file__).parent;M=json.loads((R/'base/work/locked_maps.json').read_text());tags=['A','B','C','C2'];res={}; native=R/'screens_1x';native.mkdir(exist_ok=True)
for tag in tags:
 art=json.loads((R/f'builds/{tag}/art_g.json').read_text());dest=native/tag;dest.mkdir(exist_ok=True);rows=[]
 for m in M:
  mid=m['id'];p=R/f'runs/{tag}/capture/control_stella/screens/{mid}-start-native.png'
  if not p.exists():continue
  q=np.array(Image.open(p).convert('RGB'));assert q.shape==(228,320,3) and np.array_equal(q[:,::2],q[:,1::2]);a=q[1:213,::2];assert a.shape==(212,160,3)
  Image.fromarray(a).save(dest/(mid+'.png'))
  # Native chroma/luminance: green PF color sampled from known green terrain at center of lit pixels; distinct bg.
  expected=np.zeros((192,128),bool);typ=np.zeros((192,128),np.uint8)
  for cell in m['trees']+[m['stone']]:
   r,c=divmod(cell,8);k='stone' if cell==m['stone'] else 'tree';mask=art['terrain'][k+('_second' if c%2 else '_first')];
   if k=='tree' and c==5 and m['stone']==r*8+6 and r*8+4 not in m['trees']:mask=[p[:3]+'.' for p in mask]
   t=np.repeat(np.array([[ch=='#' for ch in p] for p in mask]),4,axis=1);expected[r*32+2:r*32+32,c*16:c*16+16]=t;typ[r*32+2:r*32+32,c*16:c*16+16]=t*(1 if k=='tree' else 2)
  field=a[10:202,16:144];samples=field[typ==1]; colors=collections.Counter(map(tuple,samples));green=colors.most_common(1)[0][0]; gray=collections.Counter(map(tuple,field[typ==2])).most_common(1)[0][0];assert green[1]>green[0] and green[1]>green[2] and max(gray)-min(gray)<=5
  g=np.all(a==green,axis=2);s=np.all(a==gray,axis=2);tt=ts=st=vert=0;T=set(m['trees']);z=m['stone']
  for c in T:
   r,col=divmod(c,8);y=slice(10+r*32,10+r*32+32);x=16+col*16
   if col<7 and c+1 in T:tt+=int((g[y,x+15]&g[y,x+16]).sum())
   if col==0:ts+=int((g[y,15]&g[y,16]).sum())
   if col==7:ts+=int((g[y,143]&g[y,144]).sum())
   if col<7 and c+1==z:st+=int((g[y,x+15]&s[y,x+16]).sum())
   if col>0 and c-1==z:st+=int((s[y,x-1]&g[y,x]).sum())
   if c+8 in T:vert+=int((g[10+r*32+31,x:x+16]&g[10+r*32+32,x:x+16]).sum())
  obs=g[10:202,16:144];ost=s[10:202,16:144];result={'map':mid,'tree_tree':tt,'tree_side':ts,'tree_stone':st,'tree_vertical':vert,'green':list(map(int,green)),'gray':list(map(int,gray)),'expected_tree_pixels':int((typ==1).sum()),'expected_stone_pixels':int((typ==2).sum()),'tree_missing':int(((typ==1)&~obs).sum()),'stone_missing':int(((typ==2)&~ost).sum()),'false_green':int((obs&(typ!=1)).sum()),'false_gray':int((ost&(typ!=2)).sum()),'green_count':int(g.sum()),'outer_green_count':int(g.sum()-obs.sum())};rows.append(result)
 res[tag]={'maps':len(rows),'sum':{k:sum(r[k] for r in rows) for k in ['tree_tree','tree_side','tree_stone','tree_vertical','expected_tree_pixels','expected_stone_pixels','tree_missing','stone_missing','false_green','false_gray','green_count','outer_green_count']},'per_map':rows};print(tag,res[tag]['maps'],res[tag]['sum'])
(R/'pixel_report.json').write_text(json.dumps(res,indent=2)+'\n')
# aspect-correct as Stella itself outputs 320x212 (2:1 per color clock).
sel=[m['id'] for m in M if all((native/tag/(m['id']+'.png')).exists() for tag in tags)]
if sel:
 sheet=Image.new('RGB',(1280,len(sel)*236),'#171b20');d=ImageDraw.Draw(sheet)
 for i,mid in enumerate(sel):
  for j,tag in enumerate(tags):
   a=Image.open(native/tag/(mid+'.png'));sheet.paste(a.resize((320,212),Image.Resampling.NEAREST),(j*320,i*236+22));d.text((j*320+6,i*236+4),f'{tag}   room {mid}',fill='white')
 sheet.save(R/'comparison_all.png')
