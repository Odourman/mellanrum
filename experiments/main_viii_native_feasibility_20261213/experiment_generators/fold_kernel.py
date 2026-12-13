from pathlib import Path
import re
R=Path(__file__).parent;D=R/'combined';B=R/'combined_unfolded';s=(B/'rupture.inc').read_text();p=(B/'r3.asm').read_text().replace('RupturePhase=$f5','RupturePhase=$f5\nMotionPtr=$bd ; prep position scratch dead after bank2 -> bank3')
s=s.replace(' lda InitialOffset,x\n clc\n adc RuptureX',' lda MotionLo,x\n sta MotionPtr\n lda MotionHi,x\n sta MotionPtr+1\n lda #4\n clc\n adc RuptureX').replace(' txa\n ora #4\n tax',' ldx #1').replace(' beq RuptureNormalSelect\n ldx #1',' bne RuptureStoneSelect\n ldx #0\n beq RuptureNormalSelect\nRuptureStoneSelect:\n ldx #1')
a=s.index('Rupture1Start:');b=s.index('RuptureStone0Start:');s=s[:a]+s[b:];a=s.index('RuptureStone1Start:');b=s.index('HazardRows:');s=s[:a]+s[b:];s=s.replace('lda RuptureMotion0,y','lda (MotionPtr),y').replace(' lda (optr),y\n bit Green\n jmp Rupture0Late',' lda (optr),y\n nop\n jmp Rupture0Late').replace(' lda (optr),y\n bit Green\n jmp RuptureStone0Late',' lda (optr),y\n nop\n jmp RuptureStone0Late')
s=s[:s.index('InitialOffset:')]+'''MotionLo: byte <RuptureMotion0,<RuptureMotion1,<RuptureMotion2,<RuptureMotion3
MotionHi: byte >RuptureMotion0,>RuptureMotion1,>RuptureMotion2,>RuptureMotion3
RuptureKernelLo: byte <Rupture0Start,<RuptureStone0Start
RuptureKernelHi: byte >Rupture0Start,>RuptureStone0Start
'''
(D/'rupture.inc').write_text(s);(D/'r3.asm').write_text(p)
