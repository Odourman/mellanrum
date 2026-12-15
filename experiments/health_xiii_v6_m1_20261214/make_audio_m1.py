import json,re,wave,pathlib,subprocess,hashlib,zipfile,numpy as np
R=pathlib.Path(__file__).parent;O=R/'audio_pairs';O.mkdir(exist_ok=True);data={}
for v in ['V6','M1']:
 p=R/f'listen_{v}';wv=next(p.glob('*.wav'));w=wave.open(str(wv));marks=json.load(open(p/'marks.json'));f=[int(x) for x in re.findall(r'^(\d+) 262 true',(p/'run.log').read_text(),re.M)];assert len(marks)==len(f)==32
 end=int(re.search(r'PanelPowerOff, , (\d+),',next(p.glob('recording*')).read_text())[1]);data[v]={'w':w,'wv':wv,'frames':dict(zip(marks,f)),'end':end,'ratio':w.getnframes()/end}
rows=[]
for room in ['01','02','03','04','05','06','07B','08','09','10B','11B','12','13','14B','15B']:
 # Common absolute frame window of two real controller-only idle segments, 20-frame edges excluded.
 lo=max(d['frames'][room+'_start'] for d in data.values())+20;hi=min(d['frames'][room+'_listen_end'] for d in data.values())-20;assert hi-lo>=300
 for v,d in data.items():
  w=d['w'];start=round(lo*d['ratio']);end=round(hi*d['ratio']);w.setpos(start);pcm=w.readframes(end-start);assert len(pcm)==(end-start)*2
  out=O/f'{room}_{v}.flac';subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(w.getframerate()),'-ac','1','-i','-','-c:a','flac',str(out)],input=pcm,check=True);decoded=subprocess.check_output(['ffmpeg','-v','error','-i',str(out),'-f','s16le','-acodec','pcm_s16le','-']);assert pcm==decoded
  x=np.frombuffer(pcm,dtype='<i2').astype(float);rows.append({'room':room,'variant':v,'nominal_absolute_native_frames':[lo,hi],'actual_room_start_checkpoint':d['frames'][room+'_start'],'actual_room_wait_end_checkpoint':d['frames'][room+'_listen_end'],'estimated_source_samples':[start,end],'sample_rate':w.getframerate(),'samples':len(x),'duration_s':len(x)/w.getframerate(),'rms':float(np.sqrt(np.mean(x*x))),'peak':int(abs(x).max()),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'source_wav_sha256':hashlib.sha256(d['wv'].read_bytes()).hexdigest(),'gain_unchanged':True,'pcm_lossless_verified':True})
(O/'manifest.json').write_text(json.dumps(rows,indent=2));(O/'README.txt').write_text('Fresh actual Gopher2600 V6 vs M1 native PCM, 15 room pairs. Same controller-only macro, 400-frame intentional room listening waits. Host macro dispatch differs by 0–44 frames at room entry; excerpts use common absolute frame windows to approximately align the global score clock, trim 20 frames each edge. Not sample/phase-locked and room-age/noise phase may differ. Exact same-state/phase TIA register differential is separately available for all 15 1600-frame loops. No gain, compression or normalization; FLAC decoded PCM byte-identical to native WAV excerpts. Human listening judgment required. Rooms 11B–15B have no changed melody register values.\n')
with zipfile.ZipFile('/mnt/data/MELLANRUM_V6_M1_AUDIO_AB.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(O.iterdir()):z.write(p,p.name)
print('30 FLAC PCM exact',len(rows));print([(r['room'],r['variant'],round(r['rms'],1),round(r['duration_s'],2)) for r in rows]);
