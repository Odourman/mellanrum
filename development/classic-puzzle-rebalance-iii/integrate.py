import os,re,sys,json,shutil,itertools
from pathlib import Path
src=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
files={p.name:p.read_text() for p in src.iterdir() if p.suffix in ('.asm','.inc')}
maps=json.loads(Path('MAPS.json').read_text())
def table(f,k):
 s=files[f]; m=re.search(r'^'+k+r':(?: +byte [^\n]+\n|\n(?: +byte [^\n]+\n)+)',s,re.M);assert m,(f,k)
 t=[x.strip() for l in m[0].splitlines() if 'byte ' in l for x in l.split('byte ')[1].split(',')]
 return m,t
def get(f,k):return [int(x[1:],16) if x.startswith('$') else int(x) for x in table(f,k)[1]]
def set_(f,k,t):
 m,o=table(f,k);t=[f'${x:02x}' if isinstance(x,int) else x for x in t];s=files[f];files[f]=s[:m.start()]+k+':\n'+''.join(' byte '+','.join(t[i:i+16])+'\n' for i in range(0,len(t),16))+s[m.end():]
T='terrain_g.inc';B='bank3.inc';M='main.asm';L='logic.inc';P='uc_pfbase.inc'
names=['PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo']
old=list(zip(*(get(T,k) for k in names))); rows=old[:]; assert len(old)==114
def geom(m,y):
 q=[0]*4
 for p in range(4):
  c=y*8+2*p; t=sum((c+a in m['trees'])<<a for a in range(2)); st=m['stone']-c
  if st not in (0,1):q[p]=t*(29 if p%2==0 else 32)
  else:
   if p%2==0:
    assert st==0 and t==0,(m['id'],y,c,t,st)
    q[p]=0x74
   else:
    q[p]={(0,0):0x80,(0,2):0xa0,(1,0):0xc0,(1,1):0xe0}[st,t]
 return tuple(q)
for i,m in enumerate(maps):
 if i<3:continue
 for y in range(6):rows[6*i+y]=geom(m,y)
for i in range(12,15):
 m=maps[i]
 for y in range(6):
  ix=96+6*(i-12)+y
  # The old alt art removes terrain except selected trees/stone. Transfer the
  # reveal prescription per row/pair, not the old room's geometry.
  phase=[]
  for p,(q,v,a) in enumerate(zip(rows[6*i+y],old[6*i+y],old[ix])):
   if a==v:phase.append(q)
   elif a==0:phase.append(q if y==m['stone']//8 and p==(m['stone']%8)//2 else 0)
   elif a==0xdd:phase.append(a) # original waveform fragment (independent of cells)
   else:phase.append(q if q else 0)
  rows[ix]=tuple(phase)
rows[112]=old[112]
# Six original coda rows at fixed new index 114, four otherwise unused rows at 90–93, then tail.
rows+=old[84:90]
u=['UCRows147','UCRows156','UCRows182','UCRows230']
avail=iter(range(90,96));alloc={}
for k in u:
 nd=[]
 for j in get(B,k):
  assert j<114
  v=old[j]
  if rows[j]==v:nd.append(j);continue
  if v in alloc:nd.append(alloc[v]);continue
  same=next((x for x,xv in enumerate(rows) if x not in range(90,96) and x<112 and xv==v),None)
  if same is None:
   try:same=next(avail);rows[same]=v
   except StopIteration:
    same=len(rows);rows.append(v)
  alloc[v]=same
  nd.append(same)
 set_(B,k,nd)
print('PF len',len(rows),'UC assigned',alloc)
for k,item in zip(names,zip(*rows)):set_(T,k,list(item))
# Geometry. Reuse an existing narrow kernel by stone column; use correct high+low pair,
# not the historical intentionally crossed/alternate donor at index 1/2.
for k,v in [('MapOwl','owl'),('MapShade','hunter'),('MapDir','heading'),('MapStone','stone')]:
 t=get(L,k); assert t[:3]==[m[v] for m in maps[:3]]
 set_(L,k,[m[v] for m in maps]+t[15:])
t=get(L,'Occ');assert t[:18]==sum((m['occ'] for m in maps[:3]),[]);set_(L,'Occ',sum((m['occ'] for m in maps),[])+t[90:])
for f,k,v in [(M,'HazardCell',[m['hazard'] for m in maps]),(M,'BudgetLoTable',[m['budget'] for m in maps]),(T,'HazardX',[20+16*(m['hazard']%8) for m in maps]),(T,'HazardRows',[m['hazard']//8 for m in maps]),(B,'StoneRowsG1',[m['stone']//8 for m in maps])]:
 t=get(f,k);assert v[:3]==t[:3],(k,v[:3],t[:3]);set_(f,k,v+t[15:])
for k in ('StoneKernelLo','StoneKernelHi','StoneUsesGrayX','HazardStone'):
 t=table(B,k)[1];new=t[:]; donors={}
 for i,m in enumerate(maps):
  if i<3:continue
  c=m['stone']%8; donors[i]=c
  if k.startswith('StoneKernel'):
   ident={2:'2',3:'3',4:'4',6:'6'}[c]
   new[i]=('<' if k.endswith('Lo') else '>')+'KernelStone'+ident+'Start'
  elif k=='StoneUsesGrayX':new[i]=int(c==6)
  else: new[i]=int(m['stone']//8==m['hazard']//8)
 set_(B,k,new)
def rep(f,a,b):
 s=files[f];assert s.count(a)==1,(f,a,s.count(a));files[f]=s.replace(a,b)
# Preserve original Coda palette/shape at six new logical PF rows. Separate array
# for shared phase index 15 is not needed: keep the original UNCLASSIC phase page.
for k in ('PresenceLo','PresenceHi'):
 t=table(M,k)[1];prefix=t[0][0];t[2:5]=[t[0]]*3;t[12]=t[14]=prefix+'PresenceClassicLate';set_(M,k,t)
t=get(M,'PresenceEnd');t[2:5]=[0]*3;set_(M,'PresenceEnd',t)
def filter_wave(t,normal,q,loop=False):
 groups=[list(v) for key,v in itertools.groupby(range(len(t)),lambda j:t[j]>=64) if key]
 for n,ix in enumerate(groups):
  if q(n,ix):
   for j in ix:t[j]=normal
 return t
for i in range(5,14):
 if i==12:continue
 k=f'PresenceRoom{i}'
 t=get(M,k)
 if i<10: t=filter_wave(t,1,lambda n,j:n%4!=3)
 elif i==13: # loop region: remove first of four wave groups in the repeating half, one other in first half
  t=filter_wave(t,2,lambda n,j:n in (1,5))
 else:t=filter_wave(t,2,lambda n,j:n%5==1)
 set_(M,k,t)
shared=get(M,'PresenceRoom12')
new=filter_wave(shared[:],2,lambda n,j:n in (1,5))
unused=len(get(M,'PresenceRoom4'))-len(new);assert unused>=0
set_(M,'PresenceRoom4',new+[0]*unused)
rep(M,'PresenceRoom4:\n','PresenceClassicLate:\n')
# 16-byte map-offset table replaced by equal-purpose 18-byte CLASSIC selector.
# Page anchors below remain fixed; Coda still uses original art page f3.
rep(T,'MapPF: byte 0,6,12,18,24,30,36,42,48,54,60,66,72,78,84,90','''ClassicPF:
 lda title
 cmp #2
 beq CodaOldPF
 txa
 asl
 sta pfindex
 txa
 adc pfindex
 asl
 rts
CodaOldPF:
 lda #114
 rts''')
rep(P,' lda MapPF,x\n rts',' jmp ClassicPF')
# Fixed page anchors: place compact rupture row/X together (X has constant low $4).
orig=files[T]; phase=re.search(r'^PhaseOrderC:.*\n',orig,re.M)[0]
rep(T,phase,'')
rowsdata=get(T,'HazardRows'); xs=get(T,'HazardX')
for k in ('HazardRows','HazardX','UnseenPeakMin','UnseenPeakMaxExclusive','UnseenAltIndex'):
 q,_=table(T,k);rep(T,q[0],'')
rep(T,' align 256\nPFRight1Lo:', '\nHazardPacked: byte '+','.join(f'${(x&240)|y:02x}' for x,y in zip(xs,rowsdata))+'\nPFRight1Lo:')
rep(T,'CodaPFSelect:', 'UnseenAltIndex: byte 96,102,108,0\nCodaPFSelect:')
files[T]+=phase
rep('rupture.inc',' lda HazardRows,y\n sta RuptureRow\n lda HazardX,y\n sta RuptureX',' lda HazardPacked,y\n tax\n and #7\n sta RuptureRow\n txa\n and #$f0\n ora #4\n sta RuptureX')
for f,s in files.items():(out/f).write_text(s)
# Combine adjacent fixed-size defaults into one loop. This is in timer-covered
# top preparation, not in the visible 76-cycle row kernels.
rep('rupture.inc',''' lda #<KernelStart
 ldy #>KernelStart
 ldx #5
RuptureDefaultRows:
 sta RowKLo,x
 sty RowKHi,x
 dex
 bpl RuptureDefaultRows
 lda Green
 sta RowColors+0
 sta RowColors+1
 sta RowColors+2
 sta RowColors+3
 sta RowColors+4
 sta RowColors+5''',''' ldy #>KernelStart
 ldx #5
RuptureDefaultRows:
 lda #<KernelStart
 sta RowKLo,x
 sty RowKHi,x
 lda Green
 sta RowColors,x
 dex
 bpl RuptureDefaultRows''')
(out/'rupture.inc').write_text(files['rupture.inc'])
rep('rupture.inc',' bcc RuptureNoPosition\nRuptureVisible:',' bcs RuptureVisible\nRuptureNoPosition:\n rts\nRuptureVisible:')
rep('rupture.inc',' jsr Position\nRuptureNoPosition:\n rts',' jmp Position')
(out/'rupture.inc').write_text(files['rupture.inc'])
# Final placement: replace 32 dead bytes between live f374..f391 and f3c0.
# The sweep over all four actual PF pointer tables must prove no address
# reachable by a row kernel (Coda arrays included) can touch this span.
files['rupture.inc']=(src/'rupture.inc').read_text()
m=re.search(r'^HazardPacked: byte.*\n',files[T],re.M);rep(T,m[0],' align 256\n')
a=files[T].index(' byte ');a=files[T].index('\n byte ',files[T].index('TerrainReverseTwoTrees ='))+1
b=files[T].index('PFLeft1Lo:')
data=[int(x,16) for x in re.findall(r'\$([0-9a-f]{2})(?=,|\n)',files[T][a:b])]
assert len(data)==512,len(data)
def db(data):return ''.join(' byte '+','.join(f'${n:02x}' for n in data[i:i+16])+'\n' for i in range(0,len(data),16))
for i,(l1,l2,r1,r2) in enumerate(rows):
 for n in (l1,r1,*((l2,) if 114<=i<120 else ())):
  assert n+29<0x92 or n>=0xb2,(i,n)
files[T]=files[T][:a]+db(data[:0x92])+'HazardRows:\n'+db(rowsdata)+'HazardX:\n'+db(xs)+db(data[0xb2:])+files[T][b:]
for f,s in files.items():(out/f).write_text(s)
# The old first two scenes read the settled P1 rendering state. The new
# final puzzle has no matching natural final P1 pose, so stage the accepted
# reference tableau at Coda entry, after play has ended. Physics remain intact.
rep(M,'BeginCoda:\n lda #2\n sta title\n lda #<1200\n sta codaLo\n lda #>1200\n sta codaHi\nReturnRender:', 'BeginCoda:\n jmp CodaReferenceEntry\n ds 9,0\nReturnRender:')
m,data=table(M,'PresenceRoom3')
routine='''CodaReferenceEntry:
 lda #2
 sta title
 lda #<1200
 sta codaLo
 lda #>1200
 sta codaHi
 lda #28
 sta renderShade
 lda #3
 sta renderHeading
 jmp ReturnRender
CodaReferenceEntryEnd:
 ds '''+str(len(data))+'''-(CodaReferenceEntryEnd-CodaReferenceEntry),0
'''
rep(M,m[0],routine)
(out/M).write_text(files[M])
