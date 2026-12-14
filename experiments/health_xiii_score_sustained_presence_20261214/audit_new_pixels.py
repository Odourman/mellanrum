import json,glob,pathlib,collections,numpy as np,hashlib
from PIL import Image
R=pathlib.Path(__file__).parent;P=json.load(open(R/'design/data/presence.json'));M=json.load(open(R/'base/locked_maps.json'));idx={v['id']:i for i,v in enumerate(M)};D=json.load(open(R/'prior/design/design.json'));D['colors']['1']={'bg':[18,87,66],'green':[61,151,60]};base={p.stem:p for sub in ('complete_lab','expanded_lab') for p in (R/'prior'/sub/'native').glob('*.png')};assert len(base)==755
colors={}; rows=[];n=0;bad=[];files=[]
for f in glob.glob(str(R/'pix_final*/results.json')):
 try:z=json.load(open(f))
 except:continue
 assert z['rom_sha256']==hashlib.sha256((R/'Bplus/r3.bin').read_bytes()).hexdigest()
 for c in z['cases']:
  pp=pathlib.Path(f).parent/'native'/(c['label']+'.png');a=np.array(Image.open(base[c.get('baseline_label',c['label'])]).convert('RGB'));b=np.array(Image.open(pp).convert('RGB'));ph=c.get('wave_phase',0);i=idx[c['room']];rgb=tuple(D['colors'][str(i//5+1)]['bg']);reg=P['background_registers'][i//5][ph];
  if ph:
   # independent calibration sample: pure original background pixel positions in central field; never border or changed mask.
   orig=a[20:190,16:304];cand=b[20:190,16:304];vals,cnts=np.unique(cand[np.all(orig==rgb,2)],axis=0,return_counts=True);colors.setdefault(reg,[]).append((c['label'],tuple(map(int,vals[cnts.argmax()])),int(cnts.max()),len(vals)))
  files.append((c,pp))
cal={k:collections.Counter(q[1] for q in v).most_common(1)[0][0] for k,v in colors.items()};print('Native register palette:',{hex(k):v for k,v in cal.items()},flush=True)
for c,pp in files:
 a=np.array(Image.open(base[c.get('baseline_label',c['label'])]).convert('RGB'));b=np.array(Image.open(pp).convert('RGB'));ph=c.get('wave_phase',0);i=idx[c['room']];rgb=np.array(D['colors'][str(i//5+1)]['bg']);green=np.array(D['colors'][str(i//5+1)]['green']);reg=P['background_registers'][i//5][ph];exp=a.copy();mask=np.zeros(a.shape[:2],bool)
 if ph:
  new=np.array(cal[reg]);exp[np.all(a==rgb,2)]=new
  if ph==3:
   # The immutable GRAPHICS/AUDIO III generator defines actual exact edge pixels from its archived ordinary/peak images, including old latch effects.
   donors={2:(5,0),3:(7,1),4:(5,2),6:(7,2),8:(9,0)}
   if c['room'] in P['border_masks_TL_TR_BL_BR']:
    donor,which=donors.get(i,(i,None));rid=M[donor]['id'];k=c['phase'];ref=R/'design/reference';orig=np.array(Image.open(ref/f'{rid}_ordinary_{k}.png').convert('RGB'));peak=np.array(Image.open(ref/f'{rid}_peak_{k}.png').convert('RGB'));bg0=np.array(D['colors'][str(donor//5+1)]['bg']);yy,xx=np.ogrid[:228,:320];mask=np.any(orig!=peak,axis=2)&np.all(peak==bg0,axis=2)&((yy<13)|((yy>=203)&(yy<213)))
    if which is not None:mask&=((yy<13) if which<2 else (yy>=203))&((xx<160) if which%2==0 else (xx>=160))
   exp[mask&np.all(a==green,2)]=new
 diff=np.any(exp!=b,2);yy,xx=np.where(diff);rows.append({'label':c['label'],'room':c['room'],'phase':ph,'unexpected':int(diff.sum()),'intended_pixel_changes':int(np.any(exp!=a,2).sum()),'bounds':([int(xx.min()),int(xx.max()),int(yy.min()),int(yy.max())] if len(xx) else None),'capture_sha256':hashlib.sha256(pp.read_bytes()).hexdigest(),'baseline_sha256':hashlib.sha256(base[c.get('baseline_label',c['label'])].read_bytes()).hexdigest()})
for k in (0,1,2,3):
 a=[r for r in rows if r['phase']==k];bad=[r for r in a if r['unexpected']];print(k,len(a),'failed',len(bad),'unexpected pixels',sum(r['unexpected'] for r in bad),bad[:4],flush=True)
json.dump({'rom_sha256':hashlib.sha256((R/'Bplus/r3.bin').read_bytes()).hexdigest(),'palette':{hex(k):v for k,v in cal.items()},'calibration_counts':{hex(k):dict((str(q),n) for q,n in collections.Counter(z[1] for z in v).items()) for k,v in colors.items()},'count':len(rows),'rows':rows},open(R/'pixel_audit.json','w'),indent=2)
