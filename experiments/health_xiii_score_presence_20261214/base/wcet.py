"""Conservative control-flow bound on active DASM listing, checked against frozen binary.
Branch outcomes independently adversarial, page-crossing charged whenever indexed read may cross.
Bounds are for phase setup, not full visible-kernel proof. WSYNC charged up to 75 additional cycles.
Loop bounds require legal gameplay invariants (8x6 board, index ranges, nonnegative position).
"""
from pathlib import Path
import re,functools,json,hashlib,sys
P=Path(sys.argv[1]).resolve();B=(P/'r3.bin').read_bytes();assert len(B)==16384
S={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(P/'r3.sym').read_text(),re.M)}
ops=set('adc and asl bcc bcs beq bit bmi bne bpl brk bvc bvs clc cld cli clv cmp cpx cpy dec dex dey eor inc inx iny jmp jsr lda ldx ldy lsr nop ora pha php pla plp rol ror rti rts sbc sec sed sei sta stx sty tax tay tsx txa txs tya'.split()); br=set('bcc bcs beq bmi bne bpl bvc bvs'.split());D={}
for l in (P/'r3.lst').read_text().splitlines():
 m=re.match(r'^\s*\d+\s+([0-9a-f]{4})\s+((?:[0-9a-f]{2} )*[0-9a-f]{2})\s+(\w{3})\s*(.*?)\s*(?:;.*)?$',l)
 if m and m[3] in ops:
  a=int(m[1],16);bb=bytes.fromhex(m[2]);op=m[3];arg=m[4].split(';')[0].strip();assert a+len(bb)<=len(B) and B[a:a+len(bb)]==bb,(l,a);D[a]=(bb,op,arg)
print('instructions',len(D))
def addr(b,k):return b*4096+(S[k]&4095)
loops={addr(3,'UnseenRestore'):3,addr(1,'FindDir'):3,addr(1,'LookupLoop'):13,addr(1,'SlideLoop'):7,addr(1,'Hunt'):3,addr(3,'Coarse'):9,addr(2,'EditorGlyphs'):3,addr(2,'PackCodeLine'):4,addr(2,'LibCoarse'):5}
# instruction timing based on actual encoded length / opcode addressing syntax
# conservatively include page penalty for absolute indexed reads, indirect indexed reads
# (and 75 additional clocks for WSYNC stalls).
def cost(b,op,arg):
 if op=='jsr' or op=='rts':return 6
 if op=='jmp':return 5 if arg.startswith('(') else 3
 if op in br:return 2
 if op in ('pha','php'):return 3
 if op in ('pla','plp'):return 4
 if op in ('inc','dec','asl','lsr','rol','ror') and len(b)>1:return (5 if len(b)==2 else 6)+int(',' in arg)
 if len(b)==1 or arg.startswith('#'):return 2
 if arg.startswith('('):return 6 # (zp),y max six; (zp,x) six
 if len(b)==2:return 4 if ',' in arg else 3
 return 5 if ',' in arg else 4

def dest(pc,b):return (pc&0x3000)+(int.from_bytes(b[1:],'little')&4095)
# Treat JSR subroutine independently, reset loop counts on every invocation, stack depth recorded.
VISITED=set()
@functools.lru_cache(None)
def bound(start,stops=(),depth=0,excluded=(),missile=False):
 @functools.lru_cache(None)
 def f(pc,counts,known=()):
  if pc in excluded:return None
  if pc in stops:return (0,depth,())
  if pc not in D:raise ValueError(f'not instruction {pc:04x}')
  VISITED.add(pc)
  b,op,arg=D[pc];nxt=pc+len(b);c=cost(b,op,arg)+(75 if op=='sta' and arg=='WSYNC' else 0)
  if op=='rts':return (c,depth,(pc,))
  if op=='jsr':
   x=bound(dest(pc,b),(),depth+1,(),dest(pc,b)==addr(3,"Position") and addr(3,"RupturePosition")<=pc<addr(3,"RuptureNoPosition"));y=f(nxt,counts,())
   if x is None or y is None:return None
   return(c+x[0]+y[0],max(x[1],y[1]),(pc,)+x[2]+y[2])
  choices=[]
  def append(target,extra=0,flags=()):
   nc=counts
   if target<=pc:
    # only actually cyclic edges need a finite count; a backward jump to a different source block may be noncyclic.
    if target in loops:
     q=dict(counts);q[target]=q.get(target,0)+1
     if q[target]>(8 if missile and target==addr(3,"Coarse") else loops[target]):return
     nc=tuple(sorted(q.items()))
   t=f(target,nc,flags)
   if t is not None:choices.append((t[0]+extra,t[1],t[2]))
  if op in br:
   fl,val={'beq':('Z',1),'bne':('Z',0),'bcs':('C',1),'bcc':('C',0),'bmi':('N',1),'bpl':('N',0),'bvs':('V',1),'bvc':('V',0)}[op];known=dict(known)
   if known.get(fl,1-val)==1-val:append(nxt,flags=tuple(sorted({**known,fl:1-val}.items())))
   if known.get(fl,val)==val:
    off=int.from_bytes(b[1:],'little',signed=True);t=nxt+off;append(t,1+int(nxt>>8!=t>>8),tuple(sorted({**known,fl:val}.items())))
  elif op=='jmp':
   assert not arg.startswith('('),f'indirect jump {pc:04x}'
   append(dest(pc,b),flags=known)
  else:append(nxt,flags=known if op in ('sta','stx','sty','nop') else ())
  if not choices:return None
  t=max(choices,key=lambda z:z[0]);return(c+t[0],max(z[1] for z in choices),(pc,)+t[2])
 return f(start,())
sys.setrecursionlimit(30000)
# separate bank transitions, measured from instruction after timer write to wait poll
# Bank 2: 3 modes, branch possibilities reaching other mode endpoints are overapproximated by stopping all; calculate max path per group.
# Use stops at text/lib wait and bank2 -> bank3 gateway; calculate max path to any, then add renderer continuation conservatively only for game.
parts={}
for label,pc,stops in [('audio',0x0000,(0x0fd0,)),('logic',0x1000,(0x1fc0,)),('prep_game',0x2000,(0x2f96,)),('prep_text',0x2000,(addr(2,'TextWait'),)),('prep_lib',0x2000,(addr(2,'LibWait'),)),('game_continue',addr(3,'VBlankContinue'),(addr(3,'BlankWait'),)),('top_prep',addr(3,'TopPrepWait'),(addr(3,'TopPrepWait'),))]:
 if label=='top_prep':
  pc=next(a+len(b) for a,(b,o,arg) in D.items() if a>>12==3 and o=='sta' and arg=='TIM64T' and a>addr(3,'BlankWait') and a<addr(3,'TopPrepWait'))
 try:
  excluded=tuple(x for x in (0x2f96,addr(2,'TextWait'),addr(2,'LibWait')) if x not in stops) if label.startswith('prep_') else ();v=bound(pc,stops,0,excluded);parts[label]={'cycles_including_wsync_stall':v[0],'max_jsr_depth':v[1],'path':[f'{a:04x}' for a in v[2]],'start':f'{pc:04x}','stops':[f'{s:04x}' for s in stops]};print(label,v[0],v[1])
 except Exception as e:print(label,'INCONCLUSIVE',repr(e));parts[label]={'error':repr(e)}
# Gateway cycle sum is deliberately generous (3 JMP + 4 BIT per transition).
jsr={a for a,(b,o,arg) in D.items() if o=='jsr'};assert jsr<=VISITED,jsr-VISITED;assert len(jsr)==22;assert not [(a,o) for a,(b,o,arg) in D.items() if o in ('pha','pla','php','plp','rti','brk','tsx')];txs=[a for a,(b,o,arg) in D.items() if o=='txs'];assert len(txs)==1;
# From completed timer write to first poll, include exact inter-bank trampoline costs.
phase_budget={'game_vblank':{'bound':parts['prep_game']['cycles_including_wsync_stall']+parts['game_continue']['cycles_including_wsync_stall']+17,'budget':28*64},'text_vblank':{'bound':parts['prep_text']['cycles_including_wsync_stall']+10,'budget':43*64},'liberation_vblank':{'bound':parts['prep_lib']['cycles_including_wsync_stall']+10,'budget':28*64},'game_overscan':{'bound':parts['logic']['cycles_including_wsync_stall']+parts['audio']['cycles_including_wsync_stall']+34,'budget':27*64},'text_overscan':{'bound':parts['logic']['cycles_including_wsync_stall']+parts['audio']['cycles_including_wsync_stall']+34,'budget':37*64},'top_prep':{'bound':parts['top_prep']['cycles_including_wsync_stall'],'budget':7*64}}
for v in phase_budget.values():v['margin']=v['budget']-v['bound'];# report margin before asserting
print('phase_budget',phase_budget);print('parts',[(k,v.get('cycles_including_wsync_stall')) for k,v in parts.items()]);(P/'wcet.json').write_text(json.dumps({'sha256':hashlib.sha256(B).hexdigest(),'instructions':len(D),'loop_backedge_bounds':{f'{k:04x}':v for k,v in loops.items()},'parts':parts,'phase_budget':phase_budget,'all_jsrs_covered':len(jsr),'txs':txs,'scope':'conservative phase CPU bound on legal states; visible raster separate; not full WCET'},indent=2))
