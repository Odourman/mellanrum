from pathlib import Path
from PIL import Image
import numpy as np,json,re,subprocess as sp,hashlib,shutil,wave,zipfile
R=Path(__file__).parent.resolve();D=R/'longplay_Bplus';O=R/'media';O.mkdir(exist_ok=True);C=O/'clips';C.mkdir(exist_ok=True)
V=next(D.glob('video*.mp4'));W=next(D.glob('audio*.wav')); sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(V)]));print('probe',[(s['codec_type'],s.get('duration'),s.get('nb_frames')) for s in info['streams']],flush=True);sp.run(['ffmpeg','-v','error','-i',str(V),'-f','null','-'],check=True)
b=sp.check_output(['ffmpeg','-v','error','-i',str(V),'-vf','scale=80:60','-f','rawvideo','-pix_fmt','rgb24','-']);a=np.frombuffer(b,dtype=np.uint8).reshape(-1,60,80,3);E=json.load(open(D/'expected.json'));L=[x['label'] for x in E];fr=[int(x) for x in re.findall(r'^(\d+) 262 true ',(R/'logs/natural_Bplus.log').read_text(),re.M)];assert len(fr)==len(L),(len(fr),len(L));
def locate(label):
 i=L.index(label);f=fr[i];approx=round(f*len(a)/(fr[-1]+39));target=np.array(Image.open(D/f'r3_{label}_single.jpg').convert('RGB').resize((80,60),Image.Resampling.BILINEAR),dtype=np.int16);lo=max(0,approx-200);hi=min(len(a),approx+200);scores=np.abs(a[lo:hi].astype(np.int16)-target).mean(axis=(1,2,3));best=np.flatnonzero(scores<=scores.min()+0.1);k=lo+int(best[np.argmin(abs(lo+best-approx))]);return k,float(scores[k-lo]),f,approx
rows=[]
rooms=[e['room'] for e in E if e['label'].endswith('_start') and 'room' in e];assert len(rooms)==15,rooms
for i,room in enumerate(rooms):
 first=f'{room}_start'; last=f'{room}_code' if room!='15B' else '15B_coda_entry'; start=locate(first);end=locate(last);l=max(0,start[0]-12);r=max(l+60,end[0]+15);r=min(len(a),r);out=C/f'{room}_natural.mp4';sp.run(['ffmpeg','-v','error','-y','-ss',str(l/60),'-i',str(V),'-t',str((r-l)/60),'-vf','scale=320:240:flags=neighbor','-c:v','libx264','-preset','ultrafast','-crf','20','-c:a','aac','-b:a','96k',str(out)],check=True);rows.append({'room':room,'type':'room excerpt','start':start,'end':end,'duration':(r-l)/60,'sha256':sha(out),'file':out.name})
# Legacy eight event trigger excerpts, actual controller macro and matching checkpoint frames.
w=json.load(open(R/'prior/ci/results/witnesses.json'));q=json.load(open(R/'prior/ci/results/oracle_states.json'));d=json.load(open(R/'prior/ci/inputs/FINAL_CAMPAIGN_DESIGN.json'))
for i,r in enumerate(w['initial']):
 e=d['rooms'][i]['intrusion'];
 if not e:continue
 s=r['state'];st={tuple(x['state']):x for x in q[r['room']]};j0=None
 for j,dr in enumerate(r['optimal']):
  x=st[tuple(s)]['edges']['ESWN'.index(dr)];s=x['to']
  if not x['win'] and ((e['trigger']=='settled_count' and j+1>=e['threshold']) or (e['trigger']=='prewin_deflection' and x['deflection'])):j0=j+1;break
 if j0 is None:continue
 room=r['room'];prev=room+'_start' if j0==1 else f'{room}_move{j0-1}';post=f'{room}_move{j0}';start=locate(prev);end=locate(post);l=max(0,start[0]-24);rr=min(len(a),max(l+150,end[0]+36));out=C/f'{room}_short_event.mp4';sp.run(['ffmpeg','-v','error','-y','-ss',str(l/60),'-i',str(V),'-t',str((rr-l)/60),'-vf','scale=320:240:flags=neighbor','-c:v','libx264','-preset','ultrafast','-crf','20','-c:a','aac','-b:a','96k',str(out)],check=True);rows.append({'room':room,'type':'old event, new score and sustained color context','start':start,'end':end,'duration':(rr-l)/60,'sha256':sha(out),'file':out.name})
json.dump({'source':str(V),'source_sha256':sha(V),'rom_sha256':'79fb5737a85f2a67e71b1821536192d486f89778a8c3cb49a169dd2b1fa04b77','approximate_alignment':True,'clips':rows},open(C/'manifest.json','w'),indent=2)
for n in ['MELLANRUM_HEALTH_XIII_BPLUS_LONGPLAY.mp4','MELLANRUM_HEALTH_XIII_BPLUS_TIA.wav']:
 p=V if n.endswith('mp4') else W;shutil.copy2(p,R.parent/n)
with zipfile.ZipFile(R.parent/'MELLANRUM_HEALTH_XIII_NATIVE_ROOM_AND_EVENT_CLIPS.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in C.iterdir():z.write(p,p.name)
with wave.open(str(W)) as w:sr=w.getframerate();n=w.getnframes();x=np.frombuffer(w.readframes(n),dtype='<i2').astype(float);wav={'samples':n,'rate':sr,'duration':n/sr,'peak':float(np.max(abs(x))),'rms':float(np.sqrt(np.mean(x*x))),'sha256':sha(W)}
res={'rom_sha256':'79fb5737a85f2a67e71b1821536192d486f89778a8c3cb49a169dd2b1fa04b77','video_sha256':sha(V),'decode_pass':True,'video_frames':len(a),'visible_diversity_frames':int(np.sum((a.max((1,2,3)).astype(int)-a.min((1,2,3)).astype(int))>20)),'wav':wav,'ffprobe':info,'macro_sha256':sha(D/'campaign.macro'),'checkpoints':len(fr),'clips':len(rows)};json.dump(res,open(O/'media_result.json','w'),indent=2);print('media',res['video_frames'],len(rows),wav,flush=True)
