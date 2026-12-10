"""Reproduce the preserved parent logic table source from locked map projection.
This is a convenience reconstruction of the table generator, not the lost G authoring tool.
Use --check for the frozen reference; use --output for explicitly authorized future edits.
"""
import argparse,json
from pathlib import Path
R=Path(__file__).resolve().parent
P=argparse.ArgumentParser();P.add_argument('--check',action='store_true');P.add_argument('--output');a=P.parse_args();M=json.loads((R/'locked_maps.json').read_text());ids={m['id']:i for i,m in enumerate(M)}
def fmt(name,x):return name+'\n'+''.join(' byte '+','.join(f'${v:02x}' for v in x[i:i+16])+'\n' for i in range(0,len(x),16))
s=''
for name,field in [('MapOwl','owl'),('MapShade','hunter'),('MapDir','heading'),('MapStone','stone'),('MapL','L')]:s+=fmt(name,[m[field] for m in M])
s+=fmt('MapOcc',[6*i for i in range(len(M))])+fmt('Occ',[sum(1<<(c%8) for c in m['trees'] if c//8==r) for m in M for r in range(6)])+fmt('Bit',[1<<x for x in range(8)])+fmt('Delta',[1,8,255,248]);selected=[6,7,9,10,11,12,14,15];s+=fmt('VariantBit',[1<<selected.index(n) if n in selected else 0 for n in range(1,16)])+fmt('VariantMap',[ids[f'{n:02d}B'] if n in selected else ids[f'{n:02d}'] for n in range(1,16)])
scores=[1000-25*n for n in range(21)];s+=fmt('ScoreLo',[x&255 for x in scores])+fmt('ScoreHi',[x>>8 for x in scores])
if a.check:assert s==(R/'logic.inc').read_text();print('PARENT_LOGIC_TABLE_REGEN_PASS')
if a.output:Path(a.output).write_text(s)
if not (a.check or a.output):print(s,end='')
