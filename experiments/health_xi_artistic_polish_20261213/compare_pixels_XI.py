from pathlib import Path
import hashlib,json,shutil
import numpy as np
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parent
B=R.parent/'prior/src/coda12/overlap_pixels/sample12'; C=R/'captures/polish'; D=R/'comparison';D.mkdir(exist_ok=True);(D/'baseline_native').mkdir(exist_ok=True)
b=json.loads((B/'capture_results.json').read_text());c=json.loads((C/'capture_results.json').read_text());rows=[]; idx={(x['room'],x['kind'],tuple(x['state']),x['phase']):x for x in b['cases']};
for x in c['cases']:
 if x['kind'] not in ('initial','overlap'):continue
 k=(x['room'],x['kind'],tuple(x['state']),x['phase']);y=idx[k];p=B/'native'/y['file'];q=C/'native'/x['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==y['sha256'];assert hashlib.sha256(q.read_bytes()).hexdigest()==x['sha256'];shutil.copy2(p,D/'baseline_native'/p.name)
 a=np.asarray(Image.open(p).convert('RGB'));z=np.asarray(Image.open(q).convert('RGB'));d=np.any(a!=z,axis=2);good=np.all(a[d]==[93,18,143]) and np.all(z[d]==[41,19,153]);pairs=([{'old':[93,18,143],'new':[41,19,153],'pixels':int(d.sum())}] if d.any() and good else [] if not d.any() else [{'old':None,'new':None,'pixels':int(d.sum())}]);rows.append({'room':x['room'],'kind':x['kind'],'state':x['state'],'phase':x['phase'],'baseline':p.name,'candidate':q.name,'baseline_sha':y['sha256'],'candidate_sha':x['sha256'],'changed_pixels':int(d.sum()),'transitions':pairs,'pass':all(t['old']==[93,18,143] and t['new']==[41,19,153] for t in pairs)})
res={'baseline_sha256':b['rom_sha256'],'candidate_sha256':c['rom_sha256'],'comparisons':len(rows),'pass':sum(r['pass'] for r in rows),'changed_pixels':sum(r['changed_pixels'] for r in rows),'cases':rows};(D/'pixel_comparison.json').write_text(json.dumps(res,indent=2));print({k:v for k,v in res.items() if k!='cases'})
# Comparisons are unmodified native screenshots, presented in a labeled contact sheet.
img=Image.new('RGB',(960,3*254+44),(24,24,24));dr=ImageDraw.Draw(img);dr.text((12,8),'CODA262 vs HEALTH XI | Native Stella 6.7.1 | Same diagnostic pose',fill='white');dr.text((12,28),'Original             Palette A / polish             Difference mask',fill='white');
for i,r in enumerate([next(r for r in rows if r['room']==rm and r['kind']=='initial') for rm in ('01','06','13')]):
 a=Image.open(D/'baseline_native'/r['baseline']).convert('RGB');z=Image.open(C/'native'/r['candidate']).convert('RGB');d=np.any(np.array(a)!=np.array(z),axis=2);mask=Image.fromarray(np.uint8(d)*255).convert('RGB');y=44+i*254
 for j,p in enumerate((a,z,mask)):img.paste(p,(j*320,y+18))
 dr.text((12,y),f"Room {r['room']} | {r['changed_pixels']} changed pixels",fill='white')
img.save('/mnt/data/MELLANRUM_HEALTH_XI_COMPARISON.png')
# The screenshot sequence is diagnostic, with one initial state injection. Timing separately proven in native trace.
frames=[Image.open(C/'native'/f'death-{i:02d}.png').convert('RGB') for i in range(36)];frames.append(Image.open(C/'native/death-reload.png').convert('RGB'));frames[0].save('/mnt/data/MELLANRUM_HEALTH_XI_DEATH_SLOW.gif',save_all=True,append_images=frames[1:],duration=100,loop=0)
img=Image.new('RGB',(960,3*252+24),(24,24,24));dr=ImageDraw.Draw(img);dr.text((10,6),'Native diagnostic screenshots | death sequence (sample indices, not measured frame boundaries)',fill='white')
for j,i in enumerate((0,5,8,12,15,18,20,25,35)):
 x=j%3*320;y=j//3*252+24;dr.text((x+10,y),f'Capture {i:02}',fill='white');img.paste(frames[i],(x,y+18))
img.save('/mnt/data/MELLANRUM_HEALTH_XI_DEATH_CONTACT.png')
frames=[Image.open(C/'native'/x['file']).convert('RGB') for x in c['cases'] if x['kind']=='intrusion'];img=Image.new('RGB',(640,4*252+24),(24,24,24));dr=ImageDraw.Draw(img);dr.text((10,6),'Eight native intrusion diagnostic poses (injected effect state)',fill='white');
for j,(im,case) in enumerate(zip(frames,[x for x in c['cases'] if x['kind']=='intrusion'])):
 x=j%2*320;y=j//2*252+24;dr.text((x+10,y),case['room'],fill='white');img.paste(im,(x,y+18))
img.save('/mnt/data/MELLANRUM_HEALTH_XI_INTRUSIONS.png')
