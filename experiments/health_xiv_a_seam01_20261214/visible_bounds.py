"""Frozen kernel line-path upper bounds (legal Y/X table ranges)."""
from wcet import D,S,B,P,addr,cost,dest,br
from pathlib import Path
import functools,json,hashlib
# Prior exact-SHA pointer-window exhaustiveness is a required input.
A={'rom_sha256':hashlib.sha256(B).hexdigest()}
read=lambda b,k,n:B[addr(b,k):addr(b,k)+n]
for k in ('PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo'):
 v=read(3,k,114);assert len(v)==114 and all(x%32==0 and x+29<=255 for x in v)
for i in range(4):assert (S[f'RuptureMotion{i}']&255)+29<=255
# Max legal index of active ROM table reads on visible paths.
idx={'SidePF':29,'BorderPF0':9,'BorderPF1':9,'BorderPF2':9,'BottomPF0':9,'BottomPF1':9,'BottomPF2':9,'PFLeft1Lo':113,'PFLeft2Lo':113,'PFRight1Lo':113,'PFRight2Lo':113,'BandTable':29,'CursorBand':3,'LabelL0':59,'LabelL1':59,'LabelL2':59,'LabelR0':59,'LabelR1':59,'LabelR2':59,'LibSkyColor':146,'LibOwl':89,'LibLandPF0':63,'LibLandPF1':63,'LibLandPF2':63,'LibLandRight1':63,'LibLandRight2':63}
page_safe={k:((S[k]&255)+v<=255) for k,v in idx.items()};page_safe['BottomPF1-1']=(((S['BottomPF1']-1)&255)+9<=255);assert all(v or k=="PFRight1Lo" for k,v in page_safe.items()),page_safe
virt={addr(3,k) for k in ('Rupture0Core','Rupture0CoreB','RuptureStone0Core','RuptureStone0CoreB')}
starts=[addr(3,k) for k in ('KernelStart','KernelStone2Start','KernelStone3Start','KernelStone3aStart','KernelStone4Start','KernelStone6Start','Rupture0Start','RuptureStone0Start')]+([addr(3,'Rupture0StartLate')] if 'Rupture0StartLate' in S else [])
# visible scope, ending before overscan bank gateway. top timer interval analyzed in wcet.py.
# At an actual WSYNC, execution resumes at next scanline; next WSYNC write must occur by cycle76.
# For rupture alternate no-WSYNC cores, the continuing branch must consume exactly76.
def visible(a):
 return (addr(3,'BottomLatchTail')<=a<addr(3,'WaitTimer') if 'BottomLatchTail' in S else False) or addr(3,'FirstFast')<=a<addr(3,'Position') or addr(3,'TopBorder')<=a<addr(3,'OverscanWait') or addr(3,'KernelStone2Start')<=a<addr(3,'GreenByProfile') or addr(3,'Rupture0Start')<=a<addr(3,'BorderEffects') or addr(2,'TextStaticLine')<=a<addr(2,'BandTable') or addr(2,'LibSkyLine')<=a<addr(2,'LibWingOffset')
ws={a for a,(b,o,arg) in D.items() if visible(a) and o=='sta' and arg=='WSYNC'}
stop={0x3fb0,0x2fb0}
def c(a):
 b,o,arg=D[a];v=cost(b,o,arg)
 if arg in ('(optr),y','(hptr),y','(PFLeft1Ptr),y','(PFLeft2Ptr),y','(PFRight1Ptr),y','(PFRight2Ptr),y','(MotionPtr),y'):return 5
 if len(b)==3 and o=='lda' and page_safe.get(arg.split(',')[0],False):return 4
 return v
@functools.lru_cache(None)
def walk(a,known=()):
 if a in stop:return ((0,'overscan',()),)
 if a in virt:return ((0,'virtual',()),)
 if a in ws:return ((c(a),'wsync',(a,)),)
 if not visible(a):raise RuntimeError('escaped',hex(a),D.get(a))
 b,o,arg=D[a];n=a+len(b);v=c(a);choices=[]
 def add(target,extra=0,k=()):
  for cycles,typ,path in walk(target,k):choices.append((v+extra+cycles,typ,(a,)+path))
 if o in br:
  fl,val={'beq':('Z',1),'bne':('Z',0),'bcs':('C',1),'bcc':('C',0),'bmi':('N',1),'bpl':('N',0),'bvs':('V',1),'bvc':('V',0)}[o];d=dict(known)
  if o=='bne' and arg=='RowSetupBody':d['Z']=0
  if d.get(fl,1-val)==1-val:add(n,k=tuple(sorted({**d,fl:1-val}.items())))
  if d.get(fl,val)==val:
   t=n+int.from_bytes(b[1:],'little',signed=True);add(t,1+int(n>>8!=t>>8),tuple(sorted({**d,fl:val}.items())))
 elif o=='jmp':
  if arg.startswith('('):
   assert arg=='(RowKernel)';
   for s in starts:add(s,k=known)
  else:add(dest(a,b),k=known)
 else:
  d=dict(known); y=d.get('Y'); k={}
  if o in ('sta','stx','sty','nop'):k=d
  elif o=='ldy':
   if arg.startswith('#'):
    q=arg[1:]; y=int(q[1:],16) if q.startswith('$') else int(q); k={'Y':y,'Z':int(y==0),'N':int(y>=128)}
  elif o in ('iny','dey') and y is not None:
   y=(y+(1 if o=='iny' else -1))&255;k={'Y':y,'Z':int(y==0),'N':int(y>=128)}
  elif o=='cpy' and y is not None and arg.startswith('#'):
   q=arg[1:]; v2=int(q[1:],16) if q.startswith('$') else int(q); k={'Y':y,'Z':int(y==v2),'C':int(y>=v2),'N':int(((y-v2)&255)>=128)}
  elif o not in ('tay','ldy','iny','dey') and y is not None:k={'Y':y}
  add(n,k=tuple(sorted(k.items())))
 # keep highest path for each endpoint class
 return tuple(max((z for z in choices if z[1]==typ),key=lambda z:z[0]) for typ in sorted(set(z[1] for z in choices)))
res=[]
for a in sorted(ws):
 b,_,_=D[a];n=a+len(b)
 try:
  v=walk(n);res.append({'start':hex(a),'kind':'wsync','bounds':[{'cycles':z[0],'end':z[1]} for z in v]})
 except Exception as e:res.append({'start':hex(a),'kind':'wsync','error':str(e)})
for a in sorted(virt):
 b,o,arg=D[a];n=a+len(b)
 try:
  v=[(c(a)+z[0],z[1],z[2]) for z in walk(n)];res.append({'start':hex(a),'kind':'rupture','bounds':[{'cycles':z[0],'end':z[1]} for z in v]})
 except Exception as e:res.append({'start':hex(a),'kind':'rupture','error':str(e)})
print('line bounds',len(res));print(json.dumps(res,indent=2));(P/'visible_bounds.json').write_text(json.dumps({'rom_sha256':A['rom_sha256'],'page_safe':page_safe,'scope':'line bounds from actual WSYNC and rupture virtual line starts; table index and pointer proofs conditional on legal state; excludes timer setup and init','results':res},indent=2))
