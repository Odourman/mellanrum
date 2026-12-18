Fri_VBlankFrame:
Fri_VBlankWait:
 lda Fri_INTIM
 bne Fri_VBlankWait
 sta Fri_WSYNC
 lda #0
 sta Fri_VBLANK
 jsr Fri_RenderLead
 jmp Fri_VisibleEnd
