from pathlib import Path
import hashlib,zipfile,os,json
R=Path(__file__).parent.resolve();D=R.parent; items={}
# Complete executable source, native evidence, rejected diagnostics and original oracles. Host caches excluded.
ignore={'.cache','__pycache__','mesa_shader_cache_db','mesa_shader_cache','home','home_route','config','data'}
def add(p,rel=None):
 if p.is_file():items[rel or str(p.relative_to(R))]=p
 elif p.is_dir():
  for f in p.rglob('*'):
   if not f.is_file():continue
   rr=f.relative_to(p)
   if any(x in ignore or x.startswith('home_') for x in rr.parts):continue
   if f.suffix in ('.idx','.db','.so') or f.name=='pid' or f.name.startswith('_tmp_'):continue
   items[str(Path(rel)/rr) if rel else str(f.relative_to(R))]=f
for p in R.iterdir():
 if p.is_file() and p.suffix in ('.py','.sh','.json','.csv','.c','.md','.macro','.script'):add(p)
for n in ['base','music_only','B','Bplus','rejected','logs','tests','pix_final0','pix_final1','pix_final2','pix_final3','pix_final4','pix_final5','pix_failed4','pix_pilot','stella_lock','event_routes','lock_edges','active_cues','panel_check','title_trace','traces','compare_B','compare_Bplus','compare_B_bad','compare_Bplus_bad','compare_B_bad2','compare_Bplus_bad2','audio_compare','longplay_Bplus','media','smoke','regen']:
 add(R/n)
# Preserve exact independent design inputs; data and reference intentionally included despite generic cache filter.
for n in ('data','reference','source'):
 add(R/'design'/n,'design/'+n)
for n in ['REPORT_TO_MAIN_IX.md','SHA256SUMS.txt']:add(R/'design'/n)
for n in ['complete_basebuild','expanded_basebuild','complete_diagnostic','design','ci','lock_edges/lab','expanded_cases.json','complete_lab/native','expanded_lab/native','REPORT_TO_MAIN_VIII.md','REPRODUCE.md','pixel_audit.json','expanded_audit.json','pilot.json','approved_kit_SHA256SUMS.txt','atari2600-x11-bootstrap.sh','native/rrc/natural/host/sdlhost.c','video/expected.json','video/campaign.macro','video/run.log','video/verification.json','video/video_r3_20261214_011609.mp4','native/rrc/natural/host/prefs_input.txt']:
 add(R/'prior'/n)
for p in (R/'prior/video').glob('*.jpg'):add(p)
for p in D.glob('health-xiii-*.zip'):add(p,'ci_artifacts/'+p.name)
for p in D.glob('MELLANRUM_HEALTH_XIII_*.bin'):add(p,'delivery/'+p.name)
# Native videos and WAV stored once (longplay_Bplus and compare_*). Archive clips directory, manifests.
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest=''.join(f'{sha(p)}  {n}\n' for n,p in sorted(items.items()));output=D/'MELLANRUM_HEALTH_XIII_EVIDENCE.zip'
with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for n,p in sorted(items.items()):z.write(p,n)
 z.writestr('MANIFEST.sha256',manifest)
with zipfile.ZipFile(output) as z:
 assert z.testzip() is None
 for line in manifest.splitlines():h,n=line.split('  ',1);assert hashlib.sha256(z.read(n)).hexdigest()==h,n
print('ARCHIVE',len(items),output.stat().st_size,sha(output),'MANIFEST',hashlib.sha256(manifest.encode()).hexdigest(),flush=True)
(R/'archive_index.json').write_text(json.dumps({'files':len(items),'size':output.stat().st_size,'sha256':sha(output),'manifest_sha256':hashlib.sha256(manifest.encode()).hexdigest()},indent=2))
