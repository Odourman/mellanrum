#!/usr/bin/env python3
"""Regenerate the approved II campaign from clean Rebalance I tables.
Usage: implement.py BASELINE_DIR DESIGN_DIR SOURCE_DIR ALLOWLIST_JSON
SOURCE_DIR must initially be the exact baseline source. No build is performed.
"""
import json,re,hashlib,sys
from pathlib import Path
base,design,src,out=map(Path,sys.argv[1:])
r=(base/'baseline.bin').read_bytes()
assert len(r)==16384 and hashlib.sha256(r).hexdigest()=='539c70493385bbf00a5282860c4cd5fa7369a907d03b6e9cdb0ea99897cdf26f'
sym={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(base/'baseline.sym').read_text(),re.M)}
old=json.loads((design/'inputs/rebalance1.json').read_text())
new=json.loads((design/'results/selected.json').read_text())
model=json.loads((design/'results/comparison.json').read_text())['II']
assert [m['graph']['L'] for m in model]==[3,13,14,15,14,14,16,15,15,16,21,17,21,22,24]
assert [m['budget'] for m in new]==[40,54,54,57,54,50,44,40,65,50,54,69,57,62,82]
assert all(new[0][k]==old[0][k] for k in old[0] if k in new[0])
pf=('PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo')
visual=('StoneRowsG1','StoneKernelLo','StoneKernelHi','StoneUsesGrayX','HazardStone','HazardRows','HazardX')
spec={
   'logic.inc':(1,dict(MapOwl=15,MapShade=15,MapDir=15,MapStone=15,Occ=90)),
   'main.asm':(1,dict(HazardCell=15,BudgetLoTable=15)),
   'bank3.inc':(3,dict.fromkeys(visual[:5],16)),
   'terrain_g.inc':(3,dict(dict.fromkeys(pf,114),HazardRows=16,HazardX=16)),
}
d={};off={}
for _,(bn,tables) in spec.items():
 for k,n in tables.items():
  off[k]=bn*4096+sym[k]-0xf000
  d[k]=list(r[off[k]:off[k]+n])
orig={k:vv[:] for k,vv in d.items()}
donors={1:11,2:12,3:13}
for i,(a,b) in enumerate(zip(old,new)):
 for k in ('id','act','kind','threshold','frames','flags','tail','password'): assert a[k]==b[k],(i,k)
 assert len({b[k] for k in ('owl','hunter','stone','hazard')})==4
 assert not set(b['trees']) & {b[k] for k in ('owl','hunter','stone','hazard')}
 for k,f in dict(MapOwl='owl',MapShade='hunter',MapDir='heading',MapStone='stone',HazardCell='hazard',BudgetLoTable='budget').items(): d[k][i]=b[f]
 if i in donors:
  j=donors[i]
  for k in ('owl','hunter','heading','stone','hazard','trees'): assert b[k]==old[j][k],(i,j,k)
  for k in visual: d[k][i]=orig[k][j]
 else:
  assert (a['stone'],a['hazard'])==(b['stone'],b['hazard'])
 for q in range(6):
  ix=6*i+q
  d['Occ'][ix]=sum(1<<(c%8) for c in b['trees'] if c//8==q)
  for p,k in enumerate(pf):
   if i in donors:
    d[k][ix]=orig[k][6*donors[i]+q]
    continue
   cell=q*8+p*2
   vv=set(a['trees']);ww=set(b['trees'])
   if not {cell,cell+1}&(vv^ww):continue
   assert q not in (0,5,b['stone']//8,b['hazard']//8)
   stride=32 if p%2 else 29
   oldptr=stride*((cell in vv)+2*(cell+1 in vv))
   newptr=stride*((cell in ww)+2*(cell+1 in ww))
   assert orig[k][ix]==oldptr,(i,q,k)
   d[k][ix]=newptr
   if i>=12:
    alt=96+(i-12)*6+q
    assert orig[k][alt]==oldptr
    d[k][alt]=newptr
changes={}
for fn,(bn,tables) in spec.items():
 p=src/fn;t=p.read_text()
 for k,n in tables.items():
  multi=re.search(r'^'+k+r':[^\S\n]*\n(?:[ \t]+byte [^\n]*\n)+',t,re.M)
  m=multi or re.search(r'^'+k+r':[ \t]+byte [^\n]*\n',t,re.M)
  assert m,(fn,k)
  old_tokens=[x.strip() for x in re.sub(r'^'+k+r':','',m[0]).replace('byte','').strip().replace('\n',',').split(',')]
  assert len(old_tokens)==n,(fn,k,len(old_tokens))
  tok=old_tokens[:]
  for i,val in enumerate(d[k]):
   if val!=orig[k][i]:
    if k in ('StoneKernelLo','StoneKernelHi'):tok[i]=old_tokens[donors[i]]
    else:tok[i]=f'${val:02x}'
    changes[str(off[k]+i)]=[orig[k][i],val,k]
  if tok==old_tokens:continue
  # Preserve original rows (including symbolic kernel references).
  j=iter(tok)
  def row(a):return a[1]+','.join(next(j) for _ in a[2].split(','))
  s=re.sub(r'(byte )([^\n]*)',row,m[0])
  t=t[:m.start()]+s+t[m.end():]
 if fn=='main.asm':
  tag='BudgetReload:\n lda slot\n beq BudgetReloadSame\n dec slot\n'
  assert t.count(tag)==1
  t=t.replace(tag,'BudgetReload:\n lda slot\n beq BudgetReloadSame\n bit slot ; keep the current campaign slot, same instruction length\n')
  pos=4096+sym['BudgetReload']-0xf000+4
  assert r[pos]==0xc6
  changes[str(pos)]=[0xc6,0x24,'BudgetReload keep slot']
 p.write_text(t)
out.write_text(json.dumps(changes,indent=2)+'\n')
print(f'{len(changes)} permitted byte changes; slot 01 data and unaffected tables preserved')
