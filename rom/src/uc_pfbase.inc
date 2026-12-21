UC_PFBase:
 cpx #UC_MAP
 bne UC_ClassicPF
 ldy ucMode
 lda UCPFOffsets-8,y
 rts
UC_ClassicPF:
 jmp ClassicPF
 ds $fb00-*,0
