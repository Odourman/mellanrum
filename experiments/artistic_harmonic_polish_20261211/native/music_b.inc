; Reference S bank0 blob 4fe3888db5f1111f14686ddcf933fcb767e8d4af / PR69 composition eb174e3d45013c53b01b37bce70d11a5ea62cc48
; Adapted frame phase: independent page modulo 25, low frame continues across modes.
MusicFrame:
 ldx musicPage
 ldy frame
 bne MusicPageReady
 lda musicParity
 eor #1
 sta musicParity
 inx
 cpx #25
 bcc StoreMusicPage
 ldx #0
StoreMusicPage:
 stx musicPage
MusicPageReady:
 lda title
 cmp #2
 bne ClockMusic
 ldx #0
 lda codaHi
 asl
 clc
 adc #1
 jmp CodaBass
ClockMusic:
 lda HighRem,x
 clc
 adc LowRem,y
 cmp #50
 bcc ClockCarry
 sbc #50
ClockCarry:
 sta musicRem
 lda HighBeat,x
 adc LowBeat,y
 and #63
 tax
 stx harmonicBeat
 lda BassVolume,x
 ldy musicRem
 cpy #12
 bcc BaseVolume
 cpy #40
 bcs BaseVolume
 clc
 adc #1
BaseVolume:
 ; S campaign act II boost and act III alternating page attenuation; win/title use base volume.
 ldy title
 bne ActDynamicsDone
 ldy won
 bne ActDynamicsDone
 ldy slot
 cpy #5
 bcc ActDynamicsDone
 cpy #10
 bcs ActThreeVol
 ldy musicRem
 cpy #6
 bcs ActDynamicsDone
 clc
 adc #1
 bne ActDynamicsDone
ActThreeVol:
 ldy musicParity
 beq ActDynamicsRestore
 lda BassVolume,x
 sec
 sbc #1
 bne ActDynamicsDone
ActDynamicsRestore:
 lda BassVolume,x
ActDynamicsDone:
 sta AUDV0
 lda BassNotes,x
 tax
 jmp BassRegisters
CodaBass:
 sta AUDV0
BassRegisters:
 lda NoteControl,x
 sta AUDC0
 lda NoteDivisor,x
 sta AUDF0
 ; R2 proposed causal cue mapping, not old S room/AI mechanics or final artistic acceptance.
 lda title
 beq CueAllowed
 cmp #5
 bne QuietSfx
CueAllowed:
 lda sound
 beq QuietSfx
 dec sound
 ldx sfxID
 clc
 adc CueOffset,x
 tax
 lda sfxID
 cmp #2
 bcc ChordPrimary
 cmp #4
 bcc RoughCue
 cmp #8
 bcs RoughCue
 cmp #6
 beq ChordPrimary
 ldy harmonicBeat
 lda HarmonicSecondary,y
 jmp ToneCue
ChordPrimary:
 ldy harmonicBeat
 lda HarmonicPrimary,y
ToneCue:
 tay
 lda NoteControl,y
 sta AUDC1
 lda NoteDivisor,y
 sta AUDF1
 jmp CueEnvelope
RoughCue:
 lda CueControl,x
 sta AUDC1
 lda CueDivisor,x
 sta AUDF1
CueEnvelope:
 lda CueVolume,x
 sta AUDV1
 jmp $ffd0
QuietSfx:
 lda #0
 sta AUDV1
 jmp $ffd0
HighBeat:
 byte $00,$05,$0a,$0f,$14,$19,$1e,$23,$28,$2e,$33,$38,$3d,$02,$07,$0c
 byte $11,$17,$1c,$21,$26,$2b,$30,$35,$3a
HighRem:
 byte $00,$06,$0c,$12,$18,$1e,$24,$2a,$30,$04,$0a,$10,$16,$1c,$22,$28
 byte $2e,$02,$08,$0e,$14,$1a,$20,$26,$2c
LowBeat:
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
 byte $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
 byte $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
 byte $01,$01,$01,$01,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
 byte $02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
 byte $02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
 byte $02,$02,$02,$02,$02,$02,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03
 byte $03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03
 byte $03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03
 byte $03,$03,$03,$03,$03,$03,$03,$03,$04,$04,$04,$04,$04,$04,$04,$04
 byte $04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04
 byte $04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04
 byte $04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$05,$05,$05,$05,$05,$05
LowRem:
 byte $00,$01,$02,$03,$04,$05,$06,$07,$08,$09,$0a,$0b,$0c,$0d,$0e,$0f
 byte $10,$11,$12,$13,$14,$15,$16,$17,$18,$19,$1a,$1b,$1c,$1d,$1e,$1f
 byte $20,$21,$22,$23,$24,$25,$26,$27,$28,$29,$2a,$2b,$2c,$2d,$2e,$2f
 byte $30,$31,$00,$01,$02,$03,$04,$05,$06,$07,$08,$09,$0a,$0b,$0c,$0d
 byte $0e,$0f,$10,$11,$12,$13,$14,$15,$16,$17,$18,$19,$1a,$1b,$1c,$1d
 byte $1e,$1f,$20,$21,$22,$23,$24,$25,$26,$27,$28,$29,$2a,$2b,$2c,$2d
 byte $2e,$2f,$30,$31,$00,$01,$02,$03,$04,$05,$06,$07,$08,$09,$0a,$0b
 byte $0c,$0d,$0e,$0f,$10,$11,$12,$13,$14,$15,$16,$17,$18,$19,$1a,$1b
 byte $1c,$1d,$1e,$1f,$20,$21,$22,$23,$24,$25,$26,$27,$28,$29,$2a,$2b
 byte $2c,$2d,$2e,$2f,$30,$31,$00,$01,$02,$03,$04,$05,$06,$07,$08,$09
 byte $0a,$0b,$0c,$0d,$0e,$0f,$10,$11,$12,$13,$14,$15,$16,$17,$18,$19
 byte $1a,$1b,$1c,$1d,$1e,$1f,$20,$21,$22,$23,$24,$25,$26,$27,$28,$29
 byte $2a,$2b,$2c,$2d,$2e,$2f,$30,$31,$00,$01,$02,$03,$04,$05,$06,$07
 byte $08,$09,$0a,$0b,$0c,$0d,$0e,$0f,$10,$11,$12,$13,$14,$15,$16,$17
 byte $18,$19,$1a,$1b,$1c,$1d,$1e,$1f,$20,$21,$22,$23,$24,$25,$26,$27
 byte $28,$29,$2a,$2b,$2c,$2d,$2e,$2f,$30,$31,$00,$01,$02,$03,$04,$05
BassNotes:
 byte $05,$05,$00,$02,$00,$00,$04,$00,$03,$03,$00,$00,$04,$04,$01,$04
 byte $05,$05,$05,$00,$00,$00,$00,$04,$03,$03,$03,$00,$04,$04,$04,$04
 byte $05,$05,$02,$05,$00,$00,$04,$00,$03,$03,$00,$03,$04,$04,$01,$04
 byte $05,$05,$00,$05,$00,$00,$00,$00,$03,$03,$00,$00,$04,$04,$04,$04
BassVolume:
 byte $03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02
 byte $03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02
 byte $03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02
 byte $03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02
NoteControl:
 byte $01,$0c,$01,$01,$01,$06,$0c,$0c,$0c,$01,$0c,$0c,$0c,$0c,$04
NoteDivisor:
 byte $17,$1a,$12,$11,$0f,$06,$1f,$1d,$17,$08,$13,$11,$0f,$0e,$13
CueOffset: byte $00,$06,$0c,$12,$17,$1b,$29,$2d,$31,$3a
CueControl: byte $00,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08
CueDivisor: byte $00,$17,$17,$17,$1d,$1d,$1d,$1d,$1d,$1d,$0f,$0f,$0f,$1d,$1d,$1d,$1d,$1d,$1d,$1d,$1d,$1d,$1d,$1d,$17,$17,$17,$17,$1d,$1d,$1d,$1d,$1d,$1d,$1d,$1d,$13,$13,$13,$13,$13,$13,$1f,$1f,$1f,$1f,$17,$17,$17,$17,$19,$19,$19,$19,$19,$19,$19,$19,$19,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f,$1f
CueVolume: byte $00,$00,$00,$00,$00,$01,$01,$00,$00,$01,$01,$01,$01,$00,$00,$00,$01,$01,$01,$00,$00,$01,$01,$02,$00,$01,$01,$01,$00,$00,$00,$00,$01,$01,$01,$01,$01,$01,$02,$02,$02,$02,$00,$00,$01,$01,$00,$01,$01,$01,$00,$00,$00,$01,$01,$01,$02,$02,$02,$00,$00,$00,$00,$01,$01,$01,$01,$01,$01,$01,$02,$02,$02,$02,$02,$02,$02,$02,$02
HarmonicPrimary: byte $07,$07,$08,$07,$08,$08,$08,$08,$07,$07,$0b,$0b,$01,$01,$0c,$01,$07,$07,$07,$08,$08,$08,$08,$08,$07,$07,$07,$0b,$01,$01,$01,$01,$07,$07,$07,$07,$08,$08,$08,$08,$07,$07,$0b,$07,$01,$01,$0c,$01,$07,$07,$08,$07,$08,$08,$08,$08,$07,$07,$0b,$0b,$01,$01,$01,$01
HarmonicSecondary: byte $08,$08,$0b,$08,$0a,$0a,$07,$0a,$0b,$0b,$07,$07,$0c,$0c,$01,$0c,$08,$08,$08,$0b,$0a,$0a,$0a,$07,$0b,$0b,$0b,$07,$0c,$0c,$0c,$0c,$08,$08,$08,$08,$0a,$0a,$07,$0a,$0b,$0b,$07,$0b,$0c,$0c,$01,$0c,$08,$08,$0b,$08,$0a,$0a,$0a,$0a,$0b,$0b,$07,$07,$0c,$0c,$0c,$0c
