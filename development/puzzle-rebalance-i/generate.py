#!/usr/bin/env python3
"""Regenerate isolated room data without changing game logic or renderer timing.
Usage: generate.py BASE_ROM_DIR BASE_SRC OUTPUT_SRC BASELINE_JSON SELECTED_JSON
Selected file: [{...map fields..., "budget": N}, ...] in original slot order.
Build separately and compare every changed physical byte with allowlist.json.
"""
import json,pathlib as P,re,shutil,sys
D,S,O,B,N=map(P.Path,sys.argv[1:]); raw=(D/'candidate.bin').read_bytes()
sym={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(D/'candidate.sym').read_text(),re.M)}
base,sel=map(lambda p:json.loads(p.read_text()),(B,N))
assert len(base)==len(sel)==15
assert not O.exists();shutil.copytree(S,O)
spec={
 'logic.inc':(1,{'MapOwl':15,'MapShade':15,'MapDir':15,'Occ':90}),
 'main.asm':(1,{'BudgetLoTable':15,'BudgetHiTable':15}),
 'terrain_g.inc':(3,dict.fromkeys(('PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo'),114)),
}
tables={};offsets={}
for fn,(bank,rs) in spec.items():
 for k,t in rs.items():
  j=4096*bank+sym[k]-0xf000
  offsets[k]=j;tables[k]=list(raw[j:j+t]);assert len(tables[k])==t
pf_names=list(spec['terrain_g.inc'][1])
lock_fields=('id','act','stone','hazard','kind','threshold','frames','flags','tail','password')
for i,(b,n) in enumerate(zip(base,sel)):
 assert all(b[k]==n[k] for k in lock_fields)
 trees=set(n['trees']);changed=set(b['trees'])^trees
 assert len(trees)==len(n['trees']) and all(0<=c<48 for c in trees)
 assert not trees&{n['owl'],n['hunter'],n['hazard'],n['stone']}
 assert len({n['owl'],n['hunter'],n['hazard'],n['stone']})==4 and n['heading'] in range(4)
 assert all(c//8 not in (0,5,n['stone']//8,n['hazard']//8) for c in changed)
 assert 0<n['budget']<65536
 for k,f in [('MapOwl','owl'),('MapShade','hunter'),('MapDir','heading')]:tables[k][i]=n[f]
 tables['BudgetLoTable'][i]=n['budget']%256;tables['BudgetHiTable'][i]=n['budget']//256
 for r in range(6):
  ix=i*6+r;tables['Occ'][ix]=sum(1<<(c%8) for c in trees if c//8==r)
  for p,k in enumerate(pf_names):
   c=8*r+2*p;table=tables[k]
   if not {c,c+1}&changed:continue
   offs=(0,29,58,87) if p%2==0 else (0,32,64,96)
   expect=offs[(c in b['trees'])+2*(c+1 in b['trees'])]
   new=offs[(c in trees)+2*(c+1 in trees)]
   assert table[ix]==expect,(i,r,p,table[ix],expect)
   assert new+29<256
   if i>=12:
    alt=96+(i-12)*6+r
    assert table[alt]==expect,(i,r,p,'protected alt')
    table[alt]=new
   table[ix]=new
changes={}
for fn,(bank,rs) in spec.items():
 p=O/fn;source=p.read_text()
 for k,n in rs.items():
  multiline=re.search(r'^'+k+r':[^\S\n]*\n(?:[ \t]+byte [^\n]*\n)+',source,re.M)
  single=None if multiline else re.search(r'^'+k+r':[ \t]+byte [^\n]*\n',source,re.M)
  m=multiline or single
  assert m,(fn,k)
  assert len(re.findall(r'(?:\$[0-9a-f]{2}|\b[0-9]+\b)',m[0][len(k)+1:],re.I))==n,(fn,k)
  def line(xs):return ' byte '+','.join(f'${q:02x}' for q in xs)+'\n'
  vv=tables[k];new=(k+':\n'+''.join(line(vv[i:i+16]) for i in range(0,n,16))) if multiline else k+':'+line(vv)
  source=source[:m.start()]+new+source[m.end():]
  off=offsets[k]
  for i,v in enumerate(vv):
   if v!=raw[off+i]:changes[str(off+i)]=[raw[off+i],v,k]
 p.write_text(source)
(O.parent/'allowlist.json').write_text(json.dumps(changes,indent=2)+'\n')
print('Allowed physical bytes:',len(changes),'(not a build or native test)')
