import json,collections,hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R=Path(__file__).parent; D=json.load(open(R/'reference/design/design.json')); P=json.load(open(R/'design/data/presence.json')); M=json.load(open(R/'Bplus_v4/locked_maps.json')); I={m['id']:i for i,m in enumerate(M)}
# Stella NTSC RGB mapping measured by isolated full-background captures; no tolerance.
RGB={0xb2:(18,87,66),0x72:(41,19,153),0xa2:(18,69,116),0x82:(18,19,157),0x92:(18,49,147),0x94:(36,76,167),0x84:(36,40,176),0x64:(114,39,164)}
files={f.stem:f for f in (R/'captures_v6').glob('*/native/*.png')}; out=[]
for src in ['protected755.json','cosmetic_cases.json']:
 for c in json.load(open(R/src)):
  ref=R/'reference'/('expanded_lab' if c['source']=='expanded_cases.json' else 'complete_lab')/'native'/(c.get('base_label',c['label'])+'.png');p=files.get(c['label']);assert p and ref.exists(),(c['label'],ref)
  x=np.array(Image.open(ref).convert('RGB')); y=np.array(Image.open(p).convert('RGB')); e=x.copy();act=I[c['room']]//5; ph=c.get('effective_phase',0); masks=P['border_masks_TL_TR_BL_BR'].get(c['room'],[255]*4)
  if ph:
   old=np.array(RGB[P['background_registers'][act][0]]);new=np.array(RGB[P['background_registers'][act][ph]]);e[np.all(x==old,axis=2)]=new
   if ph==3 and c['timer']==0:
    for y0,values,mi in [(7,D['border_top_topdown'],0),(203,D['border_bottom_topdown'],2)]:
     for dy,v in enumerate(values):
      for g,x0 in [(0,16),(1,112)]:
       for bit in range(8):
        if v&(~masks[mi+g])&(1<<(7-bit if g==0 else bit)):
         e[y0+dy,2*(x0+4*bit):2*(x0+4*bit+4)]=new
  bad=np.any(e!=y,2); yy,xx=np.where(bad);out.append({'label':c['label'],'ref':str(ref.relative_to(R)),'candidate':str(p.relative_to(R)),'phase':ph,'pass':not bad.any(),'unexpected_pixels':int(bad.sum()),'bounds':[int(xx.min()),int(xx.max()),int(yy.min()),int(yy.max())] if len(xx) else None,'changed_pixels':int(np.any(x!=y,2).sum()),'sha256':[hashlib.sha256(z.read_bytes()).hexdigest() for z in [ref,p]]})
(R/'pixel_audit_v6.json').write_text(json.dumps(out,indent=2));print('count',len(out),'pass',sum(x['pass'] for x in out),'protected',sum(x['pass'] for x in out[:755]),'cosmetic',sum(x['pass'] for x in out[755:]));print([(x['label'],x['unexpected_pixels'],x['bounds']) for x in out if not x['pass']][:30])
