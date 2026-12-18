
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
 ; Only PLAY reaches this jump; A=0 from CampaignAudio lda title.
 ; Read physical FIRE: fireprev may be synthetic (Disarm).
 bit INPT4
 bmi ScoreUnmuted
 ; MusicFrame only normalizes 0->50 at entry. Legal frame-boundary
 ; rem is 0..49. Undo this normalization so pause is bit-exact.
 ldy musicRem
 cpy #50
 bne FireSfx
 sta musicRem
FireSfx:
 ldy sound
 beq FireVolumeZero
 dec sound
FireVolumeZero:
 sta AUDV0
 sta AUDV1
 jmp MusicReturn
ScoreUnmuted:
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
 sbc #0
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
 jmp BreathTry
 ; fixed original space, unused only inside isolated experiment
 ds 27-(ScoreUnmuted-NewScore),$ea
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
 byte $00,$00,$01,$01,$02,$02,$02,$02,$03,$03,$03,$03,$00,$00,$01,$00
 byte $00,$02,$02,$02,$01,$01,$00,$03,$00,$00,$04,$04,$04,$04,$02,$02
 byte $01,$01,$03,$03,$05,$05,$03,$03,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
ScorePair1:
 byte $00,$01,$02,$03,$00,$01,$04,$05,$02,$03,$06,$07,$08,$09,$0a,$0b
 byte $0c,$02,$03,$0a,$0d,$0e,$0a,$0a,$0d,$0e,$02,$03,$06,$07,$0b,$0c
 byte $08,$09,$0f,$10,$08,$09,$00,$01,$11,$12,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
RoomScore0:
 byte $00,$00,$00,$00,$00,$00,$00,$01,$02,$02,$02,$02,$02,$02,$02,$03
 byte $00,$00,$00,$00,$00,$00,$00,$01,$02,$02,$02,$02,$02,$02,$02,$03
 byte $04,$04,$04,$04,$04,$04,$04,$05,$06,$06,$06,$06,$06,$06,$06,$07
 byte $08,$08,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$0b
RoomScore1:
 byte $0c,$0c,$0c,$0c,$0c,$0c,$0c,$0d,$02,$02,$02,$02,$02,$03,$0e,$0e
 byte $0f,$0f,$0f,$0f,$0f,$0f,$0f,$10,$02,$02,$02,$02,$02,$02,$02,$02
 byte $11,$11,$11,$11,$11,$11,$11,$12,$06,$06,$06,$06,$06,$07,$13,$13
 byte $08,$08,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$0b
RoomScore2:
 byte $00,$00,$00,$00,$00,$00,$00,$01,$14,$14,$14,$14,$14,$14,$14,$15
 byte $16,$16,$0c,$0c,$0c,$0c,$0c,$0d,$02,$02,$02,$02,$02,$02,$02,$03
 byte $04,$04,$04,$04,$04,$04,$04,$05,$06,$06,$06,$06,$06,$06,$06,$07
 byte $08,$08,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0a,$0a,$0b,$17,$17
RoomScore3:
 byte $18,$18,$18,$18,$18,$18,$18,$19,$02,$02,$02,$02,$02,$02,$02,$03
 byte $00,$00,$00,$00,$00,$00,$00,$01,$14,$14,$14,$14,$14,$15,$0e,$0e
 byte $04,$04,$04,$04,$04,$04,$04,$05,$11,$11,$11,$11,$11,$11,$11,$11
 byte $1a,$1a,$1a,$1a,$1a,$1a,$1a,$1b,$1c,$1c,$1c,$1c,$1c,$1c,$1c,$1d
RoomScore4:
 byte $0f,$0f,$0f,$0f,$0f,$0f,$0f,$10,$02,$02,$02,$02,$02,$03,$0e,$0e
 byte $0c,$0c,$0c,$0c,$0c,$0c,$0c,$0d,$02,$02,$02,$02,$02,$03,$0e,$0e
 byte $1e,$1e,$1e,$1e,$1e,$1e,$1e,$1f,$06,$06,$06,$06,$06,$06,$06,$07
 byte $08,$08,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0a,$0a,$0b,$17,$17
RoomScore5:
 byte $00,$00,$00,$00,$00,$00,$00,$01,$20,$20,$20,$20,$20,$20,$20,$21
 byte $00,$00,$00,$00,$00,$01,$16,$16,$14,$14,$14,$14,$14,$14,$14,$15
 byte $04,$04,$04,$04,$04,$04,$04,$05,$06,$06,$06,$06,$06,$06,$06,$07
 byte $22,$22,$22,$22,$22,$22,$22,$23,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$0b
RoomScore6:
 byte $24,$24,$24,$24,$24,$24,$24,$25,$02,$02,$02,$02,$02,$02,$02,$03
 byte $24,$24,$24,$24,$24,$24,$24,$25,$02,$02,$02,$02,$02,$02,$02,$03
 byte $04,$04,$04,$04,$04,$05,$13,$13,$06,$06,$06,$06,$06,$06,$06,$07
 byte $17,$17,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$0b
RoomScore7:
 byte $18,$18,$18,$18,$18,$18,$18,$18,$14,$14,$14,$14,$14,$14,$14,$15
 byte $00,$00,$00,$00,$00,$00,$00,$01,$02,$02,$02,$02,$02,$02,$02,$03
 byte $04,$04,$04,$04,$04,$05,$13,$13,$11,$11,$11,$11,$11,$11,$11,$11
 byte $08,$08,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$0b
RoomScore8:
 byte $00,$00,$00,$00,$00,$00,$00,$01,$02,$02,$02,$02,$02,$02,$02,$03
 byte $18,$18,$18,$18,$18,$18,$18,$19,$20,$20,$20,$20,$20,$21,$0e,$0e
 byte $04,$04,$04,$04,$04,$04,$04,$05,$06,$06,$06,$06,$06,$06,$06,$07
 byte $26,$26,$26,$26,$26,$26,$26,$27,$17,$17,$0a,$0a,$0a,$0a,$0a,$0b
RoomScore9:
 byte $00,$00,$00,$00,$00,$00,$00,$01,$02,$02,$02,$02,$02,$02,$02,$03
 byte $28,$28,$28,$28,$28,$28,$28,$29,$14,$14,$14,$14,$14,$15,$0e,$0e
 byte $04,$04,$04,$04,$04,$04,$04,$05,$06,$06,$06,$06,$06,$07,$13,$13
 byte $08,$08,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$0b
RoomScore10:
 byte $0f,$0f,$0f,$0f,$0f,$0f,$0f,$10,$02,$02,$02,$02,$03,$0e,$0e,$0e
 byte $00,$00,$00,$00,$00,$00,$00,$01,$02,$02,$02,$02,$02,$03,$0e,$0e
 byte $1e,$1e,$1e,$1e,$1e,$1e,$1e,$1f,$11,$11,$11,$11,$11,$12,$13,$13
 byte $08,$08,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0a,$0a,$0b,$17,$17
RoomScore11:
 byte $18,$18,$18,$18,$18,$19,$16,$16,$0e,$0e,$02,$02,$02,$02,$02,$03
 byte $00,$00,$00,$00,$00,$00,$00,$01,$14,$14,$14,$14,$15,$0e,$0e,$0e
 byte $04,$04,$04,$04,$04,$04,$04,$05,$06,$06,$06,$06,$06,$07,$13,$13
 byte $08,$08,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0a,$0b,$17,$17,$17
RoomScore12:
 byte $0f,$0f,$0f,$0f,$10,$16,$16,$16,$02,$02,$02,$02,$02,$02,$02,$03
 byte $28,$28,$28,$28,$28,$29,$16,$16,$02,$02,$02,$03,$0e,$0e,$0e,$0e
 byte $04,$04,$04,$04,$04,$04,$04,$05,$11,$11,$11,$11,$12,$13,$13,$13
 byte $08,$08,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0b,$17,$17,$17,$17
RoomScore13:
 byte $00,$00,$00,$00,$00,$00,$00,$01,$14,$14,$14,$15,$0e,$0e,$0e,$0e
 byte $28,$28,$28,$28,$28,$28,$28,$29,$02,$02,$02,$03,$0e,$0e,$0e,$0e
 byte $1e,$1e,$1e,$1e,$1e,$1f,$13,$13,$06,$06,$06,$06,$07,$13,$13,$13
 byte $08,$08,$08,$08,$08,$09,$17,$17,$0a,$0a,$0a,$0b,$17,$17,$17,$17
RoomScore14:
 byte $00,$00,$00,$00,$00,$00,$00,$01,$02,$02,$02,$02,$02,$03,$0e,$0e
 byte $00,$00,$00,$00,$00,$00,$00,$01,$02,$02,$02,$02,$02,$03,$0e,$0e
 byte $04,$04,$04,$04,$04,$04,$04,$05,$06,$06,$06,$06,$07,$13,$13,$13
 byte $08,$08,$08,$08,$08,$08,$08,$09,$0a,$0a,$0a,$0b,$17,$17,$17,$17
ScoreC0:
 byte $01,$06,$01,$01,$01,$0c,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00
ScoreF0:
 byte $17,$0d,$11,$1f,$0f,$1d,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00
ScoreV0:
 byte $01,$01,$01,$01,$01,$01,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00
ScoreC1:
 byte $0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$00,$01,$01,$0c,$0c,$0c
 byte $0c,$0c,$0c,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00
ScoreF1:
 byte $1a,$1a,$1d,$1d,$11,$11,$0f,$0f,$17,$17,$00,$14,$14,$13,$13,$0e
 byte $0e,$18,$18,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00
ScoreV1:
 byte $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$00,$01,$01,$01,$01,$01
 byte $01,$01,$01,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00
ScoreR1:
 byte $00,$01,$00,$01,$00,$01,$00,$01,$00,$01,$00,$00,$01,$00,$01,$00
 byte $01,$00,$01,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00
ScoreLo: byte <RoomScore0,<RoomScore1,<RoomScore2,<RoomScore3,<RoomScore4,<RoomScore5,<RoomScore6,<RoomScore7,<RoomScore8,<RoomScore9,<RoomScore10,<RoomScore11,<RoomScore12,<RoomScore13,<RoomScore14
ScoreHi: byte >RoomScore0,>RoomScore1,>RoomScore2,>RoomScore3,>RoomScore4,>RoomScore5,>RoomScore6,>RoomScore7,>RoomScore8,>RoomScore9,>RoomScore10,>RoomScore11,>RoomScore12,>RoomScore13,>RoomScore14
BreathCode:
 byte $00,$1b,$00,$17,$00,$15,$00,$00,$00,$1b,$00,$17,$00,$15,$00,$00
 byte $00,$1b,$00,$17,$00,$15,$00,$00,$00,$1b,$00,$17,$00,$15,$00,$00
 byte $00,$1b,$00,$17,$00,$15,$00,$00,$00,$1b,$00,$17,$00,$15,$00,$00
 byte $3e,$3e,$3e,$3e,$3e,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$1b,$93,$00,$15,$00,$11,$00,$3e,$3e,$3e,$3e,$3e,$3e,$00,$00
 byte $00,$1b,$93,$00,$15,$00,$11,$00,$39,$39,$39,$39,$39,$39,$39,$39
 byte $00,$1b,$93,$00,$15,$00,$11,$00,$3b,$3b,$3b,$3b,$3b,$3b,$3b,$00
 byte $00,$1b,$93,$00,$15,$00,$11,$00,$3f,$3f,$00,$00,$00,$00,$00,$00
 byte $3f,$3f,$3f,$3f,$00,$00,$00,$00,$00,$1b,$93,$00,$15,$00,$11,$00
 byte $00,$1b,$93,$00,$15,$00,$11,$00,$00,$1b,$93,$00,$15,$00,$11,$00
 byte $00,$1b,$93,$00,$15,$00,$11,$00,$00,$1b,$93,$00,$15,$00,$11,$00
 byte $3e,$3e,$3e,$3e,$3e,$00,$00,$00,$00,$1b,$93,$00,$15,$00,$11,$00
