; Step the original generator once per real score bump. With two families
; per band the only legal same-band choice is the other family.
UC_Next:
 lsr ucRNGH
 ror ucRNGL
 bcc UC_Tier
 lda ucRNGH
 eor #$b4
 sta ucRNGH
UC_Tier:
 ldy #14
 lda ucScore2
 ora ucScore1
 bne UC_TierReady
 lda ucScore0
 cmp #$20
 bcs UC_TierReady
 dey
 dey
 cmp #$10
 bcs UC_TierReady
 dey
 dey
 cmp #$05
 bcs UC_TierReady
 dey
 dey
UC_TierReady:
 tya
 eor ucMode
 and #$fe
 bne UC_TierChanged
 lda ucMode
 eor #1
 sta ucMode
 rts
UC_TierChanged:
 lda ucRNGL
 lsr
 tya
 adc #0
 sta ucMode
 rts
