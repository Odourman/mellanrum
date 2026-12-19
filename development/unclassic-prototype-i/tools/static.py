"""Static footprint, branches and fixed atlas checks independent of native timing traces."""
from pathlib import Path
import sys,re,json,collections as C,hashlib
W=Path(sys.argv[1])
p=(W/'build1/candidate.bin').read_bytes();o=(W/'baseline/rom/src/baseline.bin').read_bytes()
sym=lambda p:{n:int(v,16) for n,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',p.read_text(),re.M)}
S=sym(W/'build1/candidate.sym');B=sym(W/'baseline/rom/src/baseline.sym')
def branches(f,raw):
 out=[]
 for l in f.read_text().splitlines():
  q=re.match(r'^\s*\d+\s+([0-9a-f]{4})\t\t +([0-9a-f]{2}) ([0-9a-f]{2})\s*\t+ *(\w+)\s+(\S+)',l,re.I)
  if not q:continue
  addr,op,off,cmd,end=q.groups();a=int(addr,16);x=int(off,16)
  if cmd not in ('bcc','bcs','beq','bmi','bne','bpl','bvc','bvs'):continue
  assert raw[a:a+2]==bytes((int(op,16),x)),(addr,l)
  t=a+2+(x if x<128 else x-256)
  assert t//4096==a//4096
  out.append([a//4096,hex(0xf000+(a&4095)),cmd,hex(0xf000+(t&4095)),end,(a+2)//256!=t//256])
 return out
def span_mark(lines,raw):
 m=re.compile(r'^\s*\d+\s+([0-9a-f]{4})(.*)$'); z=[]
 for l in lines:
  if a:=m.match(l):z.append((int(a[1],16),a[2]))
 z.append((0x4000,''))
 mark=set();pad=set()
 for i,(a,tail) in enumerate(z[:-1]):
  if a>=0x4000:continue
  b=tail.split('\t')
  if len(b)<4 or b[:2]!=['','']:continue
  q=re.match(r'((?:[0-9a-f]{2} )*[0-9a-f]{2})(\*)?',b[2].strip())
  if not q:continue
  sw=' '.join(b[3:]).strip()
  if '=' in sw:continue
  r=bytes.fromhex(q[1])
  if re.match(r'^align\b',sw):
   j=a
   while j>0 and (j-1)>>12==a>>12 and j-1 not in mark and raw[j-1]==0:j-=1
   mark.update(range(j,a));pad.update(range(j,a));continue
  assert r==raw[a:a+len(r)],(hex(a),r.hex(),raw[a:a+len(r)].hex(),sw)
  n=z[i+1][0]-a if q[2] else len(r);assert 0<n<=4096
  mark.update(range(a,a+n))
  if re.match(r'^ds(?:\.\w+)?\b',sw):pad.update(range(a,a+n))
 return [{'bank':i,'emitted':sum(j>>12==i for j in mark),'explicit_padding':sum(j>>12==i for j in pad),'non_ff_unattributed':sum(raw[j]!=0xff and j not in mark for j in range(i*4096,(i+1)*4096))} for i in range(4)]
fl=W/'build1/candidate.lst';bl=W/'baseline/rom/src/baseline.lst'
banks=[ dict(x,old=b) for x,b in zip(span_mark(fl.read_text().splitlines(),p),span_mark(bl.read_text().splitlines(),o))]
for i,q in enumerate(banks):
 a,b=p[i*4096:(i+1)*4096],o[i*4096:(i+1)*4096];q.update(physical=4096,changed=sum(x!=y for x,y in zip(a,b)),sha256=hashlib.sha256(a).hexdigest())
bk=branches(fl,p);bb=branches(bl,o)
for q in banks:
 i=q['bank'];q.update(relative_branch=len([x for x in bk if x[0]==i]),branch_page_crosses=sum(x[-1] for x in bk if x[0]==i),old_branch_page_crosses=sum(x[-1] for x in bb if x[0]==i))
(W/'evidence/resources.json').write_text(json.dumps({'banks':banks,'selected_symbols':{k:hex(S[k]) for k in ('UC_AtlasStart','UC_AtlasEnd','UC_TitleFrame','UC_ScoreBump','UC_BuildScore','UC_Enter','UC_ScoreTick','ucScore0','ucLatch','ucMode','PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo','BudgetPriority','WaitTimer')},'branch_page_crosses':[z for z in bk if z[-1]],'old_branch_page_crosses':[z for z in bb if z[-1]]},indent=2)+'\n')
print(banks)
