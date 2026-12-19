"""Cross-check selected atlas, code/data, occupied geometry, size and F6 endpoints."""
import json,re,hashlib,sys
from pathlib import Path
w=Path(sys.argv[1]); rom=Path(sys.argv[2]).read_bytes()
sym={r.split()[0].lower():int(r.split()[1],16) for r in Path(sys.argv[3]).read_text().splitlines() if re.match(r'^\w+\s+[0-9a-f]{4}\s',r)}
maps=json.loads((w/'model/maps.json').read_text())
render=json.loads((w/'evidence/PF-row-index.json').read_text())
assert len(rom)==16384 and len(maps)==8
assert len(set(tuple(m['trees']) for m in maps))==8
assert len(set((m['tier'],m['family']) for m in maps))==8
def b(bank,addr,n=1):
 return rom[bank*4096+(addr&4095):bank*4096+(addr&4095)+n]
def named(bank,key,n=1):return b(bank,sym[key.lower()],n)
def h(x):return hashlib.sha256(x).hexdigest()
for k,m in enumerate(maps):
 for col,table in [('owl','UCOwl'),('hunter','UCShade'),('heading','UCHeading')]:
  assert named(2,table,8)[k]==m[col]
 assert named(1,'UCBudget',8)[k]==m['budget']
 rowmask=named(1,'Occ',138)[90+6*k:96+6*k]
 for r in range(6):
  assert set((r*8+i) for i in range(8) if rowmask[r]&(1<<i))==set(j for j in m['trees'] if j//8==r)
  ix=b(3,0xff00+render['bases'][k]+r)[0]
  assert ix==render['rowRemap'][6*k+r]
  assert 0xff00+render['bases'][k]+r<0xfff6
  for i,s in enumerate(('PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo')):
   t=set(m['trees'])
   offset=0xc0 if i==1 and r==3 else (29 if i%2==0 else 32)*((8*r+2*i in t)+2*(8*r+2*i+1 in t))
   assert named(3,s,ix+1)[-1]==offset
 assert m['stone']==27 and m['hazard']==11 and rowmask[3]==0
 assert all(max(abs(x%8-3),abs(x//8-3))>1 for x in m['trees'])
assert named(1,'HazardCell',16)[15]==11
assert named(3,'HazardRows',16)[15]==1 and named(3,'HazardX',16)[15]==0x34
assert b(1,0xffb9,3)==bytes.fromhex('2cf8ff') and b(2,0xffbc)[0]==0x4c
assert b(2,0xffd3,3)==bytes.fromhex('2cf7ff') and b(1,0xffd6)[0]==0x4c
for k in range(4):assert b(k,0xfffc,4)==bytes.fromhex('e0ffe0ff')
for label in ['ucscore0','ucscore1','ucscore2','ucrngl','ucmode','ucrngh']:assert 0xf6<=sym[label]<=0xfb
assert named(3,'BottomEndSync',4)[2]==0xd0 and sym['bottomendsync']>>8==sym['bottomborder']>>8
print(json.dumps(dict(rom=h(rom),bytes=len(rom),mapper='NTSC F6',banks=[h(rom[k:k+4096]) for k in range(0,len(rom),4096)],maps_and_geometry_checks='PASS',mask_and_render_row_count=48,f6_endpoints='PASS',ram_static={'uc_rng_lo':'$f9, title latch reused','uc_rng_hi':'$fb, only new persistent byte','uc_mode':'$fa, title mode or live map','score':'$f6–$f8','lowest allowed stack slot':'$fc'}),indent=2))
