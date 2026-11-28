from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import subprocess,json,hashlib,time,os
D=Path('/mnt/data/PR65_INDEPENDENT');R=D/'developer_original';P=R/'TOOLS/lab/profiles';
ROM={
 'P65':D/'newbuild/clean1/MELLANRUM_16K_NTSC_F6.bin',
 'P62':R/'REFERENCE/FP2B/build/MELLANRUM_16K_NTSC_F6.bin',
 'P64':R/'REFERENCE/FLY/build/MELLANRUM_16K_NTSC_F6.bin',
 'P58':R/'REFERENCE/GH15/build/MELLANRUM_16K_NTSC_F6.bin'
}
core=R/'TOOLS/bin/stella_libretro.so';runner=D/'bin/independent_native_replay';out=D/'newtests';
ids=[('campaignP62','P62','final_campaign_stock.mask'),('campaignP64','P64','final_campaign_stock.mask'),('campaignP65','P65','final_campaign_stock.mask'),('campaignP65_repeat','P65','final_campaign_stock.mask')]
for i in range(4): ids.extend([(f'fri{i}_P62','P62',f'fri{i}_12000.mask'),(f'fri{i}_P65','P65',f'fri{i}_12000.mask')]);
ids.extend([('fri2_P65_repeat','P65','fri2_12000.mask'),('fri2_P62_repeat','P62','fri2_12000.mask')]);
def run(entry):
 name,rom,profile=entry;o=out/name;o.mkdir(exist_ok=True);cmd=[str(runner),str(core),str(ROM[rom]),str(P/profile),str(o/'trace.tsv'),str(o)];t=time.monotonic();p=subprocess.run(cmd,capture_output=True,text=True,timeout=110);(o/'stderr.log').write_text(p.stderr);(o/'stdout.log').write_text(p.stdout); lines=(o/'trace.tsv').read_text().splitlines();n=len(lines)-1;return dict(name=name,rom=rom,rom_sha256=hashlib.sha256(ROM[rom].read_bytes()).hexdigest(),profile=profile,frames=n,exit=p.returncode,elapsed_seconds=round(time.monotonic()-t,3),trace_sha256=hashlib.sha256((o/'trace.tsv').read_bytes()).hexdigest(),stderr_last=p.stderr.splitlines()[-1] if p.stderr else '')
results=[]
with ThreadPoolExecutor(max_workers=3) as pool:
 futures={pool.submit(run,x):x for x in ids}
 for f in as_completed(futures):
  try: r=f.result()
  except Exception as e:r={'name':futures[f][0],'error':str(e)}
  results.append(r);(out/'runs_checkpoint.json').write_text(json.dumps(results,indent=2));print(r,flush=True)