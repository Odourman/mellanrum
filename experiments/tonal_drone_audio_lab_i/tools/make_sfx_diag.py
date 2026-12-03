from pathlib import Path
import subprocess,json,shutil,hashlib
R=Path(__file__).parent; V=R/'v2/B';O=R/'sfx_diag';O.mkdir(exist_ok=True)
# Isolated SFX: same final bank0 code, only suppress two channel-0 volume writes.
s=(V/'rom/f6/bank0_score.asm').read_text();assert s.count('sta AUDV0')==2;s=s.replace('sta AUDV0','sta $E0 ; DIAGNOSTIC ONLY mute physical channel 0');(O/'bank0.asm').write_text(s)
# 90 frames/case. Inputs are synthetic RAM states in a non-game diagnostic ROM.
cases=[('Flight / blue',1,1,3,0,0,2,3,0xff,0xff),('Red activation',1,0,0,1,1,4,3,0xff,0xff),('Attraction / red flight',1,0,3,0,0,2,3,0xff,0xff),('Magnetic hold',1,0,5,0,0,4,3,0xff,0xff),('Blue release',1,1,0,1,1,4,3,0xff,0xff),('Mirror tree opens',1,1,0,1,1,2,3,0x24,0xff),('Tree restore',1,1,0,1,1,2,3,0xff,0xff),('Regrowth',1,1,1,0,0,2,3,0xff,0xff),('Blocked owl',1,1,4,0,0,2,3,0xff,0xff),('Denied action',1,1,0,1,2,2,3,0xff,0xff),('Exit / transition',2,1,0,0,0,2,3,0xff,0xff),('FRI right',4,1,0,0,0,2,3,0xff,0),('FRI down / silence',4,1,0,0,0,2,3,0xff,1),('FRI left',4,1,0,0,0,2,3,0xff,2),('FRI up',4,1,0,0,0,2,3,0xff,3),('FRI FIRE',4,1,0,1,3,2,3,0xff,0xff)]
# mode, polarity, usedFire, ack enable, ackType, fireX, fireY, slot0Key, moveDir
code='''        processor 6502
        ORG $F000
Reset:
        sei
        cld
        ldx #$FF
        txs
        lda #0
        ldx #$7F
Clear:
        sta $80,x
        dex
        bpl Clear
        lda #0
        sta $19
        sta $1A
Frame:
        lda #2
        sta $00
        sta $01
        sta $02
        sta $02
        sta $02
        lda #0
        sta $00
        lda #43
        sta $0296
        ldx $80
        lda ModeTable,x
        sta $B8
        lda PolarityTable,x
        sta $C3
        lda UsedTable,x
        sta $D4
        lda TypeTable,x
        sta $D6
        lda XTable,x
        sta $F2
        lda YTable,x
        sta $F3
        lda SlotTable,x
        sta $D7
        lda MoveTable,x
        sta $CE
        lda #4
        sta $BF
        lda #3
        sta $C0
        sta $BD
        lda #2
        sta $BC
        cpx #3
        bne NotHold
        lda $81
        cmp #48
        bcs NotHold
        lda #4
        sta $BC
NotHold:
        lda #0
        sta $D5
        lda AckTable,x
        beq AckDone
        lda $81
        cmp #18
        bcs AckDone
        lda #18
        sec
        sbc $81
        sta $D5
AckDone:
        lda #0
        sta $C7
        sta $C9
        lda $81
        cmp #48
        bcs NoBeat
        lda #48
        sec
        sbc $81
        sta $C7
        lda #72
        sec
        sbc $81
        sta $C9
NoBeat:
        ; FRI held tone for the first 48 frames only.
        lda $81
        cmp #48
        bcc DirectionOK
        lda #$FF
        sta $CE
DirectionOK:
        inc $F0
        bne NoCarry
        inc $CB
NoCarry:
        jsr $FEF0
WaitVB:
        lda $0284
        bne WaitVB
        sta $02
        lda #0
        sta $01
        ldx #192
Visible:
        sta $02
        dex
        bne Visible
        lda #2
        sta $01
        inc $81
        lda $81
        cmp #90
        bcc NoNext
        lda #0
        sta $81
        inc $80
        lda $80
        cmp #16
        bcc NoNext
        lda #0
        sta $80
NoNext:
        ldx #30
OS:
        sta $02
        dex
        bne OS
        jmp Frame
'''
for i,k in enumerate(['Mode','Polarity','Used','Ack','Type','X','Y','Slot','Move'],1):code+=k+'Table:\n        dc.b '+','.join(f'${c[i]:02x}' for c in cases)+'\n'
code+='''        ORG $FEF0
        lda $FFF6
        nop
        nop
        nop
        ORG $FF99
        rts
        ORG $FF9D
        jmp Reset
        ORG $FFFC
        dc.w Reset,Reset
''';(O/'bank3.asm').write_text(code)
for i in [0,3]:subprocess.run([str(R/'TOOLS/bin/dasm'),str(O/f'bank{i}.asm'),'-f3','-o'+str(O/f'bank{i}.bin'),'-l'+str(O/f'bank{i}.lst'),'-s'+str(O/f'bank{i}.sym')],check=True)
rom=b''.join((O/f'bank{i}.bin' if i in (0,3) else V/'build1'/f'bank{i}.bin').read_bytes() for i in range(4));assert len(rom)==16384;(O/'SFX_DIAGNOSTIC_F6.bin').write_bytes(rom);(O/'schedule.json').write_text(json.dumps({'diagnostic':True,'source_product_sha':hashlib.sha256((V/'build1/MELLANRUM_16K_NTSC_F6.bin').read_bytes()).hexdigest(),'sha':hashlib.sha256(rom).hexdigest(),'events':[dict(case=i,name=c[0],start=i*90,end=(i+1)*90,ram=c[1:]) for i,c in enumerate(cases)]},indent=2))
