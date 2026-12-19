UC_LabelSetup:
 ldx #0
 lda ucMode
 beq UC_LabelReady
 ldx #5
UC_LabelReady:
 sta WSYNC
 ldy #4
UC_LabelLine:
 sta WSYNC
 lda UC_Label0,x
 sta PF0
 lda UC_Label1,x
 sta PF1
 lda UC_Label2,x
 sta PF2
 nop
 nop
 lda UC_Label3,x
 sta PF0
 nop
 nop
 lda UC_Label4,x
 sta PF1
 lda UC_Label5,x
 sta PF2
 dey
 bne UC_LabelLine
 inx
 dec textPhase
 beq UC_LabelDone
 ldy #4
 bne UC_LabelLine
UC_LabelDone:
 jmp TextBandDone
 include "uc_label_data.inc"
