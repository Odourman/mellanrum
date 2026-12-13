; Dedicated bank2 CODA only. Same 212 visible lines and standard F6 gateway.
LiberationKernel:
 lda #0
 sta ENAM0
 sta ENAM1
 sta GRP0
 sta GRP1
 sta PF0
 sta PF1
 sta PF2
 sta NUSIZ0
 sta NUSIZ1
 sta CTRLPF
 sta COLUP1
 sta COLUBK
 sta COLUPF
 lda #$0e
 sta COLUP0
 lda codaHi
 cmp #>401
 bcc LiberationPoint
 bne LiberationFly
 lda codaLo
 cmp #<401
 bcc LiberationPoint
LiberationFly:
 ; elapsed since frame400, divided by 8; position rises ~1.5 lines/step.
 lda #<800
 sec
 sbc codaLo
 sta posElapsed
 lda #>800
 sbc codaHi
 lsr
 ror posElapsed
 lsr
 ror posElapsed
 lsr
 ror posElapsed
 lda posElapsed
 lsr
 clc
 adc posElapsed
 sta posY
 lda #122
 sec
 sbc posY
 sta owly
 lda posElapsed
 lsr
 lsr
 lsr
 clc
 adc #76
 sta ox
 lda #0
 sta codaStage
 beq LiberationPosition
LiberationPoint:
 lda #48
 sta owly
 lda #84
 sta ox
 lda #1
 sta codaStage
 lda codaHi
 bne LiberationPosition
 lda codaLo
 cmp #101
 bcs LiberationPosition
 lda #2
 sta codaStage
LiberationPosition:
 lda ox
 sec
 sta WSYNC
LibCoarse:
 sbc #15
 bcs LibCoarse
 eor #7
 asl
 asl
 asl
 asl
 sta HMP0
 sta RESP0
 sta WSYNC
 sta HMOVE
LibWait:
 lda INTIM
 bne LibWait
 ldy #6
 sta WSYNC
 lda #0
 sta VBLANK
 jmp LibLineBody
LibLine:
 sta WSYNC
LibLineBody:
 lda codaStage
 cmp #2
 bcs LibBlack
 cmp #1
 beq LibDot
 ; gentle two-tone horizon, no bitmap or extra RAM
 lda #$a2
 cpy #145
 bcc LibSky
 lda #$82
LibSky:
 sta COLUBK
 tya
 sec
 sbc owly
 cmp #30
 bcs LibBlank
 tax
 lda LibOwl,x
 jmp LibDraw
LibDot:
 tya
 cmp owly
 bne LibBlank
 lda #$18
 bne LibDraw
LibBlack:
 lda #0
 sta COLUBK
LibBlank:
 lda #0
LibDraw:
 sta GRP0
 iny
 cpy #212
 bne LibLine
 sta WSYNC
 lda #2
 sta VBLANK
 lda #0
 sta GRP0
 sta COLUBK
 lda #27
 sta TIM64T
 jmp $ffb0
LibOwl:
 byte 0,0,0,0,0,0,0,24,24,126,126,219,219,247,247,247
 byte 247,126,126,126,126,36,36,0,0,0,0,0,0,0
