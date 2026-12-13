; Bank2 isolated VBLANK prep. X positions in color clocks, Y in scanlines.
PrepFrame:
 lda title
 beq PrepGame
 cmp #2
 beq PrepGame
 cmp #5
 beq PrepGame
 cmp #7
 beq PrepGame
 lda #0
 sta ENAM0
 sta ENAM1
 jmp TextScreen
PrepGame:
 lda #0
 sta codaStage
 lda title
 cmp #2
 bne CodaStageReady
 ; 1200..1001: settled field; 1000..801: fading field; 800..1: separate kernel.
 lda codaHi
 cmp #>801
 bcc CodaOtherKernel
 bne CodaFirstScene
 lda codaLo
 cmp #<801
 bcc CodaOtherKernel
CodaFirstScene:
 lda codaHi
 cmp #>1001
 bcc CodaSecondScene
 bne CodaStageReady
 lda codaLo
 cmp #<1001
 bcs CodaStageReady
CodaSecondScene:
 inc codaStage
 jmp CodaStageReady
CodaOtherKernel:
 jmp LiberationKernel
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
 ldx title
 bne OwlDeathReady
 ldx deathTimer
 beq OwlDeathReady
 cpx #29
 bcs OwlDeathShear
 cpx #17
 bcc OwlDeathHidden
 lda #3
 bne OwlDeathReady
OwlDeathShear:
 txa
 and #1
 clc
 adc ox
 sta ox
 lda #0
 beq OwlDeathReady
OwlDeathHidden:
 lda #$ff
 sta owly
 lda #0
OwlDeathReady:
 tax
 lda OwlMaskHi,x
 sta optr+1
 lda OwlMaskLo,x
 sta maskBase
 sec
 sbc #32
 sta maskBlank
 lda title
 cmp #2
 bne OwlRowsCalc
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
 lda frame
 and #$20
 beq ShadeBasePhase
 lda renderHeading
 ora #4
 tax
 bne ShadePhaseReady
ShadeBasePhase:
 ldx renderHeading
ShadePhaseReady:
 lda ShadeMaskHi,x
 sta hptr+1
 lda ShadeMaskLo,x
 sta maskBase
 sec
 sbc #32
 sta maskBlank
 lda title
 cmp #2
 bne ShadeRowsCalc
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
PrepXPos: byte 24,40,56,72,88,104,120,136
RowY: byte 0,32,64,96,128,160
OwlMaskLo: byte <OwlMask,<OwlMask1,<OwlMask2,<DeathFragment
OwlMaskHi: byte >OwlMask,>OwlMask1,>OwlMask2,>DeathFragment
ShadeMaskLo: byte <ShadeE,<ShadeS,<ShadeW,<ShadeN,<ShadeE1,<ShadeS1,<ShadeW1,<ShadeN1
ShadeMaskHi: byte >ShadeE,>ShadeS,>ShadeW,>ShadeN,>ShadeE1,>ShadeS1,>ShadeW1,>ShadeN1

 include "text_g.inc"
 include "liberation.inc"
