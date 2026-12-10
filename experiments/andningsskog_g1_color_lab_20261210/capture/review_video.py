"""Decode every encoded frame, classify dominant RGB and count frame changes; not TIA native pixel oracle."""
import sys,subprocess as sp,numpy as np,json,wave,hashlib,collections
from pathlib import Path
v=Path(sys.argv[1]); w=Path(sys.argv[2]); output=Path(sys.argv[3]); W,H=160,120
p=sp.Popen(['ffmpeg','-v','error','-i',str(v),'-vf',f'scale={W}:{H}:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
frames=0; dom=collections.Counter(); changed=0; dark=0; text=0; previous=None; rows=[]
while True:
 b=p.stdout.read(W*H*3)
 if not b:break
 assert len(b)==W*H*3
 a=np.frombuffer(b,dtype=np.uint8).reshape(H,W,3); center=a[5:-8,4:-4]; bg=tuple(map(int,np.median(center.reshape(-1,3),axis=0))); q=tuple((x//16)*16 for x in bg);dom[q]+=1
 white=int(np.sum(np.min(center,axis=2)>180)); black=int(np.sum(np.max(center,axis=2)<12)); diff=int(np.count_nonzero(np.any(a!=previous,axis=2))) if previous is not None else 0; changed+=int(diff>0);dark+=int(black>center.shape[0]*center.shape[1]*.99 and white==0);text+=int(max(bg)<25 and white>150)
 rows.append([frames,*bg,white,black,diff]);previous=a.copy();frames+=1
assert p.wait()==0
with wave.open(str(w),'rb') as f:
 rate=f.getframerate();n=f.getnframes();ch=f.getnchannels();width=f.getsampwidth();a=np.frombuffer(f.readframes(n),dtype='<i2').astype(np.int32)
result={'video':v.name,'video_sha256':hashlib.sha256(v.read_bytes()).hexdigest(),'frames_decoded':frames,'dominant_rgb_quantized':{str(k):x for k,x in dom.most_common()},'changed_frames':changed,'near_black_frames':dark,'text_like_frames':text,'source_wav':w.name,'source_audio_samples':n,'sample_rate':rate,'channels':ch,'sample_width':width,'peak':int(abs(a).max()),'clipped':int((abs(a)>=32767).sum()),'rms':float(np.sqrt(np.mean(a.astype(float)**2))),'scope':'Every encoded frame decoded and sampled RGB; heuristic screening, not pixel-exact all-transient or human review. WAV is original full capture even for edited short video.'}
output.write_text(json.dumps(result,indent=2));np.savetxt(output.with_suffix('.csv'),np.array(rows),fmt='%d',delimiter=',',header='frame,bg_r,bg_g,bg_b,bright_pixels,dark_pixels,changed_pixels',comments='');print(json.dumps(result,indent=2))
