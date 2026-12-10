; Bank2 isolated VBLANK prep. X positions in color clocks, Y in scanlines.
PrepFrame:
 lda title
 cmp #1
 bne CheckResultText
 jmp TextTitle
CheckResultText:
 cmp #3
 bne CheckWinText
 jmp TextResult
CheckWinText:
 cmp #2
 beq PrepGame
 lda won
 beq PrepGame
 lda winView
 bne PrepGame
 jmp TextWin
PrepGame:
 lda #0
 sta codaStage
 lda title
 cmp #2
 bne CodaStageReady
 ; R3 HTML t<240, t<480, t<650, then dark until 720.
 lda codaHi
 cmp #>481
 bcc CodaStage1
 bne CodaStageReady
 lda codaLo
 cmp #<481
 bcs CodaStageReady
CodaStage1:
 inc codaStage
 lda codaHi
 cmp #>241
 bcc CodaStage2
 bne CodaStageReady
 lda codaLo
 cmp #<241
 bcs CodaStageReady
CodaStage2:
 inc codaStage
 lda codaHi
 bne CodaStageReady
 lda codaLo
 cmp #71
 bcs CodaStageReady
 inc codaStage
CodaStageReady:
 lda renderOwl
 sta posCell
 lda #0
 sta posElapsed
 sta posDir
 lda busy
 cmp #1
 bne OwlPosition
 lda renderOwl
 cmp owl
 beq OwlPosition
 lda phaseMax
 sec
 sbc phase
 sta posElapsed
 lda moveDir
 sta posDir
OwlPosition:
 jsr PositionCalc
 lda posX
 sta ox
 lda posY
 sta owly
 lda #0
 ldx busy
 cpx #1
 bne OwlMaskReady
 lda frame
 lsr
 lsr
 and #3
 cmp #3
 bne OwlMaskReady
 lda #1
OwlMaskReady:
 tax
 lda OwlMaskHi,x
 sta optr+1
 lda OwlMaskLo,x
 sta maskBase
 sec
 sbc #32
 sta maskBlank
 lda title
 beq OwlRowsCalc
 cmp #2
 bne HideOwl
 lda codaStage
 cmp #3
 bcc OwlRowsCalc
HideOwl:
 lda #$ff
 sta owly
OwlRowsCalc:
 ldx #0
OwlRowLoop:
 lda owly
 jsr RowPointer
 sta OwlRows,x
 inx
 cpx #6
 bne OwlRowLoop
 lda renderShade
 sta posCell
 lda #0
 sta posElapsed
 sta posDir
 lda busy
 cmp #2
 bne ShadePosition
 lda oldShade
 cmp shade
 beq ShadePosition
 sta posCell
 lda renderHeading
 sta posDir
 lda #11
 sec
 sbc phase
 sta posElapsed
 ; cap elapsed to target travel duration
 lda posDir
 and #1
 bne ShadeLong
 lda posCell
 and #7
 ldx posDir
 beq ShadeEast
 cmp #4
 beq ShadeLong
 bne ShadeShort
ShadeEast:
 cmp #3
 beq ShadeLong
ShadeShort:
 lda #4
 bne ShadeCap
ShadeLong:
 lda #8
ShadeCap:
 cmp posElapsed
 bcs ShadePosition
 sta posElapsed
ShadePosition:
 jsr PositionCalc
 lda posX
 sta hx
 lda posY
 sta shadey
 ldx renderHeading
 lda ShadeMaskHi,x
 sta hptr+1
 lda ShadeMaskLo,x
 sta maskBase
 sec
 sbc #32
 sta maskBlank
 lda title
 beq ShadeRowsCalc
 cmp #2
 bne HideShade
 lda codaStage
 cmp #2
 bcc ShadeRowsCalc
HideShade:
 lda #$ff
 sta shadey
ShadeRowsCalc:
 ldx #0
ShadeRowLoop:
 lda shadey
 jsr RowPointer
 sta ShadeRows,x
 inx
 cpx #6
 bne ShadeRowLoop
 jmp $ff96
; input posCell/posDir/elapsed, output posX,posY. all legal positions bounded.
PositionCalc:
 lda posCell
 and #7
 tax
 lda PrepXPos,x
 sta posX
 lda posCell
 and #$f8
 asl
 asl
 sta posY
 lda posElapsed
 asl
 asl
 ldx posDir
 cpx #0
 bne PosS
 clc
 adc posX
 sta posX
 rts
PosS:
 cpx #1
 bne PosW
 clc
 adc posY
 sta posY
 rts
PosW:
 cpx #2
 bne PosN
 sta posElapsed
 lda posX
 sec
 sbc posElapsed
 sta posX
 rts
PosN:
 sta posElapsed
 lda posY
 sec
 sbc posElapsed
 sta posY
 rts
; A=absolute sprite base Y. X=row. all indexed reads visible remain page-safe.
RowPointer:
 cmp RowY,x
 bcc PointerNegative
 sec
 sbc RowY,x
 cmp #32
 bcs PointerBlank
 clc
 adc maskBase
 rts
PointerNegative:
 sta posY
 lda RowY,x
 sec
 sbc posY
 cmp #32
 bcs PointerBlank
 sta posY
 lda maskBase
 sec
 sbc posY
 rts
PointerBlank:
 lda maskBlank
 rts
PrepXPos: byte 24,40,56,72,104,120,136,152
RowY: byte 0,32,64,96,128,160
OwlMaskLo: byte <OwlMask,<OwlMask1,<OwlMask2
OwlMaskHi: byte >OwlMask,>OwlMask1,>OwlMask2
ShadeMaskLo: byte <ShadeE,<ShadeS,<ShadeW,<ShadeN
ShadeMaskHi: byte >ShadeE,>ShadeS,>ShadeW,>ShadeN

 include "text_g.inc"
