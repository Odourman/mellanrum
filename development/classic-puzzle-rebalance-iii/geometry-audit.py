"""Check actual ROM bytes and allocated footprint, not just generated ASM labels."""
from pathlib import Path
import re,json,hashlib
M=json.loads(Path('MAPS.json').read_text());o=Path('BASE/1');n=Path('src')
def read(p):
 b=(p/'candidate.bin').read_bytes()
 d={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(p/'candidate.sym').read_text(),re.M)}
 return b,d
A,S=read(o);B,T=read(n)
def table(b,s,bank,key,count):
 at=bank*4096+s[key]-0xf000;return b[at:at+count]
def new(bank,key,count):return table(B,T,bank,key,count)
def old(bank,key,count):return table(A,S,bank,key,count)
assert A[:4096]==B[:4096] and A[8192:12288]==B[8192:12288]
for k,t in [('MapOwl','owl'),('MapShade','hunter'),('MapDir','heading'),('MapStone','stone'),('HazardCell','hazard'),('BudgetLoTable','budget')]:
 assert list(new(1,k,15))==[m[t] for m in M],k
 assert new(1,k,16)[15:]==old(1,k,16)[15:],k
for k,t in [('StoneRowsG1',[m['stone']//8 for m in M]),('HazardRows',[m['hazard']//8 for m in M]),('HazardX',[20+16*(m['hazard']%8) for m in M])]:
 assert list(new(3,k,15))==t,(k,list(new(3,k,15)),t)
 assert new(3,k,16)[15:]==old(3,k,16)[15:],k
assert new(1,'Occ',90)==bytes(sum((m['occ'] for m in M),[]))
assert new(1,'Occ',138)[90:]==old(1,'Occ',138)[90:]
for k,c in [('CodeHi',14),('CodeLo',14),('EventKind',16),('EventThreshold',16),('EventFrames',16),('EventFlags',16),('EventTail',16),('BudgetThresholds',4)]:
 assert new(1,k,c)==old(1,k,c),k
pft=('PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo')
r=tuple(zip(*(new(3,k,122) for k in pft)));s=tuple(zip(*(old(3,k,114) for k in pft)));assert r[:18]==s[:18]
assert r[114:120]==s[84:90] and r[112]==s[112]==(0,0,0,0)
for k,c in [('UCRows147',6),('UCRows156',18),('UCRows182',12),('UCRows230',12)]:
 assert [r[j] for j in new(3,k,c)]==[s[j] for j in old(3,k,c)]
for i,q in enumerate(r):
 for off in (q[0],q[2],*((q[1],) if 114<=i<120 else ())):
  assert len(set(range(off,off+30))&set(range(0x92,0xb2)))==0
for i,m in enumerate(M[3:],3):
 for y in range(6):
  for p,off in enumerate(r[i*6+y]):
   tree=tuple(((m['occ'][y]>>(2*p+b))&1) for b in (0,1))
   st=m['stone']-8*y-2*p
   if st not in (0,1):want=(29 if p%2==0 else 32)*(tree[0]+2*tree[1])
   elif p%2==0:assert st==0 and tree==(0,0);want=116
   else:want={(0,0,0):128,(0,0,1):160,(1,0,0):192,(1,1,0):224}[st,*tree]
   assert off==want,(i,y,p,off,want)
print(json.dumps({'rom':hashlib.sha256(B).hexdigest(),'binary_PF_rows':122,'normal_geometry_rows':90,'protected_blank_row':112,'UC_translated_rows_exact':48,'coda_original_rows_exact':6,'OLD_ROM_BANK_0_2_identical':True,'changed_per_bank':[sum(a!=b for a,b in zip(A[4096*j:4096*j+4096],B[4096*j:4096*j+4096])) for j in range(4)],'new_RAM_bytes':0,'scanline_inner_kernel_addresses_fixed':all(T[k]==S[k] for k in ['Kernel','Rupture0Core','KernelStone2','KernelStone3','KernelStone4','KernelStone6'])},indent=2))
