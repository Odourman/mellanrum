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
 sta harmonicBeat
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
 lda harmonicBeat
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
CueF: byte $17,$1d,$17,$17,$11,$11,$1d,$13,$17,$1d,$17,$1d,$11,$11,$1d,$0f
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
