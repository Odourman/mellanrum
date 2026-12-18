Fri_PrepGlyph:
 lda Fri_PaletteGlyph+3,x
 sta Fri_COLUP1
 sta Fri_workKey
 lda Fri_polarity
 beq Fri_NormalStone
 lda #$46
 bne Fri_StoneColor
Fri_NormalStone:
 lda Fri_workKey
Fri_StoneColor:
 sta Fri_attempt
 jsr Fri_PlaceObjects
 jmp Fri_VBlankFrame
