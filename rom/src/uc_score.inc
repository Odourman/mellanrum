UC_BuildScore:
 lda #30
 sta textMode
 lda ucScore2
 jsr UC_DigitPair
 sty digits
 stx digits+1
 lda ucScore1
 jsr UC_DigitPair
 sty digits+2
 stx digits+3
 lda ucScore0
 jsr UC_DigitPair
 sty digits+4
 stx digits+5
 ldx #0
UC_ScoreGlyph:
 ldy digits
 lda GlyphHigh,y
 ldy digits+1
 ora Glyph,y
 sta TextL1,x
 ldy digits+2
 lda GlyphReverse,y
 sta TextL2,x
 ldy digits+3
 lda GlyphRevHigh,y
 sta TextR1,x
 ldy digits+4
 lda GlyphHigh,y
 ldy digits+5
 ora Glyph,y
 sta TextR2,x
 inc digits
 inc digits+1
 inc digits+2
 inc digits+3
 inc digits+4
 inc digits+5
 inx
 cpx #5
 bne UC_ScoreGlyph
 jmp TextReady
UC_DigitPair:
 pha
 and #15
 tay
 ldx DigitIndex,y
 pla
 lsr
 lsr
 lsr
 lsr
 tay
 lda DigitIndex,y
 tay
 rts
