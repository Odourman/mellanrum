import json,hashlib,glob,shutil,collections
from pathlib import Path
R=Path(__file__).parent; cases=json.load(open(R/'pixel_cases.json')); old=json.load(open('/mnt/data/upc/pixel_audit.json')); failures={r['label'] for r in old['results'] if r['unexpected']};
for v,source in [('lab','full_lab_*'),('basebuild','full_basebuild_*'),('diagnostic','repro_diagnostic_*')]:
 expected={c['label']:c for c in cases if v!='diagnostic' or c['label'] in failures}; found={};romsha=hashlib.sha256((R/v/'r3.bin').read_bytes()).hexdigest()
 for d in sorted(R.glob(source)) + sorted(R.glob(f'retry_{v}_*')):
  if not d.is_dir():continue
  try:j=json.load(open(d/'results.json'));assert j['rom_sha256']==romsha
  except Exception:continue
  for x in j['cases']:
   n=x['label'];p=d/'native'/(n+'.png');dump=d/'native'/(n+'.dump');
   if n not in expected or not p.exists() or not dump.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=x['png_sha256']:continue
   if n in found:assert found[n][1]['png_sha256']==x['png_sha256'],(v,n,'repeat changed')
   assert x['ram']==expected[n]['ram']; found[n]=(d,x)
 out=R/f'complete_{v}';(out/'native').mkdir(parents=True,exist_ok=True)
 for n,(d,x) in found.items():
  for ext in ('.png','.dump'):
   p=out/'native'/(n+ext)
   if not p.exists():shutil.copy2(d/'native'/(n+ext),p)
 (out/'results.json').write_text(json.dumps({'rom_sha256':romsha,'cases':[x for d,x in found.values()]},indent=2));missing=[c for n,c in expected.items() if n not in found];(R/f'missing_{v}.json').write_text(json.dumps(missing,indent=2));print(v,len(found),len(expected), 'missing',len(missing))
