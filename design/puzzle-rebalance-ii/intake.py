#!/usr/bin/env python3
"""Verify frozen ROM and room symbols without writing a ROM."""
from pathlib import Path
import re, json, hashlib, sys
root=Path(__file__).resolve().parent
rom=Path(sys.argv[1]).read_bytes()
sym={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',Path(sys.argv[2]).read_text(),re.M)}
m=json.loads((root/'inputs/rebalance1.json').read_text())
intake=json.loads((root/'inputs/intake.json').read_text())
assert len(rom)==intake['rom_size']==16384 and hashlib.sha256(rom).hexdigest()==intake['sha256']
def data(bank,k,n):
 i=bank*4096+sym[k]-0xf000
 return list(rom[i:i+n])
for i,r in enumerate(m):
 for k,l in dict(owl='MapOwl',hunter='MapShade',heading='MapDir',stone='MapStone',hazard='HazardCell',kind='EventKind',threshold='EventThreshold',frames='EventFrames',flags='EventFlags',tail='EventTail').items():
  assert r[k]==data(1,l,15)[i],(r,l)
 assert r['budget']==data(1,'BudgetLoTable',15)[i]+256*data(1,'BudgetHiTable',15)[i]
 occ=data(1,'MapOcc',15)[i]; bits=data(1,'Occ',90)[occ:occ+6];assert r['trees']==[j for j in range(48) if bits[j//8] & (1<<(j%8))]
 if i:assert r['password']==f"{data(1,'CodeHi',14)[i-1]:02x}{data(1,'CodeLo',14)[i-1]:02x}"
for x,v in intake['playfield'].items():assert data(3,x,114)==v['bytes'] and sym[x]==v['cpu']
print('MODEL INPUT VERIFIED:',intake['sha256'],len(m),'rooms')
