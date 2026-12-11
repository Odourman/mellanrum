"""Regenerate fixed map and packed password tables; no binary input."""
import argparse,json
from pathlib import Path
R=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
M=json.loads((R/'locked_maps.json').read_text()); P=json.loads((R/'password_table.json').read_text())
assert len(M)==15 and len(P['codes'])==14
assert [c['room'] for c in P['codes']]==list(range(2,16))
def fmt(name,x):return name+':\n'+''.join(' byte '+','.join(f'${v:02x}' for v in x[i:i+16])+'\n' for i in range(0,len(x),16))
s='; Generated fixed selected map data, 15 maps only.\n'
for name,field in [('MapOwl','owl'),('MapShade','hunter'),('MapDir','heading'),('MapStone','stone')]:s+=fmt(name,[m[field] for m in M])
s+=fmt('MapOcc',[6*i for i in range(len(M))])+fmt('Occ',[sum(1<<(c%8) for c in m['trees'] if c//8==r) for m in M for r in range(6)])+fmt('Bit',[1<<x for x in range(8)])+fmt('Delta',[1,8,255,248])
for j,n in enumerate(['CodeHi','CodeLo']):s+=fmt(n,[c['packed_bcd'][j] for c in P['codes']])
ui=''.join('Code'+n+'UI: byte '+','.join(str(c['packed_bcd'][j]) for c in P['codes'])+'\n' for j,n in enumerate(['Hi','Lo']))
if a.check:
 assert (R/'logic.inc').read_text()==s
 assert (R/'password_ui.inc').read_text()==ui
else:
 (R/'logic.inc').write_text(s);(R/'password_ui.inc').write_text(ui)
print('FIXED_LOGIC_TABLE_REGEN_PASS')
