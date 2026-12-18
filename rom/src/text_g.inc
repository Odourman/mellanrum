; Fixed campaign UI. Uses original timing-tested PF kernels, no decimal arithmetic.
TextScreen:
 lda #0
 sta CTRLPF
 lda title
 cmp #1
 beq TitleUI
 cmp #3
 beq MenuUI
 cmp #4
 beq EditorUI
 ; CODE_SHOW: immutable packed code for next room, slot indexes destination code.
 jmp ModalCodeIndex
 nop
 ldx slot
CodeIndexReady:
 lda CodeHiUI,x
 sta numHi
 lda CodeLoUI,x
 sta numLo
 jsr UnpackCode
 jmp BuildCode
TitleUI:
 lda #0
 sta textMode
 jmp TextReady
MenuUI:
 lda menuChoice
 beq MenuStartUI
 lda #12
 bne MenuModeUI
MenuStartUI:
 lda #6
MenuModeUI:
 sta textMode
 jmp TextReady
EditorUI:
 lda #18
 sta textMode
 ldx #3
EditorGlyphs:
 lda editDigits,x
 tay
 lda DigitIndex,y
 sta digits,x
 dex
 bpl EditorGlyphs
 jmp PackCode
UnpackCode:
 lda numHi
 lsr
 lsr
 lsr
 lsr
 tax
 lda DigitIndex,x
 sta digits
 lda numHi
 and #15
 tax
 lda DigitIndex,x
 sta digits+1
 lda numLo
 lsr
 lsr
 lsr
 lsr
 tax
 lda DigitIndex,x
 sta digits+2
 lda numLo
 and #15
 tax
 lda DigitIndex,x
 sta digits+3
 rts
BuildCode:
PackCode:
 ldx #0
PackCodeLine:
 lda #0
 sta TextL1,x
 ldy digits
 lda GlyphReverse,y
 ldy digits+1
 ora GlyphRevHigh,y
 sta TextL2,x
 ldy digits+2
 lda GlyphRevHigh,y
 sta TextR1,x
 ldy digits+3
 lda GlyphHigh,y
 sta TextR2,x
 inc digits
 inc digits+1
 inc digits+2
 inc digits+3
 inx
 cpx #5
 bne PackCodeLine
TextReady:
 lda #0
 sta GRP0
 sta GRP1
 sta PF0
 sta PF1
 sta PF2
 sta COLUBK
 lda #$0c
 sta COLUPF
 lda #6
 sta rowsLeft
TextWait:
 lda INTIM
 bne TextWait
 jmp TextBand
DigitIndex: byte 0,5,10,15,20,25,30,35,40,45
CursorBand: byte 40,45,50,55
 include "password_ui.inc"
 include "fri_prep_palette.inc"
Fri_RenderLead:
 nop
 jmp Fri_RenderPlay
 if * > $f300
  err
 endif
 align 256
TextStaticLine:
 sta WSYNC
 lda LabelL0,x
 sta PF0
 lda LabelL1,x
 sta PF1
 lda LabelL2,x
 sta PF2
 nop
 nop
 lda LabelR0,x
 sta PF0
 nop
 nop
 lda LabelR1,x
 sta PF1
 lda LabelR2,x
 sta PF2
 dey
 bne TextStaticLine
 inx
 dec textPhase
 beq TextStaticDone
 ldy #4
 bne TextStaticLine
TextStaticDone:
 jmp TextBandDone
TextBand:
 sta WSYNC
 lda #0
 sta PF0
 sta PF1
 sta PF2
 sta VBLANK
 ldy #5
TextBandTopGap:
 sta WSYNC
 dey
 bne TextBandTopGap
 lda #5
 sta textPhase
 lda #6
 sec
 sbc rowsLeft
 clc
 adc textMode
 tax
 lda BandTable,x
 cmp #255
 beq NumericSetup
 cmp #254
 bne CheckErrorBand
 ldx cursor
 lda CursorBand,x
 jmp StaticSetup
CheckErrorBand:
 cmp #253
 bne StaticSetup
 lda errorFlag
 beq StaticSetup
 lda #35
StaticSetup:
 tax
 sta WSYNC
 ldy #4
 jmp TextStaticLine
NumericSetup:
 ldx #0
 sta WSYNC
 ldy #4
 jmp TextNumericCenterLine
 include "fri_shadow.inc"
 include "fri_prep_wing.inc"
 include "fri_prep_glyph.inc"
Fri_Background:
 lda Fri_soundStep
 lsr
 lsr
 lsr
 and #6
 ora #2
 sta COLUBK
 rts
 if * > $f400
  err
 endif
 align 256
TextNumericCenterLine:
 ; Right PF0 bridges center; five-digit scores do not split at middle.
 sta WSYNC
 lda #0
 sta PF0
 lda TextL1,x
 sta PF1
 lda TextL2,x
 sta PF2
 nop
 nop
 nop
 lda TextR1,x
 sta PF0
 nop
 nop
 lda TextR2,x
 sta PF1
 nop
 lda #0
 sta PF2
 dey
 bne TextNumericCenterLine
 inx
 dec textPhase
 beq TextNumericCenterDone
 ldy #4
 bne TextNumericCenterLine
TextNumericCenterDone:
 jmp TextBandDone
TextBandDone:
 sta WSYNC
 lda #0
 sta PF0
 sta PF1
 sta PF2
 ldy #4
TextBandBottomGap:
 sta WSYNC
 dey
 bne TextBandBottomGap
 dec rowsLeft
 beq TextRowsDone
 jmp TextBand
TextRowsDone:
 sta WSYNC
 lda #2
 sta VBLANK
 lda #0
 sta PF0
 sta PF1
 sta PF2
 sta GRP0
 sta GRP1
 lda INTIM
 lda #37
 sta TIM64T
 jmp $ffb0
 include "text_data_g.inc"
