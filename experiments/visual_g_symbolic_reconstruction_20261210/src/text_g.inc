; Reconstructed Visual G text routines. Timing and layout fixed to original G.
TextTitle:
 ; Title displays selected/rolling 3-digit code, other numeric buffers cleared.
 lda #0
 sta textMode
 ldx #59
ClearTitleBuffer:
 sta TextL1,x
 dex
 bpl ClearTitleBuffer
 lda selected
 beq RollingCode
 lda codeSelect
 jmp TitleCode
RollingCode:
 lda frame
TitleCode:
 sta numLo
 lda #0
 sta numHi
 lda #10
 sta textIndex
 lda #1
 sta textFmt
 jsr BuildNumber
 jmp TextReady
TextWin:
 lda #1
 sta textMode
 lda #0
 sta textIndex
 sta textFmt
 lda roomLo
 sta numLo
 lda roomHi
 sta numHi
 jsr BuildNumber
 lda totalLo
 sta numLo
 lda totalHi
 sta numHi
 lda #5
 sta textIndex
 jsr BuildNumber
 lda seed
 sta numLo
 lda #0
 sta numHi
 lda #10
 sta textIndex
 lda #1
 sta textFmt
 jsr BuildNumber
 jmp TextReady
TextResult:
 lda #2
 sta textMode
 lda #0
 sta textIndex
 sta textFmt
 lda totalLo
 sta numLo
 lda totalHi
 sta numHi
 jsr BuildNumber
 lda recordLo
 sta numLo
 lda recordHi
 sta numHi
 lda #5
 sta textIndex
 jsr BuildNumber
 lda seed
 sta numLo
 lda #0
 sta numHi
 lda #10
 sta textIndex
 lda #2
 sta textFmt
 jsr BuildNumber
 lda recordCode
 sta numLo
 lda #0
 sta numHi
 lda #3
 sta textFmt
 jsr BuildNumber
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
BuildNumber:
 ; Binary to packed BCD, five glyph offsets. D cleared on exit.
 ldx numLo
 ldy numHi
 sed
 clc
 lda LowBCD0,x
 adc HighBCD0,y
 sta numLo
 lda LowBCD1,x
 adc HighBCD1,y
 sta numHi
 lda #0
 adc HighBCD2,y
 sta numDigit
 cld
 and #$0f
 tax
 lda DigitIndex,x
 sta digits
 lda numHi
 lsr
 lsr
 lsr
 lsr
 tax
 lda DigitIndex,x
 sta digits+1
 lda numHi
 and #$0f
 tax
 lda DigitIndex,x
 sta digits+2
 lda numLo
 lsr
 lsr
 lsr
 lsr
 tax
 lda DigitIndex,x
 sta digits+3
 lda numLo
 and #$0f
 tax
 lda DigitIndex,x
 sta digits+4
 ldx textIndex
 lda #5
 sta textPhase
PackPhase:
 lda textFmt
 beq PackScore
 cmp #1
 beq PackCenteredCode
 cmp #2
 beq PackCodeLeft
 jmp PackCodeRight
PackScore:
 ; Five contiguous glyphs cross center, PF0 used in numeric kernel.
 ldy digits
 lda Glyph,y
 sta TextL1,x
 ldy digits+1
 lda GlyphReverse,y
 ldy digits+2
 ora GlyphRevHigh,y
 sta TextL2,x
 ldy digits+3
 lda GlyphRevHigh,y
 sta TextR1,x
 ldy digits+4
 lda GlyphHigh,y
 sta TextR2,x
 jmp PackDone
PackCenteredCode:
 lda #0
 sta TextL1,x
 sta TextR2,x
 ldy digits+2
 lda GlyphReverse,y
 ldy digits+3
 ora GlyphRevHigh,y
 sta TextL2,x
 ldy digits+4
 lda GlyphRevHigh,y
 sta TextR1,x
 jmp PackDone
PackCodeLeft:
 ldy digits+2
 lda GlyphHigh,y
 ldy digits+3
 ora Glyph,y
 sta TextL1,x
 ldy digits+4
 lda GlyphReverse,y
 sta TextL2,x
 lda #0
 sta TextR1,x
 sta TextR2,x
 jmp PackDone
PackCodeRight:
 ldy digits+2
 lda GlyphHigh,y
 ldy digits+3
 ora Glyph,y
 sta TextR1,x
 ldy digits+4
 lda GlyphReverse,y
 sta TextR2,x
PackDone:
 inc digits
 inc digits+1
 inc digits+2
 inc digits+3
 inc digits+4
 inx
 dec textPhase
 beq PackDoneExit
 jmp PackPhase
PackDoneExit:
 rts
DecimalLo: byte <10000,<1000,<100,<10,<1
DecimalHi: byte >10000,>1000,>100,>10,>1
DigitIndex: byte 0,5,10,15,20,25,30,35,40,45
BandOffset: byte 0,10,10,5,5,0,0
ModeOffset: byte 0,15,30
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
 ldx rowsLeft
 lda BandOffset,x
 sta textRow
 txa
 and #1
 bne NumericSetup
 ldx textMode
 lda ModeOffset,x
 clc
 adc textRow
 tax
 sta WSYNC
 ldy #4
 jmp TextStaticLine
NumericSetup:
 ldx textRow
 lda textMode
 cmp #2
 bne NumericCenterSetup
 lda rowsLeft
 cmp #1
 beq NumericSplitSetup
NumericCenterSetup:
 sta WSYNC
 ldy #4
 jmp TextNumericCenterLine
NumericSplitSetup:
 sta WSYNC
 ldy #4
 jmp TextNumericSplitLine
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
TextNumericSplitLine:
 ; Result band: independent campaign and record codes.
 sta WSYNC
 lda TextL1,x
 sta PF1
 lda TextL2,x
 sta PF2
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 lda TextR1,x
 sta PF1
 nop
 lda TextR2,x
 sta PF2
 dey
 bne TextNumericSplitLine
 inx
 dec textPhase
 beq TextNumericSplitDone
 ldy #4
 bne TextNumericSplitLine
TextNumericSplitDone:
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
