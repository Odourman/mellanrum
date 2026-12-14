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
 jmp RoomScore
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
 sta numLo
 sta AUDV0
 lda #0
 sta AUDV1
 lda title
 beq *+5
 jmp CueNormal
 lda deathTimer
 bne DeathSound
 lda effectTimer
 bne *+5
 jmp CueNormal
 lda eventFlags
 and #4
 beq *+5
 jmp CueNormal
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
 beq EventCH1
 cmp #1
 beq EventAttenuate
 cmp #2
 beq EventMute
 lda #1
 sta AUDC0
 lda #23
 sta AUDF0
 lda #2
 sta AUDV0
 jmp EventCH1
EventAttenuate:
 lda numLo
 beq EventCH1
 sec
 sbc #1
 sta AUDV0
 jmp EventCH1
EventMute:
 lda #0
 sta AUDV0
EventCH1:
 lda ProfileC,x
 sta AUDC1
 lda ProfileF,x
 sta AUDF1
 lda ProfileV,x
 sta AUDV1
 jmp SilenceCue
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
SilenceCue:
 lda #0
 sta sound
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


RoomScore:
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
 sta numDigit
 and #127
 tax
 lda PairC0,x
 sta AUDC0
 lda PairF0,x
 sta AUDF0
 lda musicPage
 and #3
 bne ScoreBassWeak
 lda #3
 bne ScoreBassReady
ScoreBassWeak:
 lda #2
ScoreBassReady:

 sta numLo
 lda candidate
 and #96
 cmp #96
 bne ScoreNoPhaseDuck
 dec numLo
ScoreNoPhaseDuck:
 lda numLo

 sta numLo
 sta AUDV0
 lda deathTimer
 beq ScoreNotDeath
 lda #0
 sta AUDV1
 jmp DeathSound
ScoreNotDeath:
 lda effectTimer
 beq ScoreNoEvent
 lda eventFlags
 and #4
 bne ScoreNoEvent
 ; original short-event table only. Preserve the score pair index in Y-free scratch.
 ldx map
 lda EventSoundLo,x
 sta optr
 lda EventSoundHi,x
 sta optr+1
 ldy effectTimer
 dey
 lda (optr),y
 tax
 lda ProfileMode,x
 beq ScoreEventNoDuck
 lda numLo
 cmp #2
 bcc ScoreEventNoDuck
 sbc #1
 sta AUDV0
ScoreEventNoDuck:
 lda sound
 beq ScoreEventNoCue
 lda sfxID
 cmp #11
 bne ScoreCueJump
 lda #0
 sta sound
ScoreEventNoCue:
 lda ProfileV,x
 beq ScoreEventMelody
 sta AUDV1
 lda ProfileC,x
 sta AUDC1
 lda ProfileF,x
 sta AUDF1
 jmp ClockNext
ScoreCueJump:
 jmp CueNormal
ScoreEventMelody:
 lda numDigit
 and #127
 tax
 jmp ScoreMelody
ScoreNoEvent:
 lda sound
 beq ScoreMelody
 jmp CueNormal
ScoreMelody:
 lda PairC1,x
 sta AUDC1
 lda PairF1,x
 sta AUDF1
 lda PairC1,x
 beq ScoreRest
 ldy map
 cpy #10
 bcs ScoreMelodyLow
 lda #2
 bne ScoreMelodyVol
ScoreMelodyLow:
 lda #1
ScoreMelodyVol:
 sta AUDV1
 jmp ClockNext
ScoreRest:
 lda #0
 sta AUDV1

ScoreNoise:
 lda candidate
 and #96
 beq ScoreClock
 lda candidate
 and #124
 asl
 sta numLo
 lda frame
 and #7
 ora numLo
 tax
 lda NoisePacked,x
 beq ScoreClock
 tax
 and #31
 sta AUDF1
 lda #8
 sta AUDC1
 txa
 bmi ScoreNoiseTwo
 lda #1
 bne ScoreNoiseVol
ScoreNoiseTwo:
 lda #2
ScoreNoiseVol:
 sta AUDV1
ScoreClock:
 jmp ClockNext

PairC0:
 byte 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1
 byte 1,1,1,1,1,1,1,1,1,1,1,1,6,6,6,6
 byte 6,6,6,12,12,1,1,1,1,1,1,1,1,12,12,12
 byte 12,12,12,12,12,1,1,1,1,1,1,1,1,1
PairF0:
 byte 18,18,18,18,18,18,18,18,17,17,17,17,17,17,31,31
 byte 31,31,31,31,15,15,15,15,15,15,15,15,13,13,13,13
 byte 13,13,13,17,17,23,23,23,23,23,23,23,23,29,29,29
 byte 29,29,29,29,29,20,20,20,20,20,20,20,20,20
PairC1:
 byte 0,12,12,12,12,12,12,12,0,1,12,12,12,12,0,12
 byte 12,12,12,12,0,12,12,12,12,12,12,12,0,12,12,12
 byte 12,12,12,1,12,0,12,12,12,12,12,12,12,0,12,1
 byte 12,12,12,12,12,0,12,1,12,12,12,12,12,12
PairF1:
 byte 0,23,11,19,17,29,14,26,0,8,17,29,14,26,0,19
 byte 15,29,14,26,0,23,24,19,17,29,14,26,0,23,11,19
 byte 17,29,14,8,14,0,23,11,24,19,29,14,26,0,23,8
 byte 19,17,29,14,26,0,23,8,19,17,15,29,14,26
 align 256
NoisePacked:
 byte 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 byte 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 byte 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 byte 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 byte 95,95,95,95,0,0,0,0,94,94,94,94,94,94,0,0
 byte 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 byte 88,88,88,88,88,88,88,88,0,0,0,0,0,0,0,0
 byte 94,94,94,94,94,0,0,0,0,0,0,0,0,0,0,0
 byte 95,95,95,95,0,0,0,0,94,94,94,94,94,94,0,0
 byte 92,92,92,92,92,92,92,92,89,89,89,89,89,89,89,89
 byte 88,88,88,88,88,88,88,88,91,91,91,91,91,91,91,0
 byte 94,94,94,94,94,0,0,0,95,95,0,0,0,0,0,0
 byte 95,95,95,95,0,0,0,0,94,94,94,94,94,94,0,0
 byte 92,92,92,92,92,92,92,92,217,217,217,89,89,89,89,89
 byte 88,88,88,88,88,88,88,88,91,91,91,91,91,91,91,0
 byte 94,94,94,94,94,0,0,0,95,95,0,0,0,0,0,0
ScoreLo:
 byte <Score0,<Score1,<Score2,<Score3,<Score4,<Score5,<Score6,<Score7,<Score8,<Score9,<Score10,<Score11,<Score12,<Score13,<Score14
ScoreHi:
 byte >Score0,>Score1,>Score2,>Score3,>Score4,>Score5,>Score6,>Score7,>Score8,>Score9,>Score10,>Score11,>Score12,>Score13,>Score14
 align 64
Score0:
 byte 38,38,37,37,44,44,25,25,28,28,28,28,29,29,33,33
 byte 37,37,41,41,21,21,27,27,33,33,28,28,28,28,3,3
 byte 13,13,13,13,8,8,50,50,8,8,8,8,8,8,10,10
 byte 17,17,14,14,14,14,61,61,14,14,14,14,16,16,15,15
Score1:
 byte 20,20,42,42,38,38,38,44,31,31,28,28,0,0,1,1
 byte 44,44,38,38,37,37,42,42,0,0,32,32,31,31,29,29
 byte 8,8,13,13,61,61,10,10,11,11,11,11,8,8,49,49
 byte 14,14,17,17,19,19,19,19,58,58,15,15,14,14,14,14
Score2:
 byte 56,56,37,44,38,38,25,25,29,29,33,33,28,28,48,48
 byte 21,21,44,44,42,42,42,42,28,28,31,31,3,4,29,29
 byte 10,10,13,13,45,45,50,50,9,9,11,11,45,45,10,10
 byte 19,19,19,19,59,59,56,56,16,16,14,14,15,15,56,56
Score3:
 byte 37,37,27,27,1,1,41,41,33,33,0,0,46,46,31,31
 byte 41,41,44,27,1,1,59,59,32,32,3,3,21,21,28,28
 byte 13,13,49,49,60,60,8,8,12,12,49,49,35,35,11,11
 byte 17,17,61,61,48,48,20,20,16,16,19,19,56,56,23,23
Score4:
 byte 42,38,38,0,23,23,44,44,29,31,31,45,4,4,25,25
 byte 44,44,56,56,21,21,5,5,31,31,32,32,46,46,0,0
 byte 13,13,10,57,47,47,11,11,12,12,51,49,9,9,8,8
 byte 17,17,19,61,20,23,48,48,16,16,16,19,56,56,20,20
Score5:
 byte 41,41,41,38,7,7,25,20,29,29,31,31,49,49,0,0
 byte 38,38,21,23,43,43,44,44,34,34,24,24,3,3,29,29
 byte 10,10,10,12,61,61,45,45,9,9,9,10,12,12,49,49
 byte 15,15,18,18,61,61,25,25,16,16,16,16,15,15,53,53
Score6:
 byte 7,1,38,38,41,41,53,53,34,34,1,1,3,3,31,32
 byte 23,23,27,27,42,42,1,1,32,32,32,31,21,21,50,50
 byte 13,13,55,55,10,10,10,10,51,51,9,9,10,10,8,8
 byte 19,19,51,51,60,56,59,59,61,61,16,16,15,15,15,15
Score7:
 byte 43,43,23,21,44,44,59,53,32,32,23,21,5,5,31,28
 byte 7,7,27,21,41,41,6,6,30,30,34,51,24,24,4,3
 byte 10,10,60,60,52,52,9,9,9,10,10,49,12,12,8,8
 byte 18,18,56,56,52,52,61,59,16,16,23,23,61,61,14,14
Score8:
 byte 39,39,2,6,3,3,21,20,4,4,32,34,34,31,23,20
 byte 23,23,21,54,43,43,44,37,50,50,29,29,31,31,4,4
 byte 12,12,10,10,57,61,9,9,10,10,12,12,36,36,47,47
 byte 17,17,19,19,48,48,56,56,16,16,58,61,23,23,20,20
Score9:
 byte 41,43,26,2,44,44,38,37,32,32,4,6,21,21,48,45
 byte 40,40,40,40,23,23,42,37,29,29,34,34,4,4,23,23
 byte 13,13,10,57,51,51,12,9,12,12,49,49,35,35,9,8
 byte 15,15,60,60,27,27,50,50,16,16,16,16,15,15,27,27
Score10:
 byte 37,37,37,41,41,41,37,37,33,33,33,28,28,28,1,1
 byte 44,44,44,44,38,38,20,20,28,28,28,32,32,32,31,31
 byte 8,8,9,9,9,9,61,61,11,11,11,8,8,8,10,10
 byte 19,19,19,14,14,17,50,50,14,14,14,16,16,16,15,15
Score11:
 byte 25,25,20,37,37,41,41,41,28,28,28,29,29,29,31,31
 byte 38,38,38,38,0,0,7,7,4,4,28,28,33,33,33,33
 byte 61,61,13,13,8,8,10,10,8,8,8,9,47,47,50,50
 byte 17,17,17,17,14,14,19,19,56,56,58,16,16,14,14,14
Score12:
 byte 38,37,37,44,37,37,5,5,28,28,31,28,28,33,33,33
 byte 40,40,40,37,37,41,37,37,33,33,28,28,32,28,20,20
 byte 8,8,8,13,10,10,8,8,47,45,8,8,11,11,8,8
 byte 14,14,17,19,19,14,53,53,16,14,14,14,15,15,14,14
Score13:
 byte 53,56,37,37,38,37,44,44,29,29,28,28,28,28,49,49
 byte 20,22,40,40,40,37,41,41,0,0,31,31,28,28,33,33
 byte 10,8,8,8,13,13,52,52,8,8,8,11,8,8,9,9
 byte 19,14,14,17,17,14,14,14,53,53,16,16,16,15,14,14
Score14:
 byte 38,37,44,44,37,37,42,42,28,28,33,33,33,33,29,29
 byte 41,41,37,37,38,38,44,44,33,33,33,33,28,28,0,0
 byte 13,13,10,10,8,8,59,59,9,9,9,9,8,8,11,11
 byte 17,17,19,19,14,14,56,56,16,16,15,15,14,14,14,14
