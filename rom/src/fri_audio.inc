
Fri_Overscan:
 lda SWCHB
 lsr
 bcs Fri_DontReset
 jmp $ffd9
Fri_DontReset:
 lda Fri_ScoreRemain
 bne Fri_AudioTimeValid
 lda #50
Fri_AudioTimeValid:
 sec
 sbc #1
 sta Fri_ScoreRemain
 eor #$ff
 clc
 adc #50
 tay
 ldx Fri_ScoreBeat
 txa
 and #3
 cmp #1
 lda #2
 sbc #0
 eor #3
 cpy #12
 bcc Fri_BassVol
 cpy #40
 bcs Fri_BassVol
 adc #1
Fri_BassVol:
 sta AUDV0
 txa
 and #3
 sta Fri_noteQuarter
 txa
 lsr
 lsr
 tax
 lda Fri_noteQuarter
 cmp #2
 bcs Fri_Latter
 txa
 and #3
 tax
 lda Fri_Root,x
 jmp Fri_NoteDecode
Fri_Latter:
 lda Fri_LatterPair,x
 ldy Fri_noteQuarter
 cpy #3
 bcc Fri_NoteDecode
 lsr
 lsr
 lsr
 lsr
Fri_NoteDecode:
 and #15
 tax
 lda Fri_TiaC,x
 sta AUDC0
 lda Fri_TiaF,x
 sta AUDF0
 ldx #6
 lda Fri_ackFrames
 bne Fri_SfxOn
 lda Fri_moveDir
 cmp #4
 bcs Fri_SfxOff
 tax
 lda Fri_Direction,x
 beq Fri_SfxOff
 tax
Fri_SfxOn:
 lda #2
 sta AUDV1
 lda Fri_TiaC,x
 sta AUDC1
 lda Fri_TiaF,x
 sta AUDF1
 bne Fri_ScoreNext
Fri_SfxOff:
 lda #0
 sta AUDV1
Fri_ScoreNext:
 lda Fri_ScoreRemain
 bne Fri_ScoreDone
 inc Fri_ScoreBeat
 lda Fri_ScoreBeat
 and #63
 sta Fri_ScoreBeat
Fri_ScoreDone:
 jmp Fri_Wait
Fri_LatterPair:
 byte $20,$04,$00,$41,$05,$40,$03,$44,$52,$04,$30,$41,$50,$00,$00,$44
Fri_TiaC:
 byte 1,12,1,1,1,6,12,12,1,12
