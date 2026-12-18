; HEALTH IX isolated new coda, 212 visible lines. Bank2-only screen ownership.
; All game sprite/terrain state unchanged outside CODA. 148 sky lines + 64 landscape lines.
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
 sta COLUP1
 sta COLUBK
 sta COLUPF
 lda #1
 sta CTRLPF
 lda #$0e
 sta COLUP0
 lda #0
 sta codaStage
 sta posCell
 sta maskBase
 lda codaHi
 cmp #>401
 bcc LiberationPoint
 bne LiberationFly
 lda codaLo
 cmp #<401
 bcc LiberationPoint
LiberationFly:
 ; 400..699 elapsed: rise from (72,122) to (81,48), 3 exact U3 wing masks.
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
 cmp #38
 bcs LiberationPoint
 asl
 sta posY
 lda #122
 sec
 sbc posY
 sta owly
 lda posElapsed
 lsr
 lsr
 clc
 adc #72
 sta ox
 lda posElapsed
 cmp #12
 bcc LibLandscapeReady
 lda #16
 sta posCell
 lda posElapsed
 cmp #25
 bcc LibLandscapeReady
 lda #32
 sta posCell
LibLandscapeReady:
 lda frame
 lsr
 lsr
 and #3
 tax
 lda LibWingOffset,x
 sta maskBase
 jmp LiberationPosition
LiberationPoint:
 lda #34
 sta owly
 lda #82
 sta ox
 lda #48
 sta posCell
 lda #1
 sta codaStage
 lda codaHi
 bne LiberationPosition
 lda codaLo
 cmp #101
 bcc LibFadeBlack
 cmp #150
 bcc LibFadeDim
 cmp #201
 bcc LibFadeSoft
 jmp LiberationPosition
LibFadeSoft:
 lda #$08
 sta COLUP0
 jmp LiberationPosition
LibFadeDim:
 lda #$04
 sta COLUP0
 jmp LiberationPosition
LibFadeBlack:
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
 ldy #0
 sta WSYNC
 lda #0
 sta VBLANK
 jmp LibSkyBody
LibSkyLine:
 sta WSYNC
LibSkyBody:
 lda codaStage
 cmp #2
 bcs LibBlackSky
 lda LibSkyColor,y
 sta COLUBK
 lda codaStage
 bne LibDot
 tya
 sec
 sbc owly
 cmp #30
 bcs LibBlank
 clc
 adc maskBase
 tax
 lda LibOwl,x
 jmp LibDraw
LibDot:
 tya
 cmp owly
 bne LibBlank
 lda #$18
 bne LibDraw
LibBlackSky:
 lda #0
 sta COLUBK
LibBlank:
 lda #0
LibDraw:
 sta GRP0
 iny
 cpy #147
 bne LibSkyLine
 ; Dedicated final sky scanline for landscape setup, prevents overrun.
 sta WSYNC
 ; All flight masks are blank by line145. Landscape is independent of sprite position.
 lda #0
 sta GRP0
 lda codaStage
 cmp #2
 bcs LibDarkGround
 lda #$82
 bne LibGroundColor
LibDarkGround:
 lda #0
LibGroundColor:
 sta COLUBK
 lda #$c4
 sta COLUPF
 ldx posCell
 ldy #0
 jmp LibLandLine
 ; Asymmetric reflected PF; five data values per four scanlines.
 ; left writes finish by cycle21, right PF2/PF1 by 48/55.
 include "fri_place.inc"
 if * > $f900
  err
 endif
 include "fri_wing_data.inc"
 if * > $f900
  err
 endif
 align 128
LibLandLine:
 sta WSYNC
 lda LibLandPF0,x
 sta PF0
 lda LibLandPF1,x
 sta PF1
 lda LibLandPF2,x
 sta PF2
 lda LibLandRight2,x
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 sta PF2
 lda LibLandRight1,x
 sta PF1
 iny
 cpy #64
 beq LibFinish
 tya
 and #3
 bne LibLandLine
 inx
 jmp LibLandLine
LibFinish:
 sta WSYNC
 lda #2
 sta VBLANK
 lda #0
 sta GRP0
 sta COLUBK
 sta PF0
 sta PF1
 sta PF2
 lda #27
 sta TIM64T
 jmp $ffb0
LibWingOffset: byte 0,30,60,30
 include "fri_helpers.inc"
 if * > $fa00
  err
 endif
 include "fri_cursor.inc"
 if * > $fa00
  err
 endif
 include "fri_prep_end.inc"
 if * > $fa00
  err
 endif
 align 256
LibSkyColor:
 byte $82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82
 byte $82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$84,$84
 byte $84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84
 byte $84,$84,$84,$84,$84,$86,$86,$86,$86,$86,$86,$86,$86,$86,$86,$86
 byte $08,$04,$86,$86,$86,$86,$86,$86,$86,$86,$86,$86,$86,$86,$86,$86
 byte $86,$86,$86,$86,$86,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84
 byte $84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84,$84
 byte $82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82
 byte $82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82,$82
 byte $82,$82,$82,$82
LibOwl:
 byte $00,$00,$00,$00,$00,$00,$00,$18,$18,$7e,$7e,$db,$db,$f7,$f7,$f7
 byte $f7,$7e,$7e,$7e,$7e,$24,$24,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$18,$18,$7e,$7e,$db,$db,$f7,$f7,$f7,$f7,$ff
 byte $ff,$bd,$bd,$24,$24,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$18,$18,$7e,$7e,$db,$db,$f7,$f7,$f7,$f7,$ff,$ff,$ff
 byte $ff,$24,$24,$00,$00,$00,$00,$00,$00,$00
 include "fri_prep_visible.inc"
 if * > $fb00
  err
 endif
 align 256
LibLandPF0:
 byte $00,$00,$00,$00,$c0,$e0,$e0,$e0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0
 byte $00,$00,$00,$00,$c0,$e0,$e0,$e0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0
 byte $00,$00,$00,$00,$c0,$e0,$e0,$e0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
LibLandPF1:
 byte $00,$00,$00,$00,$00,$00,$a0,$e0,$f0,$f0,$f2,$f2,$fa,$fe,$fe,$fe
 byte $00,$00,$00,$00,$00,$00,$a0,$e0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
LibLandPF2:
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
LibLandRight2:
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
LibLandRight1:
 byte $00,$00,$00,$10,$18,$18,$78,$78,$7c,$fe,$fe,$fe,$ff,$ff,$ff,$ff
 byte $00,$00,$00,$10,$10,$10,$70,$70,$70,$f0,$f0,$f0,$f0,$f0,$f0,$f0
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
