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

 bit numDigit
 bpl ScoreClock
 lda candidate
 and #64
 beq ScoreClock
 lda musicRem
 cmp #5
 bcc ScoreNoise
 cmp #26
 bcc ScoreClock
 cmp #30
 bcc ScoreNoise
 bcs ScoreClock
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
 byte 38,166,37,165,44,172,25,153,28,28,28,156,29,157,33,161
 byte 37,165,41,169,21,149,27,155,33,161,28,28,28,156,3,131
 byte 13,13,13,141,8,136,50,178,8,8,8,8,8,136,10,138
 byte 17,145,14,14,14,142,61,189,14,14,14,142,16,144,15,143
Score1:
 byte 20,148,42,170,38,38,166,44,31,159,28,28,0,128,1,129
 byte 44,172,38,166,37,165,42,170,0,128,32,160,31,159,29,157
 byte 8,136,13,13,61,189,10,138,11,11,11,139,8,136,49,177
 byte 14,142,17,145,19,19,19,147,58,186,15,143,14,14,14,14
Score2:
 byte 56,184,37,44,38,166,25,153,29,157,33,161,28,156,48,176
 byte 21,149,44,172,42,42,42,170,28,156,31,31,131,4,29,157
 byte 10,138,13,141,45,173,50,178,9,137,11,139,45,173,10,138
 byte 19,19,19,147,59,187,56,184,16,144,14,142,15,15,56,56
Score3:
 byte 37,165,27,155,1,129,41,169,33,161,0,128,46,174,31,31
 byte 41,169,44,155,1,129,59,187,32,160,3,131,21,149,28,156
 byte 13,141,49,177,60,188,8,136,12,140,49,177,35,163,11,11
 byte 17,145,61,189,48,176,20,148,16,144,19,147,56,56,23,151
Score4:
 byte 42,38,166,0,23,151,44,172,29,31,159,45,4,132,25,153
 byte 44,172,56,184,21,149,5,133,31,159,32,160,46,174,0,128
 byte 13,141,10,185,47,175,11,139,12,12,179,49,9,137,8,136
 byte 17,145,19,189,20,23,48,176,16,16,144,19,56,184,20,148
Score5:
 byte 41,41,169,38,7,135,25,20,29,157,31,159,49,177,0,128
 byte 38,38,149,23,43,171,44,172,34,162,24,152,3,131,29,157
 byte 10,10,138,12,61,189,45,173,9,9,137,10,12,140,49,177
 byte 15,143,18,146,61,189,25,153,16,16,16,144,15,143,53,181
Score6:
 byte 7,1,38,166,41,169,53,181,34,162,1,129,3,3,159,32
 byte 23,151,27,155,42,170,1,129,32,32,160,31,21,149,50,178
 byte 13,141,55,183,10,10,10,138,51,179,9,137,10,138,8,136
 byte 19,147,51,51,188,56,59,187,61,189,16,144,15,15,15,143
Score7:
 byte 43,171,23,21,44,172,59,53,32,160,23,21,5,133,31,28
 byte 7,7,155,21,41,169,6,134,30,158,34,179,24,24,132,3
 byte 10,138,60,188,52,180,9,9,137,10,10,177,12,140,8,136
 byte 18,146,56,184,52,52,189,59,16,144,23,151,61,189,14,142
Score8:
 byte 39,39,130,6,3,131,21,20,4,4,160,34,162,31,151,20
 byte 23,151,21,182,43,171,44,37,50,178,29,157,31,159,4,132
 byte 12,140,10,10,185,61,9,137,10,138,12,12,36,164,47,175
 byte 17,145,19,147,48,48,56,184,16,16,186,61,23,151,20,148
Score9:
 byte 41,43,154,2,44,172,38,37,32,32,132,6,21,149,48,45
 byte 40,40,40,168,23,151,42,37,29,157,34,162,4,132,23,151
 byte 13,141,10,185,51,51,140,9,12,140,49,177,35,35,137,8
 byte 15,143,60,188,27,155,50,178,16,16,16,144,15,143,27,155
Score10:
 byte 37,37,165,41,41,169,37,165,33,33,161,28,28,156,1,129
 byte 44,44,44,172,38,166,20,20,28,28,156,32,32,160,31,159
 byte 8,136,9,9,9,137,61,189,11,11,139,8,8,136,10,138
 byte 19,19,147,14,142,17,50,178,14,14,142,16,16,144,15,143
Score11:
 byte 25,153,20,37,165,41,41,169,28,28,156,29,29,157,31,159
 byte 38,38,38,166,0,128,7,135,4,132,28,156,33,33,33,161
 byte 61,61,13,141,8,136,10,138,8,8,136,9,47,175,50,50
 byte 17,17,17,145,14,142,19,147,56,184,58,16,144,14,14,142
Score12:
 byte 38,37,165,44,37,165,5,133,28,156,31,28,156,33,33,161
 byte 40,40,168,37,165,41,37,165,33,161,28,156,32,28,20,20
 byte 8,8,136,13,10,138,8,136,47,45,8,136,11,139,8,8
 byte 14,142,17,19,147,14,53,181,16,14,14,142,15,143,14,142
Score13:
 byte 53,56,37,165,38,37,44,172,29,157,28,28,28,156,49,177
 byte 20,22,40,40,168,37,41,169,0,128,31,159,28,156,33,161
 byte 10,8,8,136,13,13,52,180,8,8,136,11,8,136,9,137
 byte 19,14,142,17,145,14,14,14,53,181,16,16,144,15,14,14
Score14:
 byte 38,37,44,172,37,165,42,170,28,156,33,33,33,161,29,157
 byte 41,169,37,165,38,166,44,172,33,33,33,161,28,28,0,128
 byte 13,141,10,138,8,136,59,187,9,9,9,137,8,136,11,11
 byte 17,145,19,147,14,142,56,184,16,144,15,143,14,14,14,142
