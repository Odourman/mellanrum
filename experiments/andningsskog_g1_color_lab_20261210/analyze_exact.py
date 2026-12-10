"""Independent renderer oracle using locked map geometry and editable chosen masks.
Actual raw Stella output compared at every color clock and scanline, no exclusions.
Palette values calibrated from native snapshots 01/08/14, and expected sprite origin
from the preserved G positioning convention (cell start+5, top +2)."""
from pathlib import Path
import json,hashlib,collections
import numpy as np
from PIL import Image
R=Path(__file__).resolve().parent;M=json.load(open(R/'work/locked_maps.json'));A=json.load(open(R/'work/art_g.json'));X=[16,32,48,64,96,112,128,144]
P=[((0,53,38),(61,151,60),(162,162,161),(186,186,185),(234,234,233),(186,186,185)),((94,66,13),(61,151,60),(162,162,161),(186,186,185),(234,234,233),(186,186,185)),((0,39,88),(40,121,39),(132,132,131),(162,162,161),(210,210,209),(162,162,161))]
res=[]
for m in M:
 for mode in ('normal','win'):
  p=R/'test/snapshots'/f'{m["id"]}_{mode}.png';im=np.array(Image.open(p).convert('RGB'));assert im.shape==(228,320,3) and np.array_equal(im[:,::2],im[:,1::2]);actual=im[13:205,::2];bg,tree,stone,stonewin,owl,shade=P[m['act']-1]; exp=np.zeros_like(actual);exp[:]=bg; labels=np.zeros(exp.shape[:2],np.uint8)
  for cell in m['trees']+[m['stone']]:
   row,col=divmod(cell,8);typ='stone' if cell==m['stone'] else 'tree';mask=A['terrain'][typ+('_second' if col%2 else '_first')];
   if typ=='tree' and col==5 and m['stone']==row*8+6 and row*8+4 not in m['trees']:mask=[p[:3]+'.' for p in mask]
   c=tree if typ=='tree' else stone if mode=='normal' else stonewin
   for y,pat in enumerate(mask):
    for i,b in enumerate(pat):
     if b=='#':exp[row*32+2+y,X[col]+i*4:X[col]+i*4+4]=c;labels[row*32+2+y,X[col]+i*4:X[col]+i*4+4]=1 if typ=='tree' else 2
  for cell,k,c,cl in [(m['hunter'],'Shade'+'ESWN'[m['heading']],shade,3),(m['stone'] if mode=='win' else m['owl'],'OwlMask',owl,4)]:
   row,col=divmod(cell,8)
   for y,pat in enumerate(A['sprites'][k]):
    for i,b in enumerate(pat):
     if b=='#':exp[row*32+2+y,X[col]+5+i]=c;labels[row*32+2+y,X[col]+5+i]=cl
  diff=np.any(exp!=actual,axis=2);err=np.argwhere(diff)
  r={'map':m['id'],'mode':mode,'pixel_count':192*160,'tree_pixels':int((labels==1).sum()),'visible_stone_pixels':int((labels==2).sum()),'presence_pixels':int((labels==3).sum()),'owl_pixels':int((labels==4).sum()),'diff':int(diff.sum()),'first_diff':[[int(y),int(x),exp[y,x].tolist(),actual[y,x].tolist()] for y,x in err[:8]],'capture_sha256':hashlib.sha256(p.read_bytes()).hexdigest()};res.append(r)
  if r['diff']:print(r)
print('TOTAL',len(res),{k:sum(r[k] for r in res) for k in ('pixel_count','tree_pixels','visible_stone_pixels','presence_pixels','owl_pixels','diff')});(R/'test/exact_pixel_results.json').write_text(json.dumps(res,indent=2));assert sum(r['diff'] for r in res)==0
