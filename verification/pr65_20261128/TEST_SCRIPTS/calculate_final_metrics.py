from pathlib import Path
import json,csv,hashlib,wave,numpy as np
R=Path('/mnt/data/PR65_INDEPENDENT');N=R/'newtests'
def readtab(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def diffs(a,b,key):return sum(x[key]!=y[key] for x,y in zip(a,b))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
version={v:readtab(N/f'campaign{v}'/'trace.tsv') for v in ('P62','P64','P65','P65_repeat')}
result={'rom_identity':{'PR65':sha(R/'newbuild/clean1/MELLANRUM_16K_NTSC_F6.bin'),'PR62':sha(R/'newbuild/pr62_reference_rebuild/MELLANRUM_16K_NTSC_F6.bin')},'campaign':{}}
for a,b in (('P62','P64'),('P62','P65'),('P64','P65'),('P65','P65_repeat')):
 result['campaign'][a+'_'+b]={'frames':len(version[a]),'fb_differences':diffs(version[a],version[b],'fb'),'PCM_batch_differences':diffs(version[a],version[b],'pcm'),'RAM_128byte_differences':diffs(version[a],version[b],'ram')}
result['fri']={}
for i in range(4):
 a=readtab(N/f'fri{i}_P62/trace.tsv');b=readtab(N/('fri1_P65_isolated' if i==1 else f'fri{i}_P65')/'trace.tsv')
 with wave.open(str(N/f'fri_raw_{i}_P62/tia_audio.wav'),'rb') as f, wave.open(str(N/f'fri_raw_{i}_P65/tia_audio.wav'),'rb') as g:
  ax=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2');bx=np.frombuffer(g.readframes(g.getnframes()),dtype='<i2');idx=np.flatnonzero(ax!=bx)
 result['fri'][f'phase{i}']={'callbacks':len(a),'framebuffers_different':diffs(a,b,'fb'),'PCM_batch_hashes_different':diffs(a,b,'pcm'),'PCM_raw_int16_differences':len(idx),'first_PCM_int16_diff_index':int(idx[0]) if len(idx) else None,'int16_per_ROM':len(ax),'WAV_PR62_sha256':sha(N/f'fri_raw_{i}_P62/tia_audio.wav'),'WAV_PR65_sha256':sha(N/f'fri_raw_{i}_P65/tia_audio.wav'),'same_input_mask':all(x['mask']==y['mask'] for x,y in zip(a,b)), 'audio_n_mismatches':diffs(a,b,'audio_n')}
result['fri3_repeat']={}
for v in ('P62','P65'):
 a=readtab(N/f'fri3_{v}/trace.tsv');b=readtab(N/f'fri3_{v}_repeat/trace.tsv')
 result['fri3_repeat'][v]={'callbacks':len(a),'pcm_framehash_mismatches':diffs(a,b,'pcm'),'fb_mismatches':diffs(a,b,'fb'),'input_mask_mismatches':diffs(a,b,'mask')}
a=json.loads((N/'gopher_audio_start_P62/events.json').read_text());b=json.loads((N/'gopher_audio_start_P65/events.json').read_text());c=json.loads((N/'gopher_audio_start_P64/events.json').read_text());reg=[]
for i,(x,y,z) in enumerate(zip(a,b,c)):
 if any(x[k]!=y[k] for k in ('frame','scanline','clock_relative','reg','val')):
  reg.append({'event':i,'frame':x['frame'],'register':x['reg'],'same_value':x['val']==y['val'],'PR62':x,'PR65':y,'PR64':z,'delta_colorclocks':y['clock_relative']-x['clock_relative']})
result['TIA_audio_real_bus']={'PR62_events':len(a),'PR65_events':len(b),'PR64_events':len(c),'changed_PR65_vs_PR62':len(reg),'records':reg}
result['negative_control']=json.loads((N/'negative_fire_diff_summary.json').read_text())
result['independent_video']=json.loads((N/'independent_full_video/capture_result.json').read_text())
result['gopher_full']=json.loads((N/'gopher_full/analyzed_independently.json').read_text())
res=R/'reports';res.mkdir(exist_ok=True)
(res/'MACHINE_RESULTS.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
print('Campaign',result['campaign']);print('FRI',[(k,v['PCM_raw_int16_differences']) for k,v in result['fri'].items()]);print('FRI3 repeats',result['fri3_repeat']);print('Bus',result['TIA_audio_real_bus']['changed_PR65_vs_PR62'])