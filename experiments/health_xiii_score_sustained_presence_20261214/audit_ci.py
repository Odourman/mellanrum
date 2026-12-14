import json,hashlib,zipfile,collections,pathlib
R=pathlib.Path(__file__).parent;files=sorted(pathlib.Path('/mnt/data').glob('health-xiii-bplus-*.zip'));sha=hashlib.sha256((R/'Bplus/r3.bin').read_bytes()).hexdigest();res=[];cases=collections.Counter();suites=collections.Counter();raster=collections.Counter();raster_count=0;mins={};old=zipfile.ZipFile(R/'prior/ci_artifacts/upc-closure-0.zip');oldc=json.loads(old.read('coda.json'));codas=[]
for f in files:
 with zipfile.ZipFile(f) as z:
  assert not z.testzip();summary=json.loads(z.read('shard_summary.json'));assert summary['pass'] and summary['rom_sha256']==sha
  for n in z.namelist():
   if not n.endswith('.json') or n.startswith('control/') or n=='shard_summary.json':continue
   d=json.loads(z.read(n));assert d['rom_sha256']==sha and d['pass'],n;kind=n.split('_')[0].split('.')[0];suites[kind]+=1;cases[kind]+=d.get('requested',len(d.get('cases',[])));raster.update({int(k):v for k,v in d.get('raster_samples',{}).items()})
   if kind=='peak':
    for k,v in d['minimum_ticks'].items():mins[k]=min(mins.get(k,99999),v)
   if kind=='coda':codas.append({'equal': [q[2] for q in d['frame_registers']]==[q[2] for q in oldc['frame_registers']],'n':d['audio_frame_count'],'checks':d['checks']})
  res.append({'file':f.name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'entries':len(z.namelist()),'summary_pass':summary['pass']})
print('files',len(files),'suites',suites,'cases',cases,'raster',raster,'timer minimum ticks',mins,'coda',codas);json.dump({'files':res,'suites':suites,'cases':cases,'raster':raster,'minimum_ticks':mins,'coda':codas},open(R/'ci_audit.json','w'),indent=2)
