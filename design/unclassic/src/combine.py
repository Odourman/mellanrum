"""Combine independently certified early mixed bands and later smoother bands."""
from pathlib import Path
import hashlib,json,itertools
P=Path(__file__).resolve().parents[1]/'results'
j=lambda p:json.loads(p.read_text())
early=j(P/'maps.json'); late=j(P/'iteration1/maps.json')
maps=early[:64]+late[64:]
assert len(maps)==128 and len({tuple(m['trees']) for m in maps})==128
bases=[set(m['trees']) for m in maps if m['variant']==0]
s=min(len(a^b) for a,b in itertools.combinations(bases,2))
assert s>=5,s
atlas=bytearray()
for i in range(0,len(maps),4):
 b=maps[i];atlas.extend(sum(1<<(c%8) for c in b['trees'] if c//8==r) for r in range(6))
 v=b['owl'] | b['hunter']<<6 | b['heading']<<12
 atlas.extend(v.to_bytes(2,'little'))
 for j2 in range(1,4):
  u,v=maps[i+j2]['delta'];atlas.extend((u|v<<6).to_bytes(2,'little'))
for k,m in enumerate(maps):
 a=atlas[(k//4)*14:(k//4+1)*14];r={u for u in range(48) if a[u//8] & 1<<(u%8)}
 v=int.from_bytes(a[6:8],'little');assert (v&63,v>>6&63,v>>12)==(m['owl'],m['hunter'],m['heading'])
 if k%4:
  x=int.from_bytes(a[6+2*(k%4):8+2*(k%4)],'little');r=(r-{x&63})|{x>>6}
 assert r==set(m['trees'])
(P/'maps.json').write_text(json.dumps(maps,indent=2)+'\n')
(P/'atlas.hex').write_text('\n'.join(atlas[i:i+14].hex() for i in range(0,len(atlas),14))+'\n')
(P/'budgets.hex').write_text(bytes(m['budget'] for m in maps).hex()+'\n')
q=j(P/'selection.json');q.update(atlas_sha=hashlib.sha256(atlas).hexdigest(),budget_table_sha=hashlib.sha256(bytes(m['budget'] for m in maps)).hexdigest(),source_bands={'early_1_2':'mixed-iteration2','late_3_4':'steady-iteration1'},minimum_cross_family_tree_hamming=s,variants_attempted_total=667+543,reason='Preserve early P1 diversity and avoid the second deck’s deeper planner difficulty cliff.')
(P/'selection.json').write_text(json.dumps(q,indent=2)+'\n')
print(f'128 distinct maps; minimum interfamily tree Hamming distance {s}; 448+128 data bytes')
