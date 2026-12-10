#!/usr/bin/env python3
import argparse,hashlib,subprocess as sp,shutil,os
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--dasm',required=True);p.add_argument('--out',required=True);a=p.parse_args();R=Path(__file__).resolve().parent;source=R/'work';out=Path(a.out).resolve();out.mkdir(parents=True,exist_ok=True)
inputs='r3.asm music_b.inc logic.inc prep.inc bank3.inc text_g.inc art_g.json locked_maps.json generate_art.py'.split();gen='terrain_g.inc sprites_g.inc text_data_g.inc'.split();expected='da784d0b1ced1f69493398c03a39433e881ce55bff0e0f26c6dbd36ee4ce81cf'
for i in [1,2]:
 d=out/f'build{i}';d.mkdir(exist_ok=False)
 for n in inputs:shutil.copy2(source/n,d/n)
 with (d/'build.log').open('w') as f:
  sp.run(['python3','generate_art.py'],cwd=d,stdout=f,stderr=sp.STDOUT,check=True)
  sp.run([str(Path(a.dasm).resolve()),'r3.asm','-f3','-or3.bin','-lr3.lst','-sr3.sym'],cwd=d,stdout=f,stderr=sp.STDOUT,check=True)
 for n in gen:assert (d/n).read_bytes()==(source/n).read_bytes(),n
 b=(d/'r3.bin').read_bytes();h=hashlib.sha256(b).hexdigest();assert len(b)==16384 and h==expected;print(i,len(b),h)
assert (out/'build1/r3.bin').read_bytes()==(out/'build2/r3.bin').read_bytes();assert (out/'build1/r3.sym').read_bytes()==(out/'build2/r3.sym').read_bytes();print('DUAL_G1_BUILD_PASS')
