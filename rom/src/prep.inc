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
 ldx title
 bne WinDispatch
 lda frame
 lsr
 lsr
 and #3
 cmp #3
 bne OwlMaskReady
 lsr
OwlMaskReady:
 ldx title
 bne OwlDeathReady
 ldx deathTimer
 beq OwlDeathReady
 cpx #29
 bcs OwlDeathShear
 jmp OwlDeathFragmentSelect
WinDispatch:
 jmp WinClip
 ds 2,$ff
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
 bit presencePhase
 bpl FryOwlNormal
 bvs FryOwlFragment
 lda #$ff
 sta owly
 bne FryOwlNormal
FryOwlFragment:
 ldx #6
FryOwlNormal:
 lda OwlMaskHiXI,x
 sta optr+1
 lda OwlMaskLoXI,x
 sta maskBase
 ldy OwlBlankXI,x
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
 lda owly
 ldx #0
 jsr FillRowPointers
ShadePrep:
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
 bit presencePhase
 bpl FryShadeNormal
 bvc FryShadeFragment
 lda #$ff
 sta shadey
 bne FryShadeNormal
FryShadeFragment:
 ldx #8
FryShadeNormal:
 lda ShadeMaskHi,x
 sta hptr+1
 lda ShadeMaskLo,x
 sta maskBase
 ldy #0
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
 lda shadey
 ldx #6
 jsr FillRowPointers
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
; A = absolute sprite base Y, X=0 (owl) or 6 (shade).
; Each 30-line mask can intersect at most two adjacent 32-line cells.
; All six pointers start at the blank page window. For unsigned Y >=192
; no cell intersects. posY and posElapsed are dead at both call sites.
FillRowPointers:
 sta posY
 tya
 sta OwlRows+0,x
 sta OwlRows+1,x
 sta OwlRows+2,x
 sta OwlRows+3,x
 sta OwlRows+4,x
 sta OwlRows+5,x
 lda posY
 cmp #192
 bcs FillDone
 lsr
 lsr
 lsr
 lsr
 lsr
 sta posElapsed
 txa
 clc
 adc posElapsed
 tax
 lda posY
 and #31
 beq FillAligned
 clc
 adc maskBase
 sta OwlRows,x
 ldy posElapsed
 cpy #5
 beq FillDone
 sec
 sbc #32
 sta OwlRows+1,x
FillDone:
 rts
FillAligned:
 lda maskBase
 sta OwlRows,x
 rts
PrepXPos: byte 24,40,56,72,88,104,120,136
; obsolete eight-byte table, now explicit free slot; addresses preserved
LegacyOwlFree: ds 5,$ff

 include "text_g.inc"
 include "liberation.inc"
