Fri_PrepPalette:
 ldx Fri_phase
 jsr Fri_Background
 lda Fri_room
 and #6
 eor Fri_PalettePF+3,x
 sta Fri_COLUPF
 lda #$0e
 sta Fri_COLUP0
 jmp Fri_PrepGlyph
