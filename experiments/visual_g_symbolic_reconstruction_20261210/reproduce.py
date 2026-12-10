#!/usr/bin/env python3
"""Clean dual native build. No ROM or delta is copied into either build directory."""
import argparse, hashlib, json, shutil, subprocess, sys
from pathlib import Path
R=Path(__file__).resolve().parent
P=argparse.ArgumentParser();P.add_argument('--dasm',required=True);P.add_argument('--out',default='builds');a=P.parse_args();dasm=str(Path(a.dasm).resolve());out=Path(a.out).resolve();out.mkdir(parents=True,exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
expected='29f7e97d9c5ad1a510530d07a1abed835b529126c5c2c6bdf3212716e882a25d'
inputs=['r3.asm','logic.inc','music_b.inc','prep.inc','text_g.inc','bank3.inc','art_g.json','locked_maps.json','generate_art.py']
outputs=['terrain_g.inc','sprites_g.inc','text_data_g.inc'];results=[]
for i in (1,2):
 p=out/f'build{i}';p.mkdir(exist_ok=False)
 for name in inputs:shutil.copyfile(R/'src'/name,p/name)
 assert sorted(x.name for x in p.iterdir())==sorted(inputs)
 subprocess.run([sys.executable,'generate_art.py'],cwd=p,check=True)
 for name in outputs:assert (p/name).read_bytes()==(R/'src'/name).read_bytes(),name
 cmd=[dasm,'r3.asm','-f3','-or3.bin','-lr3.lst','-sr3.sym'];proc=subprocess.run(cmd,cwd=p,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=True);(p/'build.log').write_bytes(proc.stdout)
 rom=p/'r3.bin';assert rom.stat().st_size==16384 and sha(rom)==expected
 results.append({'build':i,'input_files':inputs,'generated':{n:sha(p/n) for n in outputs},'command':cmd,'rom_sha256':sha(rom),'rom_size':rom.stat().st_size,'bank_sha256':[hashlib.sha256(rom.read_bytes()[4096*j:4096*(j+1)]).hexdigest() for j in range(4)]})
assert (out/'build1/r3.bin').read_bytes()==(out/'build2/r3.bin').read_bytes()==(R/'provenance/frozen_visual_g.bin').read_bytes()
assert (out/'build1/r3.sym').read_bytes()==(out/'build2/r3.sym').read_bytes()
print(json.dumps({'status':'DUAL_SYMBOLIC_BUILD_PASS','results':results},indent=2));(out/'build_results.json').write_text(json.dumps(results,indent=2)+'\n')
