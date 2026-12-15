import pathlib,zipfile,hashlib,json
R=pathlib.Path(__file__).parent;O=pathlib.Path('/mnt/data/MELLANRUM_V6_M1_EVIDENCE.zip');files={}
def add(p,name=None):
 p=pathlib.Path(p);assert p.is_file(),p;name=name or str(p.relative_to(R));assert name not in files,name;files[name]=p
for n in ['REPORT_M1.md','REPRODUCE_M1.md','patch_m1.py','audit_m1.py','score_native.py','qualify.py','cue_native.py','capture.py','reset_native.py','reset_native_preflight_failed.py','mode_input.py','mode_runner.sh','rerun_target.sh','pixel_m1.sh','run_gopher.sh','listen_pair.sh','make_audio_m1.py','jobs.sh','local_score_disposition.txt','source_diff.patch','listing_diff.patch','byte_diff.json','source_readback.json','ci_differential.json','target_differential.json','pixel_differential.json','video_receipt.json','pixel_cases_m1.json','prior_coverage.json','smoke.log','package_m1.py']:
 add(R/n)
add(R.parent/'atari2600-x11-bootstrap.sh','atari2600-x11-bootstrap.sh')
for v in ['V6','M1']:
 for p in (R/v).iterdir():
  if p.is_file() and p.suffix in ('.json','.inc','.asm','.bin','.sym','.lst'):add(p,v+'/'+p.name)
for p in (R/'smoke').iterdir():
 if p.is_file():add(p)
for n in ['SHA256SUMS.txt','VERSIONS.txt']:add(R/'kit/kit'/n)
for p in (R/'design/data').rglob('*'):
 if p.is_file():add(p,'design/data/'+str(p.relative_to(R/'design/data')))
for p in (R/'reference/ci').rglob('*'):
 if p.is_file():add(p,'reference/ci/'+str(p.relative_to(R/'reference/ci')))
add(R/'reference/native/rrc/natural/host/sdlhost.so','reference/native/rrc/natural/host/sdlhost.so')
for d in ['paired','cue_native','reset_native','mode_input','pix_V6','pix_M1','preflight_failed']:
 for p in (R/d).rglob('*'):
  if p.is_file() and not any(q in ('home','config','data','base') or q.startswith('home_') for q in p.relative_to(R/d).parts[:-1]) and p.suffix in ('.json','.log','.script','.png','.dump'):add(p)
for d in ['natural_M1','listen_V6','listen_M1']:
 for p in (R/d).iterdir():
  if p.is_file() and not p.name.startswith('_tmp'):add(p)
for p in sorted(R.parent.glob('h13m1-m1-room-*.zip')):add(p,'ci_artifacts/'+p.name)
for n in ['MELLANRUM_BPLUS_V6_M1.bin','MELLANRUM_V6_M1_AUDIO_AB.zip','MELLANRUM_BPLUS_V6_M1_LONGPLAY.mp4']:add(R.parent/n,'deliverables/'+n)
for p in (R/'audio_pairs').iterdir():
 if p.suffix in ('.json','.txt'):add(p)
for p in R.glob('*.log'):
 if p.name!='smoke.log' and p.name not in files:add(p)
# Archive all raw duplicate complete/partial local score logs only as separate diagnostic references, not credited as full tests.
for p in (R/'score').rglob('*'):
 if p.is_file() and p.suffix in ('.json','.script','.log') and not any(q=='home' for q in p.relative_to(R/'score').parts[:-1]):add(p)
manifest=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+n+'\n' for n,p in sorted(files.items()))
with zipfile.ZipFile(O,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for n,p in sorted(files.items()):z.write(p,n)
 z.writestr('MANIFEST.sha256',manifest)
with zipfile.ZipFile(O) as z:
 assert z.testzip() is None
 for line in manifest.splitlines():h,n=line.split('  ',1);assert hashlib.sha256(z.read(n)).hexdigest()==h,n
res={'archive':O.name,'bytes':O.stat().st_size,'sha256':hashlib.sha256(O.read_bytes()).hexdigest(),'payload_files':len(files),'manifest_sha256':hashlib.sha256(manifest.encode()).hexdigest(),'all_crc_and_sha_verified':True};(R/'archive_receipt.json').write_text(json.dumps(res,indent=2));print(res)
