"""SOURCE_ONLY: verify frozen ROM untouched, padding intervals and atlas data roundtrip."""
from pathlib import Path
import sys,json,hashlib
M=json.loads(Path(sys.argv[1]).read_text());rom=Path(sys.argv[2]).read_bytes();O=Path(sys.argv[3])
R='5112cc17ad0ae8e32cf0eb9a85be9a540ecb7a521b163c966ad459fd3bf20de2'
assert len(rom)==16384 and hashlib.sha256(rom).hexdigest()==R
assert len(M)==128 and [sum(x['tier']==i for x in M) for i in range(1,5)]==[32]*4
assert len({x['global_family'] for x in M})==128
geo=[bytearray() for _ in range(4)]; pose0=bytearray();pose1=bytearray();budget=bytearray()
for i,m in enumerate(M):
 t=m['tier']-1;assert t==i//32
 assert (m['stone'],m['hazard'])==(27,11)
 trees=set(m['trees'])
 assert all(p//8!=3 and max(abs(p%8-3),abs(p//8-3))>1 and p!=11 for p in trees)
 for r in (0,1,2,4,5):geo[t].append(sum(1<<(p%8) for p in trees if p//8==r))
 j,h,d,B=m['owl'],m['hunter'],m['heading'],m['budget']
 assert 1<=B<=255 and max(j,h)<48 and max(d,0)<4
 pose0.append(j|((h&3)<<6));pose1.append((h>>2)|(d<<4));budget.append(B)
for i,m in enumerate(M):
 a,b=pose0[i],pose1[i]
 assert [a&63,((b&15)<<2)|(a>>6),(b>>4)&3,budget[i]]==[m['owl'],m['hunter'],m['heading'],m['budget']]
 assert sorted(p for j,r in enumerate((0,1,2,4,5)) for p in range(r*8,r*8+8) if geo[i//32][i%32*5+j]&(1<<(p&7)))==m['trees']
L=[]; out=[]
for n,(b,addr,data) in enumerate([(0,addr,data) for addr,data in zip((0xf640,0xf740,0xf840,0xff00),geo)]+[(2,0xfd99,pose0),(2,0xfe19,pose1),(2,0xfe99,budget)]):
 q=(addr&4095)+4096*b;z=q+len(data)
 assert (addr&4095)+len(data)<=0xff6 and set(rom[q:z]) in ({0},{255})
 L.append(dict(bank=b,start=f'{addr:04x}',end_inclusive=f'{addr+len(data)-1:04x}',bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),frozen_fill=f"{rom[q]:02x}"))
 out.append(f'# Bank {b}, address {addr:04x}: plain table data\n'+'\n'.join(data[k:k+16].hex() for k in range(0,len(data),16)))
O.mkdir(exist_ok=True,parents=True)
(O/'ATLAS-DATA.hex').write_text('\n\n'.join(out)+'\n')
(O/'PLACERING.json').write_text(json.dumps(dict(frozen_rom=R,source_only=True,not_a_rom=True,size_data=sum(x['bytes'] for x in L),records=len(M),ranges=L,roundtrips_all=128),indent=2)+'\n')
