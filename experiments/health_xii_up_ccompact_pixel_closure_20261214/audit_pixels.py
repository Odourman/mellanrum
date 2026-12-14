#!/usr/bin/env python3
from pathlib import Path
import json, hashlib, collections
import numpy as np
from PIL import Image
R=Path(__file__).resolve().parent
D=json.load(open(R/'design/design.json'));cases=json.load(open(R/'pixel_cases.json'));dirs=[R/'complete_basebuild/native',R/'complete_lab/native'];results=[]
# Calculate exact intended playfield register bit footprint in native color clocks (not broad masks).
def bitmask(data,g):return np.array([[(v>>(7-i if g in (0,2) else i))&1 for i in range(8) for _ in range(4)] for v in reversed(data)],bool)
def permitted(c):
 mask=np.zeros((228,160),bool); E=D['events'].get(c['room']);t=c['timer'];mode=c['mode']
 if not E or not t or mode in ('contact','death','won','prior'):return mask
 old=E['border_original'];new=[255]*4 if E['lock'] and t<=6 and mode!='tail' else E['border_proposed']
 for y0,values,mi in [(7,D['border_top_topdown'],0),(203,D['border_bottom_topdown'],2)]:
  for dy,v in enumerate(values):
   for g,x0 in [(0,16),(1,112)]:
    z=(v&old[mi+g])^(v&new[mi+g])
    for bit in range(8):
     if z&(1<<(7-bit if g==0 else bit)):mask[y0+dy,x0+4*bit:x0+4*bit+4]=True
 lo,hi=E['interior_timer']
 if mode!='tail' and E['lock'] and E['map']>=12 and lo<=t<=hi:
  for row in range(6):
   for g in range(4):
    o=E['original_pointers'][row][g];n=E['alternatives']['Ccompact'][row][g];
    if o!=n:mask[13+row*32:43+row*32,16+32*g:48+32*g]|=bitmask(D['masks'][o],g)^bitmask(D['masks'][n],g)
 return mask
for c in cases:
 p,q=[d/(c['label']+'.png') for d in dirs]
 assert p.exists() and q.exists(),c['label']
 x,y=[np.asarray(Image.open(f).convert('RGB')) for f in (p,q)];diff=np.any(x!=y,2); allow=np.repeat(permitted(c),2,axis=1);E=D['events'].get(c['room']); colors_ok=np.ones(diff.shape,bool)
 if E:
  g=np.array(D['colors'][str(E['act'])]['green']);b=np.array(D['colors'][str(E['act'])]['bg']);colors_ok=(np.all(x==g,2)&np.all(y==b,2))|(np.all(x==b,2)&np.all(y==g,2))
 # white debugger marker only if exact 3x3 cursor identified independently.
 mark=np.zeros(diff.shape,bool)
 for a in (x,y):
  m=np.all(a==255,2);yy,xx=np.where(m)
  if len(xx)==9 and xx.max()-xx.min()==2 and yy.max()-yy.min()==2 and xx.min()==0 and yy.min()>=216:mark|=m
 unexpected=diff&(~allow|~colors_ok); yy,xx=np.where(unexpected); results.append({'label':c['label'],'room':c['room'],'kind':c['kind'],'mode':c['mode'],'timer':c['timer'],'pixel_diff':int(diff.sum()),'allowed_diff':int((diff&allow&colors_ok).sum()),'debugger_marker_diff':int((diff&mark).sum()),'unexpected':int(unexpected.sum()),'unexpected_bounds':[int(xx.min()),int(xx.max()),int(yy.min()),int(yy.max())] if len(xx) else None,'hashes':[hashlib.sha256(f.read_bytes()).hexdigest() for f in (p,q)]})
errs=[x for x in results if x['unexpected']];out={'scope':'exact design PF bit-delta mask at native 2x color clocks; actual lossless Stella comparisons; original vs candidate same injected pose/phase; no broad cropping','count':len(results),'total_cases':len(cases),'by_kind':dict(collections.Counter(r['kind'] for r in results)),'unexpected':len(errs),'results':results};(R/'pixel_audit.json').write_text(json.dumps(out,indent=2));print('count',len(results),'unexpected',len(errs), 'diff pixels',sum(x['pixel_diff'] for x in results));print(errs[:10])
