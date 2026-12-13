; M0/M1 share a row-dependent displacement. Player graphics and positions stay independent.
; All setup runs in existing VBLANK timer; no bank-switch during visible scanlines.
RupturePosition:
 lda #$ff
 sta RuptureRow
 lda #0
 sta ENAM0
 sta ENAM1
 lda title
 cmp #2
 bne RuptureVisible
 lda codaHi
 cmp #>1101
 bcc RuptureNoPosition
 bne RuptureVisible
 lda codaLo
 cmp #<1101
 bcc RuptureNoPosition
RuptureVisible:
 ldx map
 lda HazardRows,x
 sta RuptureRow
 lda HazardX,x
 sta RuptureX
 lda frame
 lsr
 lsr
 lsr
 and #3
 tax
 lda MotionLo,x
 sta MotionPtr
 lda MotionHi,x
 sta MotionPtr+1
 lda WidthVoidX,x
 clc
 adc RuptureX
 sta RupturePhase
 lda WidthPaleX,x
 clc
 adc RuptureX
 sta RuptureX
 ldy map
 lda HazardStone,y
 bne RuptureStoneSelect
 ldx #0
 beq RuptureNormalSelect
RuptureStoneSelect:
 ldx #1
RuptureNormalSelect:
 lda RuptureKernelLo,x
 sta RuptureK
 lda RuptureKernelHi,x
 sta RuptureK+1
 lda #$10
 sta NUSIZ0
 lda #$30
 sta NUSIZ1
 lda RuptureX
 ldx #2
 jsr Position
 lda RupturePhase
 ldx #3
 jsr Position
RuptureNoPosition:
 rts
RupturePrepareRows:
 lda #<KernelStart
 sta RowKLo+0
 sta RowKLo+1
 sta RowKLo+2
 sta RowKLo+3
 sta RowKLo+4
 sta RowKLo+5
 lda #>KernelStart
 sta RowKHi+0
 sta RowKHi+1
 sta RowKHi+2
 sta RowKHi+3
 sta RowKHi+4
 sta RowKHi+5
 lda Green
 sta RowColors+0
 sta RowColors+1
 sta RowColors+2
 sta RowColors+3
 sta RowColors+4
 sta RowColors+5
 ldx StoneRow
 cpx #6
 bcs RuptureNoStone
 lda StoneK
 sta RowKLo,x
 lda StoneK+1
 sta RowKHi,x
 lda StoneXMode
 sta RowColors,x
RuptureNoStone:
 ldx RuptureRow
 cpx #6
 bcs RuptureRowsDone
 lda RuptureK
 sta RowKLo,x
 lda RuptureK+1
 sta RowKHi,x
 ldy #29
 lda (MotionPtr),y
 sta RowColors,x
RuptureRowsDone:
 rts
Rupture0Start:
 lda #$72
 sta ENAM0
 sta ENAM1
 lda (optr),y
 sta WSYNC
Rupture0Core:
 stx NUSIZ1
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 lda (PFRight1Ptr),y
 nop
 nop
 nop
 nop
 nop
 sta PF2
 lda (PFRight2Ptr),y
 sta.w PF1
 dey
 bmi Rupture0Done
 lda (MotionPtr),y
 tax
 lda (optr),y
 jmp Rupture0CoreB
Rupture0CoreB:
 stx NUSIZ0
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 lda (PFRight1Ptr),y
 nop
 nop
 nop
 nop
 nop
 sta PF2
 lda (PFRight2Ptr),y
 sta.w PF1
 dey
 bmi Rupture0Done
 lda (MotionPtr),y
 tax
 lda (optr),y
 jmp Rupture0Core
Rupture0Done:
 lda #0
 sta ENAM0
 sta ENAM1
 jmp NextRow
RuptureStone0Start:
 lda #$72
 sta ENAM0
 sta ENAM1
 lda (optr),y
 sta WSYNC
RuptureStone0Core:
 stx NUSIZ1
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft2Ptr),y
 sta PF2
 lda Gray
 sta COLUPF
 lda (PFRight1Ptr),y
 nop
 nop
 nop
 nop
 nop
 nop
 sta PF2
 lda Green
 nop
 sta.w COLUPF
 dey
 bmi RuptureStone0Done
 lda (MotionPtr),y
 tax
 lda (optr),y
 jmp RuptureStone0CoreB
RuptureStone0CoreB:
 stx NUSIZ0
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft2Ptr),y
 sta PF2
 lda Gray
 sta COLUPF
 lda (PFRight1Ptr),y
 nop
 nop
 nop
 nop
 nop
 nop
 sta PF2
 lda Green
 nop
 sta.w COLUPF
 dey
 bmi RuptureStone0Done
 lda (MotionPtr),y
 tax
 lda (optr),y
 jmp RuptureStone0Core
RuptureStone0Done:
 lda #0
 sta ENAM0
 sta ENAM1
 jmp NextRow
HazardRows: byte $02,$02,$02,$04,$02,$05,$01,$01,$04,$04,$01,$04,$03,$00,$03,$ff
HazardX: byte $14,$74,$44,$54,$44,$74,$54,$44,$24,$34,$34,$14,$34,$74,$24,$00
HazardStone: byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$01,$00,$01,$00
MotionLo: byte <RuptureMotion0,<RuptureMotion1,<RuptureMotion2,<RuptureMotion3
MotionHi: byte >RuptureMotion0,>RuptureMotion1,>RuptureMotion2,>RuptureMotion3
RuptureKernelLo: byte <Rupture0Start,<RuptureStone0Start
RuptureKernelHi: byte >Rupture0Start,>RuptureStone0Start
WidthPaleX: byte 2,3,3,2
WidthVoidX: byte 4,5,5,4
BorderEffects:
 lda #$ff
 sta TopLMask
 sta TopRMask
 sta BottomLMask
 sta BottomRMask
 lda title
 cmp #2
 beq CodaBorderEffect
 cmp #0
 bne BorderEffectDone
 lda effectTimer
 beq BorderEffectDone
 ldx map
 lda TopLByEvent,x
 sta TopLMask
 lda TopRByEvent,x
 sta TopRMask
 lda BottomLByEvent,x
 sta BottomLMask
 lda BottomRByEvent,x
 sta BottomRMask
 rts
CodaBorderEffect:
 lda codaStage
 beq BorderEffectDone
 lda #$03
 sta TopLMask
 sta BottomRMask
BorderEffectDone:
 rts
TopLByEvent: byte $ff,$ff,$ff,$ff,$ff,$03,$ff,$ff,$ff,$ff,$03,$ff,$ff,$03,$c3
TopRByEvent: byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$03,$ff,$ff,$ff,$0f,$ff,$ff,$c3
BottomLByEvent: byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$03,$ff,$ff,$ff,$ff,$03,$ff,$ff
BottomRByEvent: byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$03,$ff,$ff,$ff,$03,$ff
