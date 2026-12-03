import csv,json,collections,wave,hashlib, pathlib, numpy as np
R=pathlib.Path('/mnt/data/tonal_lab'); B=R/'v2/B'; read=lambda p:list(csv.DictReader(open(p)))
def regs(p):
 d={};r={}
 for x in read(p):
  f=int(x['frame']);d.setdefault(f,[]).append(x)
 out={}
 for f,xs in sorted(d.items()):
  for x in xs:r[int(x['addr'],16)]=int(x['value'])
  out[f]=r.copy()
 return out
reg=regs(B/'gopher_main/audio_writes.csv');old=regs(R/'old/FRI12_audio_writes.csv');rows={int(x['f']):x for x in read(B/'main/frames.csv')};cmp=collections.Counter();bad=[];vol=collections.Counter();pres=collections.Counter();clock=collections.Counter();comp=json.load(open(B/'composition.json'));note=[tuple(x[1:]) for x in comp['notes']];seq=sum(comp['bars'],[])
for f,r in reg.items():
 if f not in rows or not all(a in r for a in range(0x15,0x1b)):continue
 s=rows[f];m=int(s['mode']);p=int(s['presence']);h=int(s['codaHi']);l=int(s['soundStep']);i=((256*h+l)//50)%64;k=0 if m==3 else seq[i];actual=(r[0x15],r[0x17]);clock[str(actual==note[k])]+=1
 if m==3:v=2*h+1
 else:
  v=comp['volume'][i];rem=(256*h+l)%50
  if v and 12<=rem<40:v+=1
  if m==1 and int(s['act'])==2 and rem<6 and v:v+=1
  if m==1 and int(s['act'])==3:v=comp['volume'][i] if h%2==0 else max(1,comp['volume'][i]-1) if comp['volume'][i]>=2 else comp['volume'][i]
  if m==4 and v>=2:v-=1
 vol[str(v==r[0x19])]+=1
 if p in (1,2) and m==1 and f in old:
  triple=lambda z:tuple(z.get(x) for x in (0x16,0x18,0x1a))
  pres[str(p)+':'+str(triple(r)==triple(old[f]))]+=1
 elif r[0x1a]>0 and (r[0x16],r[0x18]) not in note:bad.append([f,m,p,r])
 cmp[str(m)]+=1
banks=read(B/'gopher_main/bank_transitions.csv');timers=read(B/'gopher_main/timer_writes.csv');cyc=lambda x:int(x['scanline'])*76+(int(x['color_clock'])+68)//3
start={int(x['frame']):cyc(x) for x in timers if x['value']=='35'};dur=[];bridge={int(x['frame']):cyc(x) for x in banks if x['pc']=='0xfef0'}
for x in banks:
 f=int(x['frame']);t=cyc(x)
 if x['bank_from']=='0' and x['bank_to']=='3' and f in bridge and t>bridge[f] and f in start:dur.append((t-start[f],t-bridge[f],f))
a=wave.open(str(R/'sfx_diag/tia_audio.wav'));sr=a.getframerate();s=np.frombuffer(a.readframes(a.getnframes()),dtype='<i2').reshape(-1,a.getnchannels());ev=json.load(open(R/'sfx_diag/schedule.json'))['events'];rms=[]
for e in ev:
 x=s[int(e['start']*sr/60):int(e['end']*sr/60)].astype(float);rms.append([e['name'],round(float(np.sqrt(np.mean(x*x))),2)])
z=dict(sha=hashlib.sha256((B/'build1/MELLANRUM_16K_NTSC_F6.bin').read_bytes()).hexdigest(),frames_by_mode=cmp,base_pitch=clock,base_volume=vol,presence=pres,non_tonal_normal_ch1=bad,timing=dict(overscan_returns=len(dur),max_timer_to_return_cycles=max(dur)[0],max_bridge_to_return_cycles=max(x[1] for x in dur),nominal_timer_cycles=2240),sfx_slot_rms=rms,tempo_nominal_bpm=72,physical_ntsc_est_bpm=3579575/(228*262)*60/50)
(B/'audio_audit.json').write_text(json.dumps(z,indent=2));print(json.dumps(z,indent=2))
