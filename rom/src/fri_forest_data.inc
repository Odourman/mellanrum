Fri_PF:
 byte $ff,$ff,$66,$66,$00,$00,$00,$00,$00,$00,$00,$00,$ee,$77,$44,$22,$0e,$00,$04,$00,$0e,$00,$04,$00,$00,$70,$00,$20,$ff,$ff,$66,$66
 byte $ff,$ff,$66,$66,$00,$00,$00,$00,$00,$30,$00,$20,$00,$03,$00,$02,$00,$33,$00,$22,$06,$00,$04,$00,$00,$00,$00,$00,$ff,$ff,$66,$66
 byte $ff,$ff,$66,$66,$e0,$00,$40,$00,$00,$03,$00,$02,$e0,$73,$40,$22,$06,$00,$04,$00,$00,$03,$00,$02,$06,$70,$04,$20,$ff,$ff,$66,$66
 byte $ff,$ff,$66,$66,$60,$07,$40,$02,$00,$37,$00,$22,$00,$37,$00,$22,$00,$07,$00,$02,$6e,$00,$44,$00,$60,$07,$40,$02,$ff,$ff,$66,$66
Fri_Rows:
 byte $1f,$01,$01,$1f,$05,$05,$11,$1f
 byte $1f,$01,$11,$09,$19,$05,$01,$1f
 byte $1f,$03,$09,$1b,$05,$09,$15,$1f
 byte $1f,$0b,$19,$19,$09,$07,$0b,$1f
Fri_OwlY:
 byte $04,$05,$02,$04
Fri_OwlDir:
 byte $01,$00,$00,$00
Fri_StoneY:
 byte $05,$03,$05,$04
Fri_Polarity:
 byte $00,$01,$00,$00
 if * > $F800
 err
 endif
Fri_ExitY: byte 2,3,2,3
Fri_FireNew:
 inc Fri_prevFire
 lda Fri_cursorX
 sta Fri_fireX
 lda Fri_cursorY
 sta Fri_fireY
 lda #3
 sta Fri_ackType
 lda #18
 sta Fri_ackFrames
 rts

Fri_AdvanceEntryAudio:
 dec Fri_ScoreRemain
 bpl Fri_EntryRemValid
 lda #49
 sta Fri_ScoreRemain
 rts
Fri_EntryRemValid:
 bne Fri_EntryClockDone
 inc Fri_ScoreBeat
Fri_EntryClockDone:
 rts
