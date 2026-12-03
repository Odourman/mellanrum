import numpy as np,wave,csv,math,json
from pathlib import Path
R=Path(__file__).parent
with wave.open(str(R/'tia_audio.wav')) as w: sr=w.getframerate();raw=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').reshape(-1,2)[:,0]
notes=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']; rows=[]
for j,(ctrl,period) in enumerate([(1,15),(4,2),(6,31),(12,6),(14,93)]):
 for div in range(32):
  idx=32*j+div; x=raw[int((idx*2+.35)*sr):int((idx*2+1.85)*sr)].astype(float);x-=x.mean();n=len(x);expected=sr/period/(div+1);z=np.abs(np.fft.rfft(x*np.hanning(n),n=2**19));freq=np.fft.rfftfreq(2**19,1/sr);lo=np.searchsorted(freq,expected*.96);hi=np.searchsorted(freq,expected*1.04);k=lo+int(np.argmax(z[lo:hi+1]));y=np.log(np.maximum(z[k-1:k+2],1e-10));d=.5*(y[0]-y[2])/(y[0]-2*y[1]+y[2]) if len(y)==3 and k>0 and y[0]-2*y[1]+y[2] else 0;measured=(k+d)*sr/(2**19);midi=round(69+12*math.log2(measured/440));target=440*2**((midi-69)/12);cents=1200*math.log2(measured/target);physical=measured*(3579575/114)/sr;pcents=1200*math.log2(physical/target)
  dom=int(np.argmax(z[1:]))+1;relative_db=20*math.log10(max(z[k],1e-10)/max(z[dom],1e-10));valid=relative_db>-35 and abs(d)<=1 and np.std(x)>10
  rows.append(dict(AUDC=ctrl,AUDF=div,nearest=notes[midi%12]+str(midi//12-1),target_Hz=round(target,5),expected_core_Hz=round(expected,5),measured_core_Hz=round(measured,5),core_cents=round(cents,3),physical_NTSC_estimate_Hz=round(physical,5),physical_NTSC_estimate_cents=round(pcents,3),fundamental_relative_dB=round(relative_db,2),dominant_Hz=round(freq[dom],2),valid=bool(valid),character={1:'poly4 / buzzing',4:'square',6:'divide-31 / bass',12:'divide-6 square',14:'divide-93'}[ctrl]))
with open(R/'pitch_table.csv','w') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
comp=json.load(open(R.parent/'B/composition.json')); selected=[]
for note,c,d in comp['notes']:
 z=next(r for r in rows if r['AUDC']==c and r['AUDF']==d);selected.append({'intended':note,**z});print(note,c,d,z['measured_core_Hz'],z['core_cents'],z['physical_NTSC_estimate_cents'],z['valid'],z['fundamental_relative_dB'])
(R/'selected_notes.json').write_text(json.dumps(selected,indent=2))
