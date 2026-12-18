Fri_PrepShadow:
 lda #0
 sta Fri_shadowOn
 sta Fri_moveTemp
 lda Fri_ackFrames
 beq Fri_NoShadow
 lda #2
 sta Fri_shadowOn
Fri_NoShadow:
 jmp Fri_PrepPalette
