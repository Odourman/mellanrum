#!/usr/bin/env python3
"""Verify exactly permitted ROM byte deltas and all constant actual template spans."""
import collections,hashlib,json,pathlib,re,sys
P=pathlib.Path
old,new,allow=P(sys.argv[1]),P(sys.argv[2]),P(sys.argv[3])
x,y=[(d/'candidate.bin').read_bytes() for d in (old,new)]
assert len(x)==len(y)==16384
j=json.loads(allow.read_text())
assert {int(k):(v[0],v[1]) for k,v in j.items()}=={i:(a,b) for i,(a,b) in enumerate(zip(x,y)) if a!=b}
base,final=[{k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(d/'candidate.sym').read_text(),re.M)} for d in (old,new)]
assert base==final,'symbol address drift'
assert all(x[i:i+10]==y[i:i+10] for i in [b*4096+0xff6 for b in range(4)])
b={k:final[k]-0xf000 for k in ('PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo')}
for k,addr in b.items():
 assert (addr&255)+113<256
 assert min(y[0x3000+addr:0x3000+addr+114])==0
 assert all(j+29<256 for j in y[0x3000+addr:0x3000+addr+114])
 assert x[0x3000+addr+90:0x3000+addr+96]==y[0x3000+addr+90:0x3000+addr+96]
print(json.dumps({'baseline':hashlib.sha256(x).hexdigest(),'candidate':hashlib.sha256(y).hexdigest(),'changed':len(j),'tables':dict(collections.Counter(v[2] for v in j.values())),'bank_diff':dict(collections.Counter(int(k)//4096 for k in j)),'identical_symbols':len(final),'f6_hotspots_and_vectors':'PASS','pf_pages_and_ROM_template_indices':'PASS','cpu_code_ram_registers_and_assets':'byte-identical outside data allowlist'},indent=2))
