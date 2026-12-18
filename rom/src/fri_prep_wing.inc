Fri_PrepWing:
 lda Fri_owlY
 sta Fri_slot1Due
 lda Fri_beatFrames
 ldx #0
 cmp #55
 bcc Fri_Wing
 ldx #4
 cmp #61
 bcc Fri_Wing
 cmp #67
 bcs Fri_Wing
 ldx #8
Fri_Wing:
 txa
 ora Fri_renderDir
 tax
 lda Fri_OwlFrameLo,x
 sta Fri_workX
 jmp Fri_PrepShadow
