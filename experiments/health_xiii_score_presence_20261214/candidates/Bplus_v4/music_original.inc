
; Laboratory original-score engine, campaign clock independent of resets and modes.
MusicFrame:
 lda musicRem
 bne BeatReady
 lda #50
 sta musicRem
BeatReady:
 ldx musicPage
 lda title
 cmp #2
 bne CampaignAudio
 jmp CodaAudio
CampaignAudio:
 lda title
 bne LegacyCampaignAudio
 jmp NewScore
LegacyCampaignAudio:
 lda BassC,x
 sta AUDC0
 lda BassF,x
 sta AUDF0
 lda BassV,x
 ldy musicRem
 cpy #47
 bcs BassSoft
 cpy #5
 bcs BassReady
BassSoft:
 sec
 sbc #1
BassReady:
 sta audioBass
 sta AUDV0
 lda #0
 sta AUDV1
 jmp CueNormal
DeathSound:
 lda sound
 beq ClockNext
 lda #8
 sta AUDC1
 lda #12
 sta AUDF1
 lda #2
 sta AUDV1
 dec sound
 jmp ClockNext
CueNormal:
 lda sound
 beq ClockNext
 lda musicPage
 lsr
 lsr
 tax
 lda sfxID
 and #1
 beq CueFirst
 lda CueAltC,x
 sta AUDC1
 lda CueAltF,x
 bne CueNote
CueFirst:
 lda CueC,x
 sta AUDC1
 lda CueF,x
CueNote:
 sta AUDF1
 lda #2
 ldy sound
 cpy #3
 bcs CueVol
 lda #1
CueVol:
 sta AUDV1
 dec sound
ClockNext:
 dec musicRem
 bne MusicReturn
 inc musicPage
 lda musicPage
 and #63
 sta musicPage
MusicReturn:
 jmp $ffd0
CodaAudio:
 ; Mode-specific RAM overlays: no game death/contact/event state live in CODA.
 lda codaHi
 cmp #>1200
 bne CodaAudioContinue
 lda codaLo
 cmp #<1200
 bne CodaAudioContinue
 lda #0
 sta deathTimer
 sta contactTimer
 sta eventCount
 sta deflect
CodaAudioContinue:
 ldx deathTimer
 lda contactTimer
 bne Coda0Ready
 lda C0Len,x
 sta contactTimer
Coda0Ready:
 lda C0C,x
 sta AUDC0
 lda C0F,x
 sta AUDF0
 lda C0V,x
 sta AUDV0
 dec contactTimer
 bne Coda1
 inc deathTimer
Coda1:
 ldx eventCount
 lda deflect
 bne Coda1Ready
 lda C1Len,x
 sta deflect
Coda1Ready:
 lda C1C,x
 sta AUDC1
 lda C1F,x
 sta AUDF1
 lda C1V,x
 sta AUDV1
 dec deflect
 bne CodaAudioEnd
 inc eventCount
CodaAudioEnd:
 jmp ClockNext
BassC:
 byte 1,1,1,1,6,6,1,6,1,1,1,1,6,1,6,6
 byte 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1
 byte 1,1,1,1,6,6,6,1,1,1,1,1,6,1,6,6
 byte 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1
BassF:
 byte 23,23,15,23,13,13,18,13,23,15,23,23,13,18,13,13
 byte 17,17,23,17,17,23,17,17,31,31,20,31,31,20,31,31
 byte 23,23,15,15,13,13,13,18,23,15,23,15,13,18,13,13
 byte 17,17,23,17,17,17,17,23,31,31,20,31,31,31,31,31
BassV:
 byte 3,2,2,2,3,2,2,2,3,2,2,2,3,2,2,2
 byte 3,2,2,2,3,2,2,2,3,2,2,2,3,2,2,2
 byte 3,2,2,2,3,2,2,2,3,2,2,2,3,2,2,2
 byte 3,2,2,2,3,2,2,2,3,2,2,2,3,2,2,2
CueC:
 byte 12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12
CueF:
 byte 23,29,23,29,17,17,29,15,23,29,23,29,17,17,29,15
CueAltC:
 byte 12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12
CueAltF:
 byte 26,23,26,23,26,29,26,26,26,23,26,23,26,29,26,26
C0Len:
 byte $02,$02,$5c,$01,$03,$02,$02,$2a,$01,$03,$02,$02,$2e,$61,$03,$02
 byte $2d,$03,$02,$2d,$03,$02,$5f,$03,$02,$2d,$03,$02,$2d,$03,$02,$5f
 byte $03,$02,$2d,$03,$02,$2d,$03,$02,$02,$5c,$01,$03,$02,$02,$2a,$01
 byte $03,$02,$02,$2e,$32,$32,$64
C0C:
 byte $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
 byte $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
 byte $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
 byte $01,$01,$01,$01,$01,$01,$00
C0F:
 byte $17,$17,$17,$17,$17,$0f,$0f,$0f,$0f,$0f,$17,$17,$17,$17,$17,$0f
 byte $0f,$0f,$17,$17,$17,$11,$11,$11,$17,$17,$17,$11,$11,$11,$1f,$1f
 byte $1f,$14,$14,$14,$1f,$1f,$1f,$17,$17,$17,$17,$17,$0f,$0f,$0f,$0f
 byte $0f,$17,$17,$17,$17,$17,$00
C0V:
 byte $01,$02,$03,$02,$01,$01,$02,$03,$02,$01,$01,$02,$03,$02,$01,$01
 byte $02,$01,$01,$02,$01,$01,$02,$01,$01,$02,$01,$01,$02,$01,$01,$02
 byte $01,$01,$02,$01,$01,$02,$01,$01,$02,$03,$02,$01,$01,$02,$03,$02
 byte $01,$01,$02,$03,$02,$01,$00
C1Len:
 byte $02,$25,$03,$08,$02,$1d,$03,$10,$02,$25,$03,$08,$02,$23,$03,$0a
 byte $02,$4d,$03,$12,$2a,$3a,$02,$4d,$03,$12,$02,$25,$03,$08,$02,$25
 byte $03,$08,$02,$49,$03,$16,$02,$27,$03,$06,$02,$25,$03,$08,$02,$25
 byte $03,$08,$02,$25,$03,$08,$02,$29,$03,$04,$02,$02,$26,$01,$03,$04
 byte $02,$30,$28,$6e
C1C:
 byte $0c,$0c,$0c,$00,$0c,$0c,$0c,$00,$0c,$0c,$0c,$00,$0c,$0c,$0c,$00
 byte $0c,$0c,$0c,$00,$0c,$00,$0c,$0c,$0c,$00,$0c,$0c,$0c,$00,$0c,$0c
 byte $0c,$00,$0c,$0c,$0c,$00,$0c,$0c,$0c,$00,$0c,$0c,$0c,$00,$0c,$0c
 byte $0c,$00,$0c,$0c,$0c,$00,$0c,$0c,$0c,$00,$0c,$0c,$0c,$0c,$0c,$00
 byte $0c,$0c,$0c,$00
C1F:
 byte $13,$13,$13,$00,$1a,$1a,$1a,$00,$17,$17,$17,$00,$13,$13,$13,$00
 byte $18,$18,$18,$00,$13,$00,$11,$11,$11,$00,$1a,$1a,$1a,$00,$0e,$0e
 byte $0e,$00,$0e,$0e,$0e,$00,$0f,$0f,$0f,$00,$13,$13,$13,$00,$0b,$0b
 byte $0b,$00,$1a,$1a,$1a,$00,$13,$13,$13,$00,$0e,$0e,$0e,$0e,$0e,$00
 byte $0e,$0e,$0e,$00
C1V:
 byte $01,$02,$01,$00,$01,$02,$01,$00,$01,$02,$01,$00,$01,$02,$01,$00
 byte $01,$02,$01,$00,$01,$00,$01,$02,$01,$00,$01,$02,$01,$00,$01,$02
 byte $01,$00,$01,$02,$01,$00,$01,$02,$01,$00,$01,$02,$01,$00,$01,$02
 byte $01,$00,$01,$02,$01,$00,$01,$02,$01,$00,$01,$02,$03,$02,$01,$00
 byte $01,$02,$01,$00
ProfileMode:
 byte 0,1,0,1,2,3,3,1,1
ProfileC:
 byte 0,0,8,8,0,12,12,8,8
ProfileF:
 byte 0,0,12,16,0,24,19,9,18
ProfileV:
 byte 0,0,2,1,0,2,1,2,1
EventSound5:
 byte 0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1
 byte 1,1
EventSound7:
 byte 0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1
 byte 1,1,1,1,1,1,1,1
EventSound9:
 byte 0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1
 byte 1,1,1,1,1,1,1,1,2,2,2,2,2,2
EventSound10:
 byte 0,0,0,0,0,0,1,1,1,1,1,1,4,4,4,4
 byte 4,4,4,4,4,4,4,4,4,4,4,4,3,3,3,3
 byte 3,3,3,3
EventSound11:
 byte 0,0,0,1,1,1,4,4,4,4,4,4,4,4,4,4
 byte 4,4,1,1,1,1,1,1
EventSound12:
 byte 0,0,0,1,1,1,4,4,4,4,4,4,6,6,6,6
 byte 6,6,6,6,5,5,5,5,5,5,5,5,5,5,5,5
 byte 5,5,5,5,1,1,1,1,1,1
EventSound13:
 byte 0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1
 byte 4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4
 byte 4,4,4,4,4,4,4,4,7,7,7,7,7,7,7,7
EventSound14:
 byte 0,0,0,0,0,0,1,1,1,1,1,1,4,4,4,4
 byte 4,4,4,4,4,4,4,4,4,4,4,4,4,4,8,8
 byte 8,8,8,8
EventSoundLo: byte 0,0,0,0,0,<EventSound5,0,<EventSound7,0,<EventSound9,<EventSound10,<EventSound11,<EventSound12,<EventSound13,<EventSound14
EventSoundHi: byte 0,0,0,0,0,>EventSound5,0,>EventSound7,0,>EventSound9,>EventSound10,>EventSound11,>EventSound12,>EventSound13,>EventSound14

NewScore:
 ldx map
 lda ScoreLo,x
 sta numLo
 lda ScoreHi,x
 sta numHi
 lda musicPage
 and #31
 asl
 ldy musicRem
 cpy #26
 bcs ScoreStepReady
 ora #1
ScoreStepReady:
 tay
 lda (numLo),y
 tax
 lda ScorePair1,x
 sta numDigit
 lda ScorePair0,x
 tax
 lda ScoreC0,x
 sta AUDC0
 lda ScoreF0,x
 sta AUDF0
 lda ScoreV0,x
 ldy presencePhase
 cpy #$c0
 bcc ScoreBassReady
 sec
 sbc #1
ScoreBassReady:
 sta audioBass
 sta AUDV0
 lda sound
 beq ScoreEvent
 lda deathTimer
 beq ScoreCue
 jmp DeathSound
ScoreCue:
 lda sfxID
 cmp #11
 bcs ScoreEvent
 jmp CueNormal
ScoreEvent:
 lda effectTimer
 beq ScoreNoEvent
 lda eventFlags
 and #4
 bne ScoreNoEvent
 ldx map
 lda EventSoundLo,x
 sta numLo
 lda EventSoundHi,x
 sta numHi
 ldy effectTimer
 dey
 lda (numLo),y
 tax
 lda ProfileMode,x
 beq ScoreEventCH1
 lda audioBass
 cmp #2
 bcc ScoreEventCH1
 sec
 sbc #1
 sta AUDV0
ScoreEventCH1:
 lda sound
 beq ScoreEventSoundDone
 dec sound
ScoreEventSoundDone:
 lda ProfileV,x
 beq ScoreMelody
 sta AUDV1
 lda ProfileC,x
 sta AUDC1
 lda ProfileF,x
 sta AUDF1
 jmp ClockNext
ScoreNoEvent:
 lda sound
 beq ScoreMelody
 jmp CueNormal
ScoreMelody:
 ldx numDigit
 lda presencePhase
 cmp #$40
 bcc ScoreWriteMelody
 lda ScoreV1,x
 beq BreathTry
 lda ScoreR1,x
 beq ScoreWriteMelody
 lda presencePhase
 cmp #$80
 bcc ScoreWriteMelody
 lda musicRem
 cmp #5
 bcc BreathTry
 cmp #26
 bcc ScoreWriteMelody
 cmp #30
 bcs ScoreWriteMelody
BreathTry:
 lda presencePhase
 and #$f8
 sta numLo
 lda frame
 and #7
 ora numLo
 tay
 lda BreathCode-64,y
 beq ScoreWriteMelody
 tay
 and #31
 sta AUDF1
 lda #8
 sta AUDC1
 tya
 bmi BreathPeak
 lda #1
 bne BreathWrite
BreathPeak:
 lda #2
BreathWrite:
 sta AUDV1
 jmp ClockNext
ScoreWriteMelody:
 lda ScoreC1,x
 sta AUDC1
 lda ScoreF1,x
 sta AUDF1
 lda ScoreV1,x
 sta AUDV1
 jmp ClockNext
 align 256
ScorePair0:
 byte $00,$00,$01,$01,$01,$02,$02,$03,$04,$04,$04,$04,$04,$00,$01,$01
 byte $02,$02,$02,$02,$03,$03,$05,$05,$06,$07,$07,$07,$08,$08,$06,$07
 byte $07,$09,$09,$0a,$0b,$0b,$09,$0a,$0a,$0a,$0a,$0c,$01,$01,$01,$01
 byte $03,$03,$05,$05,$05,$00,$00,$0d,$04,$04,$04,$04,$06,$07,$07,$08
 byte $08,$0a,$0a,$0a,$0a,$0e,$0e,$0e,$0e,$03,$03,$08,$08,$0c,$0c,$05
 byte $06,$06,$08,$06,$06,$09,$0b,$0b,$0b,$0b,$09,$09,$08,$08,$00,$00
 byte $03,$03,$06,$0b,$0b,$06,$06,$0f,$0f,$02,$02,$02,$00,$05,$05,$05
 byte $0b,$08,$08,$08,$07,$07,$05,$05,$01,$01,$03,$03,$02,$02,$07,$07
 byte $09,$09,$0a,$0a,$0b,$0d,$0d,$0c,$0c,$0b,$0b,$10,$10,$09,$08,$0e
 byte $0e,$00,$00,$05,$05,$03,$03,$04,$08,$08,$09,$09,$00,$05,$0d,$04
 byte $0b,$10,$10,$0f,$0f,$0b,$02,$05,$00,$01,$01,$01,$01,$03,$04,$05
 byte $05,$00,$01,$01,$01,$01,$04,$04,$04,$04,$07,$07,$0b,$0b,$06,$07
 byte $07,$07,$09,$0a,$0a,$08,$08,$0a,$0a,$0a,$0a,$0c,$0c,$04,$04,$00
 byte $05,$05,$0d,$0d,$04,$0e,$07,$07,$08,$08,$09,$0a,$0a,$0e,$0e,$0b
 byte $05,$05,$00,$01,$03,$10,$10,$07,$09,$0e,$03,$03,$08,$08,$0c,$01
 byte $06,$08,$08,$01,$01,$00,$00,$06,$06,$0b,$0b,$06,$09,$0b,$0b,$09
ScorePair1:
 byte $00,$01,$02,$03,$04,$05,$06,$02,$02,$00,$01,$05,$06,$02,$07,$08
 byte $00,$01,$03,$04,$05,$06,$07,$08,$03,$03,$04,$02,$05,$06,$02,$09
 byte $0a,$05,$06,$02,$03,$04,$02,$0b,$0c,$07,$08,$02,$05,$06,$00,$01
 byte $07,$08,$02,$00,$01,$03,$04,$02,$09,$0a,$07,$08,$05,$05,$06,$09
 byte $0a,$05,$06,$03,$04,$0b,$0c,$07,$08,$00,$01,$07,$08,$00,$01,$09
 byte $09,$0a,$02,$0d,$0e,$03,$05,$06,$07,$08,$0b,$0c,$00,$01,$07,$08
 byte $09,$0a,$04,$0f,$10,$0f,$10,$0d,$0e,$02,$07,$08,$05,$0a,$05,$06
 byte $0a,$0d,$0e,$10,$0d,$0e,$03,$04,$0f,$10,$0f,$10,$09,$0a,$0f,$10
 byte $07,$08,$0f,$10,$02,$03,$00,$07,$08,$0d,$0e,$0f,$10,$04,$0f,$03
 byte $04,$0f,$10,$0f,$10,$11,$12,$0f,$03,$04,$0f,$10,$11,$12,$09,$10
 byte $01,$05,$06,$0f,$10,$0c,$10,$11,$13,$13,$14,$15,$16,$17,$18,$19
 byte $1a,$1b,$1b,$1c,$19,$1a,$1d,$1e,$15,$16,$1f,$20,$1b,$1c,$17,$18
 byte $1d,$1e,$1b,$1c,$17,$17,$18,$21,$22,$15,$16,$17,$18,$19,$1a,$19
 byte $1b,$1c,$1d,$1e,$17,$1b,$1b,$1c,$1f,$20,$17,$18,$1b,$15,$16,$21
 byte $17,$18,$23,$24,$18,$1f,$02,$17,$21,$02,$19,$1a,$1d,$1e,$23,$23
 byte $1d,$1b,$1c,$17,$18,$15,$16,$1b,$1c,$17,$18,$1f,$18,$15,$16,$22
 align 64
RoomScore0:
 byte $00,$01,$02,$02,$03,$04,$05,$06,$07,$07,$08,$08,$09,$0a,$0b,$0c
 byte $0d,$0d,$0e,$0f,$10,$11,$12,$13,$14,$15,$08,$08,$08,$08,$16,$17
 byte $18,$18,$19,$1a,$1b,$1b,$1c,$1d,$1e,$1e,$1b,$1b,$1b,$1b,$1f,$20
 byte $21,$22,$23,$23,$23,$23,$24,$25,$26,$26,$23,$23,$27,$28,$29,$2a
RoomScore1:
 byte $2b,$2b,$2c,$2d,$2e,$2e,$2f,$03,$30,$31,$08,$08,$32,$32,$33,$34
 byte $35,$36,$2e,$2f,$02,$02,$2c,$2d,$37,$37,$38,$39,$3a,$3b,$09,$0a
 byte $1e,$1e,$19,$19,$24,$25,$1f,$20,$3c,$3c,$3d,$3e,$1b,$1b,$3f,$40
 byte $26,$26,$41,$42,$43,$43,$43,$44,$45,$46,$29,$2a,$23,$23,$23,$23
RoomScore2:
 byte $47,$48,$02,$03,$2e,$2f,$05,$06,$49,$4a,$0b,$0c,$08,$08,$4b,$4c
 byte $4d,$4e,$03,$04,$2c,$2c,$2c,$2d,$07,$07,$3a,$3a,$17,$4f,$09,$0a
 byte $50,$51,$19,$1a,$52,$52,$1c,$1d,$53,$54,$3d,$3e,$52,$52,$1f,$20
 byte $55,$55,$43,$44,$56,$57,$58,$59,$5a,$5b,$23,$23,$29,$29,$58,$58
RoomScore3:
 byte $0d,$0d,$12,$13,$33,$34,$0e,$0f,$14,$15,$32,$32,$5c,$5d,$3a,$3a
 byte $5e,$5f,$03,$13,$33,$34,$56,$57,$60,$61,$16,$17,$10,$11,$08,$08
 byte $18,$62,$3f,$40,$63,$64,$1b,$1b,$65,$66,$3f,$40,$67,$68,$3d,$3d
 byte $21,$22,$24,$25,$4b,$4c,$69,$69,$5a,$5b,$43,$44,$58,$58,$6a,$6b
RoomScore4:
 byte $6c,$00,$2f,$32,$6a,$6b,$03,$04,$49,$30,$3b,$52,$4f,$6d,$05,$06
 byte $35,$36,$58,$59,$10,$11,$6e,$6f,$30,$31,$38,$39,$5c,$5d,$32,$32
 byte $18,$62,$1f,$70,$71,$72,$3d,$3e,$65,$65,$73,$3f,$74,$75,$1b,$1b
 byte $21,$22,$43,$25,$69,$6a,$4b,$4c,$5a,$5a,$28,$43,$58,$59,$69,$69
RoomScore5:
 byte $5e,$5e,$0f,$2e,$76,$77,$05,$69,$49,$4a,$3a,$3b,$3f,$40,$32,$32
 byte $00,$00,$11,$6a,$78,$79,$03,$04,$7a,$7b,$7c,$7d,$16,$17,$09,$0a
 byte $50,$50,$20,$7e,$24,$25,$52,$52,$53,$53,$75,$1f,$7e,$7f,$3f,$40
 byte $80,$81,$82,$83,$24,$25,$05,$06,$5a,$5a,$27,$28,$29,$2a,$84,$84
RoomScore6:
 byte $85,$86,$2e,$2f,$0e,$0f,$84,$84,$7a,$7b,$33,$34,$16,$16,$3b,$38
 byte $87,$88,$12,$13,$2c,$2d,$33,$34,$60,$60,$39,$3a,$10,$11,$1c,$1d
 byte $18,$62,$89,$8a,$1f,$1f,$1f,$20,$8b,$8c,$74,$75,$1f,$20,$1b,$1b
 byte $55,$8d,$8e,$8e,$64,$58,$56,$57,$8f,$90,$27,$28,$29,$29,$29,$2a
RoomScore7:
 byte $91,$92,$6a,$10,$03,$04,$56,$84,$60,$61,$6a,$10,$6e,$6f,$3a,$08
 byte $85,$85,$13,$10,$0e,$0f,$93,$94,$95,$96,$97,$73,$7c,$7c,$6d,$16
 byte $50,$51,$63,$64,$98,$99,$74,$74,$54,$50,$1f,$40,$7e,$7f,$1b,$1b
 byte $9a,$9b,$58,$59,$98,$98,$25,$56,$5a,$5b,$6a,$6b,$24,$25,$23,$23
RoomScore8:
 byte $9c,$9c,$9d,$93,$16,$17,$10,$69,$9e,$9e,$39,$97,$9f,$3a,$6b,$69
 byte $87,$88,$10,$a0,$78,$79,$03,$02,$a1,$a2,$09,$0a,$3a,$3b,$4f,$6d
 byte $65,$66,$1f,$1f,$70,$24,$74,$75,$50,$51,$7e,$7e,$a3,$a4,$71,$72
 byte $21,$22,$43,$44,$4b,$4b,$58,$59,$5a,$5a,$a5,$24,$6a,$6b,$69,$69
RoomScore9:
 byte $5e,$91,$a6,$a7,$03,$04,$2e,$02,$60,$60,$6d,$93,$10,$11,$4b,$52
 byte $a8,$a8,$a9,$aa,$6a,$6b,$2c,$02,$49,$4a,$97,$9f,$4f,$6d,$6a,$6b
 byte $18,$62,$1f,$70,$8e,$8e,$7f,$74,$65,$66,$3f,$40,$67,$67,$75,$1b
 byte $80,$81,$63,$64,$12,$13,$1c,$1d,$5a,$5a,$27,$28,$29,$2a,$12,$13
RoomScore10:
 byte $0d,$0d,$02,$ab,$ab,$ac,$02,$02,$ad,$ad,$ae,$08,$08,$08,$af,$b0
 byte $b1,$b1,$b2,$b3,$b4,$b5,$69,$69,$07,$07,$08,$b6,$b6,$b7,$b8,$b9
 byte $1e,$1e,$ba,$ba,$ba,$bb,$bc,$bd,$be,$be,$bf,$1b,$1b,$1b,$c0,$c1
 byte $c2,$c2,$c3,$23,$23,$c4,$c5,$c6,$26,$26,$23,$c7,$c7,$c8,$c9,$ca
RoomScore11:
 byte $cb,$cc,$69,$02,$02,$ab,$ab,$ac,$07,$07,$08,$cd,$cd,$ce,$b8,$b9
 byte $cf,$cf,$b4,$b5,$32,$32,$d0,$d1,$d2,$d3,$08,$08,$d4,$d4,$d4,$ae
 byte $d5,$d5,$d6,$d7,$1b,$1b,$c0,$c1,$1e,$1e,$1b,$ba,$d8,$d9,$c5,$c5
 byte $da,$da,$c4,$db,$23,$23,$dc,$c3,$dd,$de,$df,$c7,$c8,$23,$23,$23
RoomScore12:
 byte $cf,$0d,$02,$b2,$02,$02,$e0,$e1,$07,$07,$b8,$08,$08,$d4,$d4,$ae
 byte $e2,$e2,$e3,$02,$02,$ab,$02,$02,$ad,$e4,$08,$08,$b6,$08,$69,$69
 byte $1e,$1e,$1b,$d6,$c0,$c1,$1b,$1b,$e5,$e6,$1b,$1b,$e7,$bf,$1b,$1b
 byte $26,$26,$c4,$dc,$c3,$23,$84,$84,$e8,$26,$23,$23,$c9,$ca,$23,$23
RoomScore13:
 byte $e9,$dd,$02,$02,$b4,$02,$b2,$b3,$ea,$eb,$08,$08,$08,$08,$ec,$ed
 byte $2b,$ee,$ef,$ef,$e3,$02,$ab,$ac,$37,$37,$b8,$b9,$08,$08,$d4,$ae
 byte $f0,$1e,$1b,$1b,$d6,$d6,$f1,$f2,$1e,$1e,$1b,$e7,$1b,$1b,$ba,$bb
 byte $c2,$26,$23,$c4,$db,$23,$23,$23,$e9,$e9,$c7,$c7,$c8,$c9,$23,$23
RoomScore14:
 byte $cf,$0d,$b2,$b3,$02,$02,$f3,$f4,$07,$07,$d4,$d4,$d4,$ae,$cd,$ce
 byte $f5,$f6,$02,$02,$b4,$b5,$b2,$b3,$ad,$ad,$d4,$ae,$08,$08,$32,$32
 byte $f7,$f8,$c0,$c1,$1b,$1b,$f9,$fa,$fb,$fb,$ba,$bb,$1b,$1b,$e7,$e7
 byte $da,$fc,$dc,$c3,$23,$23,$fd,$fe,$e8,$ff,$c9,$ca,$23,$23,$23,$23
ScoreC0:
 byte $01,$01,$01,$06,$06,$01,$01,$01,$0c,$01,$01,$01,$01,$01,$01,$0c
 byte $0c
ScoreF0:
 byte $17,$17,$0f,$0d,$0d,$12,$11,$11,$1d,$1f,$1f,$14,$0f,$12,$14,$11
 byte $1d
ScoreV0:
 byte $03,$02,$02,$03,$02,$02,$03,$02,$02,$03,$02,$02,$03,$03,$03,$02
 byte $03
ScoreC1:
 byte $0c,$0c,$00,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$01,$01,$0c
 byte $0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$01
 byte $01,$0c,$0c,$0c,$0c
ScoreF1:
 byte $17,$17,$00,$1a,$1a,$1d,$1d,$13,$13,$11,$11,$0f,$0f,$08,$08,$0e
 byte $0e,$0b,$0b,$18,$18,$13,$13,$1d,$1d,$17,$17,$1a,$1a,$11,$11,$08
 byte $08,$0f,$0f,$18,$18
ScoreV1:
 byte $02,$02,$00,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
 byte $02,$02,$02,$02,$02,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
 byte $01,$01,$01,$01,$01
ScoreR1:
 byte $00,$01,$00,$00,$01,$00,$01,$00,$01,$00,$01,$00,$01,$00,$01,$00
 byte $01,$00,$01,$00,$01,$00,$01,$00,$01,$00,$01,$00,$01,$00,$01,$00
 byte $01,$00,$01,$00,$01
ScoreLo: byte <RoomScore0,<RoomScore1,<RoomScore2,<RoomScore3,<RoomScore4,<RoomScore5,<RoomScore6,<RoomScore7,<RoomScore8,<RoomScore9,<RoomScore10,<RoomScore11,<RoomScore12,<RoomScore13,<RoomScore14
ScoreHi: byte >RoomScore0,>RoomScore1,>RoomScore2,>RoomScore3,>RoomScore4,>RoomScore5,>RoomScore6,>RoomScore7,>RoomScore8,>RoomScore9,>RoomScore10,>RoomScore11,>RoomScore12,>RoomScore13,>RoomScore14
BreathCode:
 byte $3f,$3f,$3f,$3f,$00,$00,$00,$00,$3e,$3e,$3e,$3e,$3e,$3e,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $38,$38,$38,$38,$38,$38,$38,$38,$00,$00,$00,$00,$00,$00,$00,$00
 byte $3e,$3e,$3e,$3e,$3e,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $3f,$3f,$3f,$3f,$00,$00,$00,$00,$3e,$3e,$3e,$3e,$3e,$3e,$00,$00
 byte $3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$39,$39,$39,$39,$39,$39,$39,$39
 byte $38,$38,$38,$38,$38,$38,$38,$38,$3b,$3b,$3b,$3b,$3b,$3b,$3b,$00
 byte $3e,$3e,$3e,$3e,$3e,$00,$00,$00,$3f,$3f,$00,$00,$00,$00,$00,$00
 byte $3f,$3f,$3f,$3f,$00,$00,$00,$00,$3e,$3e,$3e,$3e,$3e,$3e,$00,$00
 byte $3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$99,$99,$99,$39,$39,$39,$39,$39
 byte $38,$38,$38,$38,$38,$38,$38,$38,$3b,$3b,$3b,$3b,$3b,$3b,$3b,$00
 byte $3e,$3e,$3e,$3e,$3e,$00,$00,$00,$3f,$3f,$00,$00,$00,$00,$00,$00
