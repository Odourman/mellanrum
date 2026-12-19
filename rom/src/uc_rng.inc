; Exclusive UNCLASSIC state. Right-shift 16-bit Galois LFSR (period 65535).
; Physical FIRE-press frame seeds initial variant and stream. Reject delta 0 so
; the same index (one per family) can never repeat. No RNG on retry/reset.
UC_Next:
 lsr ucRNGH
 ror ucRNGL
 bcc UC_Draw
 lda ucRNGH
 eor #$b4
 sta ucRNGH
UC_Draw:
 lda ucRNGL
 and #7
 beq UC_Next
 clc
 adc ucMode
 and #7
 ora #8
 sta ucMode
 rts
