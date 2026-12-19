"""Generate isolated UNCLASSIC native-prototype source from the frozen source."""
from pathlib import Path
import sys,re,json
base,src,design=map(Path,sys.argv[1:]);m=next(r for r in json.loads((design/'maps.json').read_text()) if r['tag']=='T3-F06-V0')
def f(n,fn):
 p=src/n;p.write_text(fn(p.read_text()))
def rep(s,a,b):
 assert s.count(a)==1,(a,s.count(a));return s.replace(a,b)
def app(s,k,v):
 return re.sub(r'(^'+k+r':[ \t]*(?:\n +)?byte[^\n]*)',lambda m:m[1]+','+v,s,count=1,flags=re.M)
def tab16(s,k,v):
 pat=r'(^'+k+r':[ \t]*(?:\n +)?byte[^\n]*)'
 def row(q):return q[1].rsplit(',',1)[0]+','+v
 assert re.search(pat,s,re.M),k
 return re.sub(pat,row,s,count=1,flags=re.M)
def main(s):
 s=rep(s,' include "fri_ram.inc"\n include "fri_live.inc"', '''ucScore0=$f6
ucScore1=$f7
ucScore2=$f8
ucLatch=$f9
ucMode=$fa
UC_MAP=15
UC_SCORE=8''')
 s=rep(s,' include "fri_frame.inc"\n include "fri_audio.inc"',' include "uc_title.inc"')
 s=rep(s,' jmp Fri_Enter\nFri_Direction: byte 7,0,$ff,0',' jmp UC_TitleFrame') if ' jmp Fri_Enter\nFri_Direction: byte 7,0,$ff,0' in s else rep(s,' jmp Fri_Enter\nFri_Direction: byte 7,0,8,9',' jmp UC_TitleFrame')
 s=rep(s,' jmp Fri_Overscan',' jmp MusicFrame')
 s=rep(s,' bit $fff8\n bit $fff7\n org $0fe0',' nop\n nop\n nop\n bit $fff7\n org $0fe0')
 s=rep(s,' lda #0\n sta slot\n sta cursor',' lda #0\n sta ucMode\n ldx #$80\n stx ucLatch\n sta slot\n sta cursor')
 s=rep(s,' lda slot\n cmp #14\n beq BeginCoda\n lda #30',' jmp UC_WinDispatch\nUC_ClassicWin:\n lda #30')
 a={'HazardCell':'11','EventKind':'1','EventThreshold':'1','EventFrames':'36','EventFlags':'1','EventTail':'12','BudgetLoTable':str(m['budget']),'BudgetHiTable':'0','PresenceLo':'<PresenceRoom12','PresenceHi':'>PresenceRoom12','PresenceEnd':'$3f','PresenceNormal':'$02'}
 for k,v in a.items():s=app(s,k,v)
 # Move the existing priority routine without rewriting it; preserve the first alignment barrier.
 a=s.index('BudgetPriority:\n');b=s.index('\n align 256\nPresenceRoom11:',a)
 priority=s[a:b]
 s=s[:a]+'''BudgetCueXor: byte $02,$04,$08,$0c
'''+s[b:]
 s=rep(s,'ModalNormal:\n jmp CheckArmed','''ModalNormal:
 cmp #1
 bne UC_ModalScore
 jmp Fri_TitleBridge
UC_ModalScore:
 cmp #UC_SCORE
 bne UC_ModalClassic
 jmp UC_ScoreTick
UC_ModalClassic:
 jmp CheckArmed''')
 # Keep this block and the room phase tables before the next page. Four new pointer bytes.
 s=rep(s,' lda won\n bne ModalNormal\n dec frame',' lda won\n bne UC_ModalClassic\n dec frame')
 s=''.join(s.rsplit('BudgetCueXor: byte $02,$04,$08,$0c\n',1))
 s=rep(s,'OpenMenu:\n jmp Fri_SelectGame','OpenMenu:\n jmp UC_Enter')
 a=s.index('Fri_SelectGame:\n');b=s.index(' org $1fb3\n',a)
 s=s[:a]+'''Fri_SelectGame:
 sta menuChoice
 lda #3
 sta title
 jmp Disarm
UC_Enter:
 lda ucMode
 beq Fri_SelectGame
 lda #0
 sta ucScore0
 sta ucScore1
 sta ucScore2
 lda #UC_MAP
 sta slot
 jmp StartRoom
UC_WinDispatch:
 lda slot
 cmp #14
 bcc UC_WinClassic
 bne UC_ScoreWin
 jmp BeginCoda
UC_WinClassic:
 jmp UC_ClassicWin
UC_ScoreWin:
 jmp Fri_TitleBridge
'''+priority+''' if * > $ffb3
  err
 endif
'''+s[b:]
 s=rep(s,' jmp Fri_BackTitle',' jmp UC_Enter')
 mark=' org $1ffc\n rorg $fffc'
 s=rep(s,mark,''' org $1fe6
 rorg $ffe6
UC_ScoreTick:
 dec winView
 bne UC_TickReturn
 jmp StartRoom
UC_TickReturn:
 jmp ReturnRender
'''+mark)
 s=rep(s,' include "fri_place_tail.inc"','')
 a=s.index(' include "fri_kernel.inc"');b=s.index(' org $2f93',a)
 s=s[:a]+'''UC_AtlasStart:
 include "uc_atlas.inc"
UC_AtlasEnd:
 if UC_AtlasEnd-UC_AtlasStart != 576
  err
 endif
 if * > $ff93
  err
 endif
'''+s[b:]
 a=s.index(' include "fri_prepare.inc"');b=s.index(' org $2fd9',a)
 s=s[:a]+s[b:];s=rep(s,' jmp Fri_Prep',' jmp PrepFrame')
 return s
f('main.asm',main)
def logic(s):
 for k,v in {'MapOwl':m['owl'],'MapShade':m['hunter'],'MapDir':m['heading'],'MapStone':27,'MapOcc':90}.items():s=app(s,k,str(v))
 occ=[sum(1<<(x%8) for x in m['trees'] if x//8==r) for r in range(6)]
 return rep(s,'Bit:\n',' byte '+','.join(map(str,occ))+'\nBit:\n')
f('logic.inc',logic)
def mus(s):
 for k,v in {'ScoreLo':'<RoomScore10','ScoreHi':'>RoomScore10','EventSoundLo':'<EventSound10','EventSoundHi':'>EventSound10'}.items():s=app(s,k,v)
 return s
f('music_original.inc',lambda s:re.sub(r' include "fri_(owl|forest_data|load|control)\.inc"','',mus(s)))
def bank(s):
 s=app(app(s,'VTimers','43'),'ActBySlot','2')
 for k,v in {'StoneRowsG1':'3','StoneKernelLo':'<KernelStone3Start','StoneKernelHi':'>KernelStone3Start','StoneUsesGrayX':'0','HazardStone':'0'}.items():s=tab16(s,k,v)
 for k in ('TopLByEvent','TopRByEvent','BottomLByEvent','BottomRByEvent'):s=app(s,k,'$ff')
 return rep(s,' ldx #90',' ldx #112')
f('bank3.inc',bank)
f('rupture.inc',lambda s:app(s,'UnseenProtectedRestoreBits','$80'))
def terrain(s):
 for k,v in {'MapPF':'90','HazardRows':'1','HazardX':'$34'}.items():s=tab16(s,k,v)
 s=app(s,'UnseenAltIndex','90')
 t=set(m['trees'])
 for i,k in enumerate(('PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo')):
  rows=[(29 if i%2==0 else 32)*((8*r+2*i in t)+2*(8*r+2*i+1 in t)) for r in range(6)]
  if i==1:rows[3]=0xc0
  match=re.search(r'^'+k+r':\n(?: byte [^\n]*\n)+',s,re.M);assert match,k
  vals=[int(x,16) for x in re.findall(r'\$([a-f0-9]{2})',match[0])]
  assert len(vals)==114 and not vals[112]
  vals[90:96]=rows
  s=s[:match.start()]+k+':\n'+''.join(' byte '+','.join(f'${x:02x}' for x in vals[j:j+16])+'\n' for j in range(0,len(vals),16))+s[match.end():]
 return s
f('terrain_g.inc',terrain)
def textg(s):
 s=rep(s,' cmp #4\n beq EditorUI',' cmp #4\n beq EditorUI\n cmp #UC_SCORE\n bne UC_NotScore\n jmp UC_BuildScore\nUC_NotScore:')
 s=rep(s,' cmp #254\n bne CheckErrorBand',' cmp #252\n bne UC_NotLabel\n jmp UC_LabelSetup\nUC_NotLabel:\n cmp #254\n bne CheckErrorBand')
 for a,b in [(' include "fri_prep_palette.inc"',' if * > $f300'),(' include "fri_shadow.inc"',' if * > $f400')]:
  s=s[:s.index(a)]+s[s.index(b):]
 return s
f('text_g.inc',textg)
def tdata(s):
 s=rep(s,' byte $00,$00,$05,$00,$00,$00,$00,$0a',' byte $00,$00,$05,$00,$fc,$00,$00,$0a')
 s=rep(s,'$1e,$00,$00,$ff,$00,$00\nGlyph:','$1e,$00,$00,$ff,$00,$00\n byte 0,0,$ff,0,0,0\nGlyph:')
 s=rep(s,' include "fri_atlas.inc"',' include "uc_label.inc"')
 return s
f('text_data_g.inc',lambda s:tdata(s).replace(' include "fri_prep_tables.inc"',''))
def lib(s):
 for k in ('place','wing_data','helpers','cursor','prep_end','prep_visible'):s=s.replace(f' include "fri_{k}.inc"','')
 # Keep the Liberation kernel/table entries at the original bank/page boundaries.
 s=rep(s,' align 128\nLibLandLine:',' ds $f900-*,0\nLibLandLine:')
 s=rep(s,'LibWingOffset: byte 0,30,60,30','LibWingOffset: byte 0,30,60,30\n include "uc_score.inc"')
 return s
f('liberation.inc',lib)
vals=b''.join(bytes.fromhex(l) for l in (design/'atlas.hex').read_text().splitlines())+bytes.fromhex((design/'budgets.hex').read_text())
assert len(vals)==576
(src/'uc_atlas.inc').write_text('; Static placement witness only. Not referenced by runtime.\n'+''.join(' byte '+','.join(f'${v:02x}' for v in vals[i:i+16])+'\n' for i in range(0,len(vals),16)))
# Six PF values matching TIA order on each 20-bit half. 3x5 glyph + space.
G={'C':['111','100','100','100','111'],'L':['100','100','100','100','111'],'A':['010','101','111','101','101'],'S':['111','100','111','001','111'],'I':['111','010','010','010','111'],'U':['101','101','101','101','111'],'N':['101','111','111','111','101']}
def reg(bits):
 return [sum(int(v)<<i for v,i in zip(bits[:4],range(4,8))),sum(int(v)<<i for v,i in zip(bits[4:12],range(7,-1,-1))),sum(int(v)<<i for v,i in zip(bits[12:],range(8)))]
vv=[]
for word in ('CLASSIC','UNCLASSIC'):
 for y in range(5):
  ss='0'.join(G[c][y] for c in word);a=(40-len(ss))//2;ss=('0'*a+ss).ljust(40,'0')
  vv.append(reg(ss[:20])+reg(ss[20:]))
src.joinpath('uc_label_data.inc').write_text(''.join(f'UC_Label{i}: byte '+','.join(f'${x[i]:02x}' for x in vv)+'\n' for i in range(6)))
