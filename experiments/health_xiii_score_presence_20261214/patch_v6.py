from pathlib import Path
import shutil,subprocess,hashlib
r=Path(__file__).parent
for v in ['B','Bplus']:
 src=r/(v+'_v4');dst=r/(v+'_v6');dst.mkdir(exist_ok=True)
 for f in src.iterdir():
  if f.suffix in ('.inc','.asm','.json') and f.name not in ('wcet.json','visible_bounds.json'):shutil.copy2(f,dst/f.name)
 s=(dst/'bank3.inc').read_text();old='''UnseenActive:
 ldx map
 lda UnseenProtectedRestoreBits,x
 sta RupturePhase ; dead after Position; reference PF1 latch high bit''';new='''UnseenActive:
 ldx map
 lda UnseenProtectedRestoreBits,x
 ldy effectTimer
 bne UnseenLatchValue
 lda BottomLByEvent,x ; cosmetic-only phase: exact left PF1 bit7, not old short-event latch
UnseenLatchValue:
 sta RupturePhase ; dead after Position; reference PF1 latch high bit''';assert old in s;s=s.replace(old,new,1)
 old=''' lda effectTimer
 cmp #7
 bcc UnseenDone
 txa
 sec
 sbc #12
 cmp #3
 bcs UnseenNormal
 tay
 lda effectTimer
 cmp UnseenPeakMin,y
 bcc UnseenNormal
 cmp UnseenPeakMaxExclusive,y
 bcs UnseenNormal
 lda UnseenAltIndex,y''';new=''' tya ; Y still contains effectTimer
 cmp #7
 bcc UnseenDone
 cpx #12 ; legal map 0..14; A still holds timer
 bcc UnseenNormal
 cmp UnseenPeakMin-12,x
 bcc UnseenNormal
 cmp UnseenPeakMaxExclusive-12,x
 bcs UnseenNormal
 lda UnseenAltIndex-12,x''';assert old in s;s=s.replace(old,new,1);(dst/'bank3.inc').write_text(s)
 for suffix in ('','_2'):
  x=subprocess.run([str(r/'kit/kit/bin/dasm'),'main.asm','-f3','-or3'+suffix+'.bin','-lr3'+suffix+'.lst','-sr3'+suffix+'.sym'],cwd=dst,capture_output=True,text=True);(dst/('build'+suffix+'.log')).write_text(x.stdout+x.stderr);assert x.returncode==0,x.stdout+x.stderr
 assert (dst/'r3.bin').read_bytes()==(dst/'r3_2.bin').read_bytes();print(v,hashlib.sha256((dst/'r3.bin').read_bytes()).hexdigest())
