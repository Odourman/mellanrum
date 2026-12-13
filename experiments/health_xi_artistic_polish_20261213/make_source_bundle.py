from pathlib import Path
import hashlib,json,base64,zipfile,shutil
R=Path(__file__).resolve().parent;OUT=Path('/mnt/data');S=R/'source_publication';S.mkdir(exist_ok=True)
def add(p,name):
 d=S/name;d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,d)
for v in ('baseline','visual','polish','cue','fm'):
 for p in (R/'variants'/v).iterdir():
  if p.is_file() and (p.suffix in ('.asm','.inc') or p.name in ('r3.bin','build_summary.json','locked_maps.json','password_table.json','motion_profiles.json','pulse_profiles.json','width_profiles.json','art_g.json','audio_expected.json','event_audio_expected.json')):add(p,f'variants/{v}/{p.name}')
for p in R.glob('*.py'):add(p,p.name)
for p in (R/'variants/polish').glob('*.py'):add(p,'variants/polish/'+p.name)
for p in (R/'variants/polish/route').iterdir():
 if p.is_file():add(p,'variants/polish/route/'+p.name)
add(R.parent/'art/DATA/EXACT_ARTISTIC_PROPOSALS_SOURCE_ONLY.json','art/EXACT_ARTISTIC_PROPOSALS_SOURCE_ONLY.json')
for name in ('builds.json','static_audit_XI.json','static_audit_XI.py','smoke_retry.log'):add(R/name,name)
(S/'README.md').write_text('''# HEALTH XI isolated source and build package\n\nNot a production or release candidate. Build authority: 4d1392e03c516a946b61562ab71837139a122d9e. Exact CODA262 baseline and all four isolated variants. Each variant contains its complete assembly and inputs, not merely a patch. Rebuild with the approved DASM 2.20.14.1 from the shared kit using commands in build_summary.json. The reproduction scripts expect the original intake archive hierarchy under health_xi/{kit,prior,oracle,art,engineering,delivery}; reconstruct it from the pinned input archives referenced in the binding order. Do not execute generators over frozen production source. Full test results and limitations are delivered separately.\n''')
entries=[]; seen={};manifest=[]
for p in sorted(S.rglob('*')):
 if not p.is_file():continue
 b=p.read_bytes();sha=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();path=str(p.relative_to(S));entries.append({'path':path,'sha':sha});manifest.append(f'{hashlib.sha256(b).hexdigest()}  {path}')
 if sha not in seen:seen[sha]={'sha':sha,'data':base64.b64encode(b).decode()}
(S/'MANIFEST.sha256').write_text('\n'.join(manifest)+'\n'); b=(S/'MANIFEST.sha256').read_bytes();sha=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(); entries.append({'path':'MANIFEST.sha256','sha':sha});seen[sha]={'sha':sha,'data':base64.b64encode(b).decode()}
with zipfile.ZipFile(OUT/'MELLANRUM_HEALTH_XI_SOURCE.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(S.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(S))
(OUT/'MELLANRUM_HEALTH_XI_GIT_TREE.json').write_text(json.dumps(entries,separators=(',',':')))
# Git data transport split by cumulative base64 size, bounded for connector text fetch.
groups=[];g=[];n=0
for e in seen.values():
 if n+len(e['data'])>160000 and g:groups.append(g);g=[];n=0
 g.append(e);n+=len(e['data'])
if g:groups.append(g)
for i,g in enumerate(groups):(OUT/f'MELLANRUM_HEALTH_XI_GIT_BLOBS_{i:02}.json').write_text(json.dumps(g,separators=(',',':')))
print('paths',len(entries),'unique blobs',len(seen),'groups',len(groups),'zip',hashlib.sha256((OUT/'MELLANRUM_HEALTH_XI_SOURCE.zip').read_bytes()).hexdigest());print([(i,len(g),sum(len(e['data']) for e in g)) for i,g in enumerate(groups)])
