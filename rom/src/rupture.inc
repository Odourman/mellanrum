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
 ldy map
 lda HazardRows,y
 sta RuptureRow
 lda HazardX,y
 sta RuptureX
 lda title
 ora contactTimer
 ora deathTimer
 ora won
 bne RuptureReferencePhase
 lda frame
 lsr
 and #7
 tax
 lda PhaseOrderC,x
 tax
 jmp RupturePhaseSelected
RuptureReferencePhase:
 lda frame
 lsr
 lsr
 lsr
 and #3
 tax
RupturePhaseSelected:
 lda MotionLo,x
 sta MotionPtr
 lda #>RuptureMotion0
 sta MotionPtr+1
 lda WidthVoidX,x
 clc
 adc RuptureX
 sta RupturePhase
 lda WidthPaleX,x
 clc
 adc RuptureX
 sta RuptureX
 ldx HazardStone,y
 ; The historical late entry is selected only when the rupture row keeps
 ; its ordinary PF index. An erased FRY row incurs one extra branch cycle.
 ; Direct entry uses zero-page ENAM0 (one less cycle) and avoids the late JMP.
 cpx #2
 bne RuptureKernelSelected
 lda presencePhase
 ldy RuptureRow
RuptureEraseBit:
 lsr
 dey
 bpl RuptureEraseBit
 bcc RuptureKernelSelected
 ldx #0
RuptureKernelSelected:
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
 inx ; Position preserves X, previously 2
 jsr Position
RuptureNoPosition:
 rts
RupturePrepareRows:
 lda #<KernelStart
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
 if * > $fd19
 err
 endif
 ds $fd19-*,0
Rupture0Start:
 lda #$72
 sta ENAM0
 sta ENAM1
Rupture0StartSync:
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
 stx ENAM0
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
 sta.w ENAM0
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
 stx ENAM0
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
BorderEffects:
 lda #$ff
 sta TopLMask
 sta TopRMask
 sta BottomLMask
 sta BottomRMask
 sta RupturePhase ; reference latch, event path overwrites from restore table
 lda title
 cmp #2
 beq CodaBorderEffect
 tay ; Z test only, Y dead until next use
 bne BorderEffectDone
 lda candidate
 beq BorderEffectDone
 jmp UnseenActive
UnseenProtectedRestoreBits: byte $80,$80,$80,$80,$80,$82,$80,$81,$80,$0a,$81,$82,$84,$06,$83,$80,$80
 ; former four-byte padding consumed by reference latch stores
CodaBorderEffect:
 lda codaStage
 beq BorderEffectDone
 lda #$03
 sta TopLMask
 sta BottomRMask
 sta RupturePhase
BorderEffectDone:
 rts
