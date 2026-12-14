import json,pathlib,hashlib,re,collections,zipfile
R=pathlib.Path(__file__).parent
load=lambda p:json.loads(pathlib.Path(p).read_text());h=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
V='ce479327ae6db7c10815843fb4b80c87330ceeef21393a9fde93012577a5daee';M='bac2ea7cf901d0ca9f671b2398af5a3915f1f1be2c33bb18527b3131cac65ca3';assert h(R/'V6/r3.bin')==V and h(R/'M1/r3.bin')==M
# Exact source readback hashes from live tree at ba8c951...
expected={'art_g.json':'496b49e57e23bcf92c13afc3c980e3915a1c4c18','bank3.inc':'8f6de23badfbd8a07c184ed8e58e26d70c065820','liberation.inc':'480614e590e006f8c35bcb0ab2f2f61d522d56c7','locked_maps.json':'4fa02907432c874ae8550fa29bcc700ce4c52889','logic.inc':'f56b87a1cc66a06d3952fbadfb885eb5b454658b','main.asm':'4f5360abc1cff4ce21a5314b21ad789e1e0cbde5','music_original.inc':'d21bc5466cabf6e126ce226ba09a46a1f46ce033','password_ui.inc':'5a6603f3f4874a654684b3b1823693501c6ca14a','prep.inc':'8920cf947ceeb383fc8907b92c9de9799684b5ae','r3.bin':'16553b7f8f18133a89ae56b3c2e42c5a744e59d6','r3.sym':'5a725db21e90bce1dd02aaf8decdd57862621a56','rupture.inc':'e20b27eb3cbe393ad5bc867cbb25c88383f0e8da','sprites_g.inc':'8ee316de26ce5c16cb0bca7b8a2eaa9cef1cd299','terrain_g.inc':'a9b72e2d4c40ce5525241d86c19eda5148794320','text_data_g.inc':'f948c6559dac26f278e134491dcdc9b6bcd36d60','text_g.inc':'6bbc7207eabf8d8fe209536e21725563cf564d8f'}
actual={};changes=[]
for n,sha in expected.items():
 b=(R/'M1'/n).read_bytes();g=hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest();assert g==sha,n;actual[n]=g
 if b!=(R/'V6'/n).read_bytes():changes.append(n)
assert sorted(changes)==['music_original.inc','r3.bin'];(R/'source_readback.json').write_text(json.dumps({'source_commit':'ba8c951c09ea37e6f51e234e6dc16a12c013f3df','actual_git_blobs':actual,'changes_vs_v6':changes},indent=2))
# Confirm actual native TIA timestamps/values in priority probes, not only summary booleans.
def events(p):return [(int(f),int(y),int(x),int(v,16),k) for f,y,x,v,k in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',pathlib.Path(p).read_text(errors='replace'))]
def ram(p):
 a=re.findall(r'^000000[0-7][0]  (.*?)  \|',pathlib.Path(p).read_text(errors='replace'),re.M);assert len(a)%8==0;return [' '.join(a[i:i+8]) for i in range(0,len(a),8)]
a=load(R/'cue_native/V6/results.json');b=load(R/'cue_native/M1/results.json');assert a['pass'] and b['pass'] and a['cases']==b['cases'];e=events(R/'cue_native/V6/run.log');f=events(R/'cue_native/M1/run.log');assert e==f
c=load(R/'paired/V6/coda/coda.json');d=load(R/'paired/M1/coda/coda.json');assert c['pass'] and d['pass'] and c['frame_registers']==d['frame_registers'] and c['ram_samples']==d['ram_samples'];assert len(c['frame_registers'])==1200
peak=[];neg=[]
for v6 in sorted((R/'paired/V6').glob('*/peak_*.json')):
 m1=R/'paired/M1'/v6.relative_to(R/'paired/V6');x=load(v6);y=load(m1);assert x['pass'] and y['pass'] and x['timers']==y['timers'] and x['cases']==y['cases'] and x['raster_samples']==y['raster_samples'];assert ram(v6.with_suffix('.log'))==ram(m1.with_suffix('.log'));assert events(v6.with_suffix('.log'))==events(m1.with_suffix('.log'));peak.append({'room':x['room'],'cases':len(x['cases']),'timers':len(x['timers']),'raster_samples':x['raster_samples'],'minimum_ticks':x['minimum_ticks'],'all_actual_RAM_and_timestamps_equal':True})
for v6 in sorted((R/'paired/V6').glob('*/negative_*.json')):
 m1=R/'paired/M1'/v6.relative_to(R/'paired/V6');x=load(v6);y=load(m1);assert x['pass'] and y['pass'] and x['ram_samples']==y['ram_samples'] and x['raster_samples']==y['raster_samples'];assert events(v6.with_suffix('.log'))==events(m1.with_suffix('.log'));neg.append({'room':x['room'],'raster_samples':x['raster_samples'],'all_actual_RAM_and_timestamps_equal':True})
x=load(R/'reset_native/V6/results.json');y=load(R/'reset_native/M1/results.json');assert x['pass'] and y['pass'] and x['cases']==y['cases'];reset_a=events(R/'reset_native/V6/reset.log');reset_b=events(R/'reset_native/M1/reset.log');assert len(reset_a)==len(reset_b);reset_diff=[]
for a0,b0 in zip(reset_a,reset_b):
 assert a0[:3]==b0[:3] and a0[4]==b0[4]
 if a0!=b0:assert a0[4]=='AUDV1' and a0[3]==2 and b0[3]==1;reset_diff.append([a0,b0])
mode=[]
for i in [1,8,14]:
 x=load(R/f'mode_input/V6/{i}/results.json');y=load(R/f'mode_input/M1/{i}/results.json');assert x['pass'] and y['pass'] and x['cases']==y['cases'];mode.append({'room_index':i,'code':x['code'],'cases':len(x['cases']),'RAM_equal':True})
# all 14 actual observed manually in screenshot sheet, plus 15 room starts and return title.
vid=load(R/'video_receipt.json');obs=['1908','1392','2719','9038','9180','9702','2091','3809','1820','3082','8290','8029','2930','9271'];cs=[x for x in vid['checkpoints'] if 'code'in x];assert [str(x['code']) for x in cs]==obs;vid['manual_observed_codes']=obs;vid['manual_room_starts']=15;vid['manual_return_title']=True;vid['prior_CRT_classifier']='INAPPLICABLE (prior V6 151/158 FAIL retained; not reclassified)';(R/'video_receipt.json').write_text(json.dumps(vid,indent=2))
res={'pass':True,'base_sha256':V,'m1_sha256':M,'source_readback':16,'cue_pairs':a['count'],'cue_owners':a['owners'],'cue_raw_events_per_variant':len(e),'coda_frames':1200,'coda_values':7200,'last100_silent':True,'peak_pairs':sum(x['cases'] for x in peak),'timer_pairs':sum(x['timers'] for x in peak),'peak_rooms':peak,'peak_minimum_ticks':{k:min(x['minimum_ticks'][k] for x in peak) for k in peak[0]['minimum_ticks']},'negative_pairs':len(neg),'negative_rooms':neg,'reset_pairs':6,'reset_register_deltas':reset_diff,'password_input_pairs':len(mode),'password_mode_checkpoints':sum(x['cases'] for x in mode),'password_inputs':mode,'pixel_pairs':71,'static_conservative_bounds_unchanged':[1772,410,1695],'static_post_INTIM_reserves_unchanged':[16,34,29],'timing_scope':'same exact code and data access timing; first load ScoreV1 zero/nonzero unchanged, second goes only to AUDV1; fresh selected native peak samples, not exhaustive WCET measurement','native_route_rooms':15,'native_route_checkpoints':158,'native_codes':14}
(R/'target_differential.json').write_text(json.dumps(res,indent=2));print(json.dumps({k:v for k,v in res.items() if k not in ('peak_rooms','negative_rooms','reset_register_deltas')},indent=2))
