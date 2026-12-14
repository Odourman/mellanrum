import json, zipfile, pathlib, glob, hashlib, collections
R=pathlib.Path(__file__).parent;S=json.load(open(R/'design/data/score.json'));P=json.load(open(R/'design/data/presence.json'));names=['AUDC0','AUDF0','AUDV0','AUDC1','AUDF1','AUDV1'];results=[]
for f in sorted(pathlib.Path('/mnt/data').glob('health-xiii-score-*.zip')):
 v,i=f.stem.rsplit('-',1);v=v.replace('health-xiii-score-','');i=int(i);room=S['rooms'][i];sha=hashlib.sha256((R/v/'r3.bin').read_bytes()).hexdigest()
 with zipfile.ZipFile(f) as z:
  assert not z.testzip();fn=next(x for x in z.namelist() if x.endswith('trace.json'));r=json.loads(z.read(fn));assert r['rom_sha256']==sha and r['room']==room['id']; assert r['exit']==0
 frames=collections.defaultdict(dict);ordered=collections.defaultdict(list)
 for e in r['events']:frames[e['frame']][e['reg']]=e['value'];ordered[e['frame']].append(e)
 n=r['n'];base=min(k for k,vs in frames.items() if 'AUDC0' in vs);age=0;bad=[];noises=0;noise1200=0;counts=collections.Counter();phasecounts=collections.Counter();phase_bad=0;age_bad=0;bg_bad=0;absent=0;clock_bad=0;quiet=0;cue=[];oldbg=None;regs={};seq=room['seq'];limit=P['durations_ticks'][i];offset=P['offsets'][i];on=P['onset_ticks'][i];stale=[]
 for j in range(n):
  q=frames[base+j];e=ordered[base+j];regs.update({k:q[k] for k in names if k in q});sub=(j+1)&7
  if sub==0:
   maxage=255 if limit is None else limit+2 if limit else 0
   if age<maxage:age+=1
   elif age==255:age=32
  t=age-on
  ph=0 if v=='music_only' or limit==0 or t<0 or limit is not None and t>=limit else 1 if t<4 or limit is not None and t>=limit-4 else P['waves'][i//5][(t+offset)%32]
  k=(t+offset)&7;phasecounts[ph]+=1
  if v!='music_only':
   c=i//5+(ph<<5)+(k<<2)+(128 if ph==3 else 0);bg=P['background_registers'][i//5][ph];phase_bad+=q.get('candidate')!=c;age_bad+=q.get('musicParity',age)!=age;bg_bad+=q.get('harmonicBeat')!=bg
   if j and q.get('COLUBK')!=oldbg:stale.append([j,q.get('COLUBK'),oldbg]);
   oldbg=bg
  # score step independent of native code: 25 frames, global continuous 1600f loop
  ix=(j//25)%64;nn,mm=seq[0][ix],seq[1][ix];p0,p1=S['pitch'][nn],S['pitch'][mm];bass=(3 if ix%8<2 else 2)-(ph==3);mel=(2 if i<10 else 1) if mm!='-' else 0;expect=[p0['AUDC'],p0['AUDF'],bass,p1['AUDC'],p1['AUDF'],mel];owner='melody' if mel else 'rest'
  if ph:
   freq,vol,gate=P['noise_profiles']['andning'][k];enabled=(ph!=1 or k in (0,1,4,6)) and sub<gate
   release=ix>0 and seq[1][ix-1]==mm and seq[1][(ix+1)%64]!=mm and j%25>=21 and ph>=2
   if enabled and (not mel or v=='Bplus' and release):expect[3:]=[8,freq,2 if ph==3 and k==3 and sub<3 else 1];owner='noise';noises+=1;noise1200+=j<1200
  counts[owner]+=1;actual=[regs.get(k,-1) for k in names];quiet+=actual[2]==0;absent+=len(set(names)&set(q))!=6
  if actual!=expect and len(bad)<20:bad.append([j,actual,expect,ph,sub,owner,q])
  if actual!=expect:counts['mismatch']+=1
  rem=50-(j+1)%50;rem=0 if (j+1)%50==0 else rem
  if q.get('musicRem')!=rem and not (rem==0 and q.get('musicRem')==0):clock_bad+=1
 result={'variant':v,'room':room['id'],'n':n,'raster':r['raster'],'sha':sha,'zip_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'counts':dict(counts),'phase_counts':dict(phasecounts),'phase_bad':phase_bad,'age_bad':age_bad,'bg_bad':bg_bad,'visible_bg_mismatch':len(stale),'bg_witness':stale[:10],'clock_bad':clock_bad,'quiet_CH0':quiet,'not_all_six_written':absent,'noise1200':noise1200,'bad':bad};results.append(result);print(v,room['id'],n,'bad',counts['mismatch'],'phase/bg',phase_bad,bg_bad,len(stale),'clock',clock_bad,'noise',noises,'raster',r['raster'],flush=True)
json.dump(results,open(R/'score_audit.json','w'),indent=2)
