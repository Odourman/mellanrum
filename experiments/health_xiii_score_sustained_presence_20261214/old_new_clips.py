from pathlib import Path
import subprocess as sp,json,re,hashlib,zipfile,numpy as np
from PIL import Image
R=Path(__file__).parent.resolve();P=R/'prior/video';D=R/'media/clips';old=next(P.glob('video*.mp4'));new=next((R/'longplay_Bplus').glob('video*.mp4'));cases=json.load(open(D/'manifest.json')); rows=[]
A=json.load(open(P/'expected.json'));L=[x['label'] for x in A];f=[int(x) for x in re.findall(r'^(\d+) 262 true ',(P/'run.log').read_text(),re.M)];a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(old),'-vf','scale=80:60','-pix_fmt','rgb24','-f','rawvideo','-']),dtype=np.uint8).reshape(-1,60,80,3)
for row in cases['clips']:
 if not row['type'].startswith('old event'):continue
 # row.start/end record new checkpoint exact label via frame lookup from the matching ordered input macro.
 nlog=[int(x) for x in re.findall(r'^(\d+) 262 true ',(R/'logs/natural_Bplus.log').read_text(),re.M)];i=nlog.index(row['start'][2]); label=L[i];target=np.array(Image.open(P/f'r3_{label}_single.jpg').convert('RGB').resize((80,60),Image.Resampling.BILINEAR),dtype=np.int16);approx=round(f[i]*len(a)/(f[-1]+39));lo=max(0,approx-200);hi=min(len(a),approx+200);scores=np.abs(a[lo:hi].astype(np.int16)-target).mean(axis=(1,2,3));best=np.flatnonzero(scores<=scores.min()+0.1);k=lo+int(best[np.argmin(abs(lo+best-approx))]);start0=max(0,k-24);start1=max(0,row['start'][0]-24);out=D/(row['room']+'_OLD_VS_BPLUS.mp4');dur=row['duration'];
 sp.run(['ffmpeg','-v','error','-y','-ss',str(start0/60),'-i',str(old),'-ss',str(start1/60),'-i',str(new),'-t',str(dur),'-filter_complex','[0:v]scale=320:240:flags=neighbor,setsar=1,pad=320:260:0:20:color=black,drawtext=text=Frozen UP-Ccompact:fontcolor=white:fontsize=12:x=4:y=3[a];[1:v]crop=234:184:104:88,scale=320:240:flags=neighbor,setsar=1,pad=320:260:0:20:color=black,drawtext=text=HEALTH XIII Bplus:fontcolor=white:fontsize=12:x=4:y=3[b];[a][b]hstack=inputs=2[v]','-map','[v]','-map','1:a:0','-c:v','libx264','-preset','ultrafast','-crf','20','-c:a','aac','-b:a','96k',str(out)],check=True);rows.append({'file':out.name,'room':row['room'],'checkpoint':label,'old_mux_start':start0,'new_mux_start':start1,'duration':dur,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'scope':'Actual archived frozen UP-Ccompact versus actual new B+; approximate checkpoint alignment; B+ native audio; right-hand display crop only, not pixel oracle'})
json.dump({'old_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'new_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'clips':rows},open(D/'old_new_manifest.json','w'),indent=2)
with zipfile.ZipFile(R.parent/'MELLANRUM_HEALTH_XIII_NATIVE_ROOM_AND_EVENT_CLIPS.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in D.iterdir():z.write(p,p.name)
print('old/new',len(rows))
