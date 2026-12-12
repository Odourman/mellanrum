#!/usr/bin/env python3
"""Original MELLANRUM music. AUDC/AUDF values sourced from archived pitch model.
Audio previews are TWO-VOICE tonal surrogates, NOT register-exact TIA waveform emulation.
"""
from pathlib import Path
import json,csv,math,wave
import numpy as np
R=Path(__file__).parent; S=R/'SOURCE'; OUT=R/'AUDIO'; DATA=R/'ORIGINALS';TESTS=R/'TESTS'
OUT.mkdir(exist_ok=True)
M=json.loads((S/'MUSIC_DESIGN.json').read_text());NOTES={k:{'audc':v[0],'audf':v[1],'core_hz':v[2],'physical_ntsc_hz':v[3],'cents':v[4]} for k,v in M['notes'].items()}
FS=31360;FPS=60;FPB=50;FRAME_S=1/FPS
assert FPS*20==1200 and len(M['campaign']['bars'])==16
# Source measured pitch identities are included in output so claims remain auditable.
(DATA/'MEASURED_TIA_NOTE_SELECTORS.json').write_text(json.dumps({'source':'Music design based on historical archived Stella/Gopher lab measured core frequencies; original table SHA8bff99db93ef687b8131910d4d23b20324d633f5','notes':NOTES,'not_measured_in_this_graphics_run':True},ensure_ascii=False,indent=2)+'\n')
# Event model. Exactly one note/channel/frame, no fictitious extra voices.
def envelope(local,duration,attack=3,release=8):return max(0,min(1,(local+1)/attack,(duration-local)/release))
def quant(row):return {k:row.get(k) for k in ('start_frame','end_frame','ch','note','audc','audf','peak_vol','role')}
def mk_event(start,end,ch,note,vol,role,**extra):
 d={'start_frame':int(start),'end_frame':int(end),'ch':int(ch),'note':note,'peak_vol':int(vol),'role':role};d.update(extra)
 if note is not None:d.update({'audc':NOTES[note]['audc'],'audf':NOTES[note]['audf'],'physical_ntsc_estimate_hz':NOTES[note]['physical_ntsc_hz'],'pitch_cents':NOTES[note]['cents']})
 return d
# 16 bars / 53.33s, progression and chord extensions from approved target,
# but new original sequencing and articulations.
bars=M['campaign']['bars'];campaign=[];score=[]
for bi,bar in enumerate(bars):
 start=bi*200
 score.append({'bar':bi+1,'start_frame':start,'chord':bar['chord'],'bass_4_beats':bar['CH0'],'ch1_harmonic_choices':bar['CH1_allowed']})
 for b,note in enumerate(bar['CH0']):
  campaign.append(mk_event(start+b*50,start+(b+1)*50,0,note,3 if b==0 else 2,'bass'))
 # Sparse audible demonstration of thirds / ninths without continuous melody.
 seq=bar['CH1_allowed']; beat_slots=(0,2)
 for j,beat in enumerate(beat_slots):
  # choose third then extension, alternate restrained motif to avoid rote four-note arpeggio
  note=seq[(j+(bi//2)%2)%len(seq)]
  campaign.append(mk_event(start+beat*50+8,start+beat*50+30,1,note,2,'restrained-harmonic-color'))
# New action audio cue patch contract: CH1 is preemptible, underlying CH0/beat clock continues.
actions=[]
for bi,bar in enumerate(bars):
 t=bi*200+75
 cand=bar['CH1_allowed'][0]
 actions.append({'trigger':'SAFE_GLIDE_SETTLE_EXAMPLE','frame':t,'ch0_policy':'never reset beat, keep bass','ch1_note':cand,'max_duration_frames':8,'ch1_audc':NOTES[cand]['audc'],'ch1_audf':NOTES[cand]['audf'],'ch1_audv':2,'priority':'normal actions below intrusion/death/coda'})
(DATA/'CAMPAIGN_16_BAR_ORIGINAL_SCORE.json').write_text(json.dumps({'status':'COMPOSED_MODEL_NOT_MUSIC_B_REPLACEMENT','beat_frames':50,'tempo_BPM_at_60fps':72,'time_signature':'4/4','normal_gameplay_channels':{'CH0':'bass and underlying clock','CH1':'brief chord-aware cue / optional sparse color; not a third voice'},'bars':score,'score_events':campaign,'action_cue_policy_examples':actions,'protect':'Music B frozen; do not overwrite existing music bytes'},ensure_ascii=False,indent=2)+'\n')
# Original two-channel finale from authoritative coda contract, with careful coda silence.
coda=[]
for i,bar in enumerate(M['coda']['CH0_bars']):
 for beat,note in enumerate(bar):
  start=i*200+beat*50
  if note is None:continue
  coda.append(mk_event(start,start+50,0,note, min(3,M['coda']['CH0_max_volume'][i]),'finale-bass',fade_start=1050,fade_end=1100))
for it in M['coda']['CH1_events']:
 coda.append(mk_event(it['start'],it['start']+it['duration'],1,it['note'],it['max_volume'],'finale-original-upper-voice'))
coda=[x for x in coda if x['start_frame']<1100]
(DATA/'FINAL_20_SECOND_TWO_TIA_CHANNEL_SCORE.json').write_text(json.dumps({'status':'ORIGINAL_2_CHANNEL_MODEL_ONLY','frames':1200,'tempo':72,'chord_sequence':M['coda']['bar_chords'],'instrument_owner':'CH0 bass until fade, CH1 monophonic melody/fragment, no third voice','events':coda,'silence_frames':[1100,1200],'native_kernel':'independently proposed, no integration'},ensure_ascii=False,indent=2)+'\n')

def frame_track(events,frames):
 # Simultaneous events on same channel arbitrated in order, priority high last.
 out=[[None]*frames for _ in range(2)]
 for e in events:
  assert e['ch'] in (0,1)
  for f in range(max(0,e['start_frame']),min(frames,e['end_frame'])):
   out[e['ch']][f]=e
 return out

def synth(events,frames,filename,gain=.36):
 # Deterministic two-monophonic-channel listening surrogate; NO TIA LFSR/duty claim.
 track=frame_track(events,frames)
 n=int(round(frames*FS/FPS));t=np.arange(n,dtype=np.float64)/FS
 mix=np.zeros(n,dtype=np.float64)
 for ch in range(2):
  x=np.zeros(n,dtype=np.float64)
  for event in sorted({id(e):e for e in track[ch] if e is not None}.values(),key=lambda z:z['start_frame']):
   a=int(round(event['start_frame']*FS/FPS));b=min(n,int(round(event['end_frame']*FS/FPS)))
   if b<=a:continue
   local=np.arange(b-a,dtype=np.float64)/FS
   f0=NOTES[event['note']]['physical_ntsc_hz']
   theta=2*np.pi*f0*local
   # Soft quasi-pulse: harmonic-rich but visibly/explicitly not bit-true Atari TIA output.
   tone=0.78*np.tanh(2.1*np.sin(theta))+0.22*np.sin(theta)
   startf=event['start_frame']; durf=event['end_frame']-startf
   lf=np.linspace(0,durf,b-a,endpoint=False)
   env=np.minimum(1,np.minimum((lf+1)/4,np.maximum(0,(durf-lf)/8)))
   amp=event['peak_vol']/15
   # choose fades without magic timebase or reset
   if event.get('fade_start') is not None:
    absf=startf+lf
    env*=np.clip((event['fade_end']-absf)/(event['fade_end']-event['fade_start']),0,1)
   x[a:b]+=tone*env*amp
  mix+=x
 mix*=gain
 assert np.max(np.abs(mix))<1
 dest=OUT/filename
 with wave.open(str(dest),'wb') as w:
  w.setnchannels(1);w.setsampwidth(2);w.setframerate(FS)
  w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
 return {'filename':filename,'samples':n,'frames':frames,'duration_sec':frames/FPS,'peak_normalized':float(np.max(np.abs(mix))),'rms_normalized':float(np.sqrt(np.mean(mix**2)))}

qa=[]
qa.append(synth(campaign,3200,'MELLANRUM_NEW_ORIGINAL_16_BAR_SCORE_SYNTHETIC_53s.wav'))
qa.append(synth(coda,1200,'BEFRIELSEN_ORIGINAL_TVAKANAL_20s_SYNTHETIC.wav'))
# Third contrast model: root F2 constant, A3 versus Ab3. Repeat each 120f w/A vs Ab.
contrast=[]
for i,note in enumerate(('A3','Ab3','A3','Ab3')):
 start=i*120
 contrast.append(mk_event(start,start+116,0,'F2',3,'same-F-major-minor-bass'))
 contrast.append(mk_event(start+8,start+108,1,note,3,'major-third' if note=='A3' else 'borrowed-minor-third'))
qa.append(synth(contrast,480,'F_DUR_MOLL_TERSSKIFTE_8s_SYNTHETIC.wav'))
# 36-frame death, one short unsettling two-note interruption on CH1, CH0 undertone keeps running.
death=[mk_event(0,36,0,'F2',2,'underlying-phase-continuity'),mk_event(0,8,1,'Ab3',3,'owl-vanishes-minor-color'),mk_event(8,16,1,'D4',2,'broken-falling-note')]
qa.append(synth(death,36,'UGGLANS_UPPLOSNING_36_FRAMES_SYNTHETIC.wav'))
# Eight intrusion audio previews, 8 × 150 frames = 20s; CH0 F2/Bb2 underlying,
# CH1 Ab3 dissonance/rustle modeled as pitch, no fake static LFSR.
seq=['I_HINT','II_HINT','III_HINT','I_INTRUSION','II_INTRUSION','III_INTRUSION','IV_INTRUSION','V_INTRUSION'];intr=[]
for j,e in enumerate(seq):
 a=j*150
 intr.append(mk_event(a,a+130,0,'F2' if j%2==0 else 'Bb2',2,'steady-protected-bass-demo'))
 if j in (0,1):intr.append(mk_event(a+15,a+48,1,'G3' if j==0 else 'Bb3',1,'hint'))
 elif j in (2,3,4,6,7):intr.append(mk_event(a+8,a+18+(j%3)*8,1,'Ab3' if j%2==0 else 'C4',2,'short-intrusion'))
 else:
  intr.append(mk_event(a+8,a+75,1,'Ab3',2,'borrowed-Fm-third'))
qa.append(synth(intr,1200,'ATTA_INTRANG_20s_AUDIO_LIBRARY_SYNTHETIC.wav'))
# CSV with selectors and exact times, no contradictory third voice.
for name,events in [('CAMPAIGN',campaign),('CODA',coda),('DUR_MOLL',contrast),('DEATH',death),('INTRUSIONS',intr)]:
 with (OUT/(name+'_TIA_REGISTER_EVENT_PROPOSALS.csv')).open('w',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=['start_frame','end_frame','channel','AUDC','AUDF','AUDV','note','physical_ntsc_estimate_hz','role'])
  wr.writeheader()
  for ev in events:
   wr.writerow({'start_frame':ev['start_frame'],'end_frame':ev['end_frame'],'channel':ev['ch'],'AUDC':ev['audc'],'AUDF':ev['audf'],'AUDV':ev['peak_vol'],'note':ev['note'],'physical_ntsc_estimate_hz':ev['physical_ntsc_estimate_hz'],'role':ev['role']})
qa_json={'audio_model':'two simultaneous monophonic pitch oscillators, non-register-exact waveform with archived physical NTSC frequency estimates; no emulator or hardware proof','files':qa,'registered_pitches':len(NOTES),'campaign_event_count':len(campaign),'coda_event_count':len(coda),'CH0_usage':'mainly bass, sparse CH1 harmonic color/cues','finale_silence_from_frame':1100,'Fm_difference':{'A3_Hz':NOTES['A3']['physical_ntsc_hz'],'Ab3_Hz':NOTES['Ab3']['physical_ntsc_hz'],'semitone_hz_difference':NOTES['A3']['physical_ntsc_hz']-NOTES['Ab3']['physical_ntsc_hz']},'audio_not_tia_proven':True}
(TESTS/'AUDIO_MODEL_TEST.json').write_text(json.dumps(qa_json,indent=2,ensure_ascii=False)+'\n')
assert all(x['peak_normalized']<.98 for x in qa)
assert all(e['end_frame']<=1100 for e in coda)
assert len(set(e['ch'] for e in coda))==2
print('AUDIO PASS',[(x['filename'],round(x['duration_sec'],3)) for x in qa], 'major/minor', qa_json['Fm_difference'])
