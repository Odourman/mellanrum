from pathlib import Path
from PIL import Image
import numpy as np,json,re,hashlib,collections
R=Path('/mnt/data/health13/longplay_Bplus');P=Path('/mnt/data/health13/Bplus');A=json.loads((P/'art_g.json').read_text());Q=json.loads((R/'expected.json').read_text());D=json.loads(Path('/mnt/data/health13/prior/ci/inputs/FINAL_CAMPAIGN_DESIGN.json').read_text());M=json.loads((P/'locked_maps.json').read_text());mid={m['id']:i for i,m in enumerate(M)}
log=Path('/mnt/data/health13/logs/natural_Bplus.log').read_text();fr=[(int(f),int(n),s=='true') for f,n,s in re.findall(r'^(\d+) (\d+) (true|false) ',log,re.M)];assert len(fr)==len(Q),(len(fr),len(Q));out=[]
def groups(a):
 g=(a.min(2)>150)&((a.max(2)-a.min(2))<35);rows=np.flatnonzero(g.sum(1)>max(3,a.shape[1]*.015));gr=np.split(rows,np.flatnonzero(np.diff(rows)>1)+1);return g,[z for z in gr if len(z)>=4]
def readcode(a):
 g,gr=groups(a)
 if len(gr)<2:return None
 rr=gr[1];v=g[rr[0]:rr[-1]+1];cc=np.flatnonzero(v.sum(0)>0)
 if not len(cc):return None
 x0,x1=cc[0],cc[-1]+1;y0,y1=rr[0],rr[-1]+1
 if (x1-x0)/a.shape[1]<.28 or (x1-x0)/a.shape[1]>.47:return None
 yy=np.floor(y0+(np.arange(5)+.5)*(y1-y0)/5).astype(int);xx=np.floor(x0+(np.arange(15)+.5)*(x1-x0)/15).astype(int);b=g[np.ix_(yy,xx)];out=''
 for i in range(4):
  pat=b[:,i*4:i*4+3];d=[sum((pat!=np.array([[c=='#' for c in r] for r in glyph])).ravel()) for glyph in A['text']['digits']];mi=min(d)
  if mi>1 or d.count(mi)>1:return None
  out+=str(d.index(mi))
 return out
for c,(f,n,stable) in zip(Q,fr):
 p=R/f"r3_{c['label']}_single.jpg";a=np.array(Image.open(p).convert('RGB')).astype(int);h,w,_=a.shape;checks={};passed=False
 if 'pose' in c:
  chrom=a.max(2)-a.min(2)>12;rows=np.where(chrom.sum(1)>w*.65)[0]
  if len(rows):
   y0,y1=int(rows[0]),int(rows[-1]+1);scale=(y1-y0)/212;v=a[np.ix_(np.clip(np.floor(y0+(10+np.arange(192)+.5)*scale).astype(int),0,h-1),np.clip(np.floor((np.arange(160)+.5)*w/160).astype(int),0,w-1))];
   for role,cell,k in [('owl',c['pose'][0],'OwlMask'),('presence',c['pose'][1],'Shade'+'ESWN'[c['pose'][2]])]:
    row,col=divmod(cell,8);z=np.array([v[row*32+2+y,16+col*16+5+x] for y,line in enumerate(A['sprites'][k]) for x,b in enumerate(line) if b=='#']);lo=z.min(1);hi=z.max(1);rate=float(((lo>=155)&(hi-lo<80) if role=='owl' else hi<=65).mean());threshold=.60 if role=='presence' and cell==D['rooms'][mid[c['room']]]['hazard_cell'] else .90;checks[role]={'fraction':rate,'threshold':threshold,'pass':rate>=threshold}
   passed=all(x['pass'] for x in checks.values())
 elif 'code' in c:
  checks={'observed':readcode(a),'expected':c['code']};passed=checks['observed']==str(c['code'])
 elif c.get('mode')=='title':
  _,gr=groups(a);checks={'bright_groups':len(gr),'dark_fraction':float((a.max(2)<25).mean())};passed=len(gr)==1 and checks['dark_fraction']>.70
 elif c.get('mode') in ('coda','menu'):
  # Visual checkpoint only; separate exact coda trace. Native images are retained.
  checks={'color_variation':len(np.unique(a.reshape(-1,3),axis=0))};passed=checks['color_variation']>16
 out.append({**c,'frame':f,'scanlines':n,'stable':stable,'checks':checks,'pass':passed and n==262 and stable,'image_sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
print('pass',sum(x['pass'] for x in out),'/',len(out),'poses',sum(x['pass'] and 'pose' in x for x in out),'codes',sum(x['pass'] and 'code' in x for x in out));print('failures',[(x['label'],x['checks']) for x in out if not x['pass']]);(R/'verification.json').write_text(json.dumps({'rom_sha256':'79fb5737a85f2a67e71b1821536192d486f89778a8c3cb49a169dd2b1fa04b77','scope':'native Gopher GUI macro controller input only; JPEG thresholds qualified against start pose; sampled raster, not continuous; coda visuals not timing proof','cases':out},indent=2))
