Fri_Load:
 ; X = 0..3, preserve physical input and independent clock.
 stx $E3
 lda #0
 sta $C4
 sta $C5
 sta $C6
 sta $C9
 sta $CF
 sta $D2
 sta $D4
 sta $D5
 sta $D6
 sta $D8
 sta $DB
 sta $DD
 lda #$FF
 sta $CE
 sta $D7
 sta $D9
 lda #2
 sta $DC
 lda #4
 sta $BF
 sta $B8
 lda #8
 sta $C1
 lda #1
 sta $BC
 sta $CC
 lda #3
 sta $BA
 lda #108
 sta $C8
 lda #72
 sta $C7
 txa
 clc
 adc #10
 sta $B9
 lda Fri_OwlY,x
 sta $BD
 sta $CD
 lda Fri_OwlDir,x
 sta $BE
 sta $BB
 lda Fri_StoneY,x
 sta $C0
 lda Fri_Polarity,x
 sta $C3
 lda Fri_ExitY,x
 sta $C2
 txa
 asl
 asl
 asl
 asl
 asl
 tay
 ldx #0
Fri_PFLoad:
 lda Fri_PF,y
 sta $80,x
 iny
 inx
 cpx #32
 bne Fri_PFLoad
 lda $E3
 asl
 asl
 asl
 tay
 ldx #0
Fri_RowsLoad:
 lda Fri_Rows,y
 sta $B0,x
 iny
 inx
 cpx #8
 bne Fri_RowsLoad
 rts
Fri_LoadEnd:
 if * > $F900
 err
 endif
