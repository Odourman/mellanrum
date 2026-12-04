; MELLANRUM ISSUE26 – REAL F6 BANK 0 – ACT 1.
; Each of five rooms has THREE fully consumed 256-frame streams (768 bytes).
; Every video frame reads and applies all three stream bytes to true TIA registers.
; These live audio scores and background breaths differ in actual emulation.
; This is source, not an audio sample/coprocessor.
        processor 6502
AUDC0=$15
AUDC1=$16
AUDF0=$17
AUDF1=$18
AUDV0=$19
AUDV1=$1A
COLUBK=$09
M_mode=$B8
M_room=$B9
M_presence=$DB
M_soundStep=$F0
M_workX=$E3
M_workY=$E4
        SEG score
        ORG $F000
; Tonal lab: overscan only; no extra persistent RAM. $DE/$DF/$E0 are dead
; render/AI scratch at this point; do not touch ACT II prefetch ($A0-$AE).
; HF-Q01: independent high page mod 25; 25*256=6400=2 phrases.
; $CA persists across game modes. $F0 remains the unchanged low visual clock.
; Coda countdown low lives in dead mode-3 $C9; update music even in coda.
TonalEngine:
        ldx $CA
        ldy $F0
        bne MusicPageReady
        inx
        cpx #25
        bcc StoreMusicPage
        ldx #0
StoreMusicPage:
        stx $CA
MusicPageReady:
        lda $B8
        cmp #3
        bne ClockMusic
        ldx #0
        lda $CB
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
        sta $DE
        lda HighBeat,x
        adc LowBeat,y
        and #63
        tax
        lda BassVolume,x
        beq BaseVolume
        ldy $DE
        cpy #12
        bcc BaseVolume
        cpy #40
        bcs BaseVolume
        clc
        adc #1
BaseVolume:
        ; Acts II and III vary the same score, independently of player effects.
        ldy $B8
        cpy #1
        bne ActDynamicsDone
        ldy $BA
        cpy #2
        bne ActThreeVol
        ldy $DE
        cpy #6
        bcs ActDynamicsDone
        cmp #0
        beq ActDynamicsDone
        clc
        adc #1
        bne ActDynamicsDone
ActThreeVol:
        cpy #3
        bne ActDynamicsDone
        ldy $CB
        tya
        and #1
        beq ActDynamicsDoneRestore
        ; Keep the drone through Presence, reduce on alternate 256-frame pages.
        lda BassVolume,x
        cmp #2
        bcc ActDynamicsDone
        sec
        sbc #1
        bne ActDynamicsDone
ActDynamicsDoneRestore:
        lda BassVolume,x
ActDynamicsDone:
        ldy $B8
        cpy #4
        bne NotFreeVol
        cmp #2
        bcc NotFreeVol
        sec
        sbc #1
NotFreeVol:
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
        lda $B8
        cmp #1
        bne NotCampaignSfx
        jmp CampaignSfx
NotCampaignSfx:
        cmp #2
        bne AudioSkip1
        jmp WinSfx
AudioSkip1:
        cmp #4
        bne AudioSkip2
        jmp FreeSfx
AudioSkip2:
QuietSfx:
        lda #0
        sta AUDV1
        jmp $FF96
        ds $F200-*, $EA
Act1Room0Voice2:
        dc.b $1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A
        dc.b $1B,$1B,$1B,$1B,$1B,$3B,$3B,$3B,$3B,$3B,$3B,$3B,$3B,$3B,$3B,$3B
        dc.b $3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C,$1C,$1C,$1C,$1C,$1C,$1C,$1C
        dc.b $1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$5D,$5D
        dc.b $3F,$3F,$3F,$3F,$5F,$5F,$5F,$1F,$1F,$1F,$1F,$5F,$5F,$5F,$5F,$5F
        dc.b $40,$40,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        dc.b $1B,$1B,$1B,$1B,$1B,$1B,$1B,$3B,$3B,$3B,$3B,$3B,$3B,$3B,$3B,$3B
        dc.b $3C,$3C,$3C,$3C,$3C,$3C,$3C,$5C,$5C,$5C,$5C,$1C,$1C,$1C,$1C,$1C
        dc.b $1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C
        dc.b $1D,$1D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$5D,$5D,$5D,$5D,$5D,$5D,$5D
        dc.b $5E,$5E,$5E,$5E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E
        dc.b $1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$3F,$3F,$5F,$5F,$5F,$5F,$5F
        dc.b $3F,$3F,$3F,$3F,$3F,$3F,$3F,$3F,$3F,$3F,$3F,$3F,$3F,$1F,$1F,$1F
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        dc.b $1A,$1A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A
        dc.b $5B,$5B,$5B,$5B,$5B,$5B,$1B,$1B,$1B,$1B,$1B,$1B,$1B,$1B,$1B,$1B
HighBeat:
        dc.b $00,$05,$0A,$0F,$14,$19,$1E,$23,$28,$2E,$33,$38,$3D,$02,$07,$0C
        dc.b $11,$17,$1C,$21,$26,$2B,$30,$35,$3A,$00,$05,$0A,$0F,$14,$19,$1E
        dc.b $23,$28,$2E,$33,$38,$3D,$02,$07,$0C,$11,$17,$1C,$21,$26,$2B,$30
        dc.b $35,$3A,$00,$05,$0A,$0F,$14,$19,$1E,$23,$28,$2E,$33,$38,$3D,$02
        dc.b $07,$0C,$11,$17,$1C,$21,$26,$2B,$30,$35,$3A,$00,$05,$0A,$0F,$14
        dc.b $19,$1E,$23,$28,$2E,$33,$38,$3D,$02,$07,$0C,$11,$17,$1C,$21,$26
        dc.b $2B,$30,$35,$3A,$00,$05,$0A,$0F,$14,$19,$1E,$23,$28,$2E,$33,$38
        dc.b $3D,$02,$07,$0C,$11,$17,$1C,$21,$26,$2B,$30,$35,$3A,$00,$05,$0A
        dc.b $0F,$14,$19,$1E,$23,$28,$2E,$33,$38,$3D,$02,$07,$0C,$11,$17,$1C
        dc.b $21,$26,$2B,$30,$35,$3A,$00,$05,$0A,$0F,$14,$19,$1E,$23,$28,$2E
        dc.b $33,$38,$3D,$02,$07,$0C,$11,$17,$1C,$21,$26,$2B,$30,$35,$3A,$00
        dc.b $05,$0A,$0F,$14,$19,$1E,$23,$28,$2E,$33,$38,$3D,$02,$07,$0C,$11
        dc.b $17,$1C,$21,$26,$2B,$30,$35,$3A,$00,$05,$0A,$0F,$14,$19,$1E,$23
        dc.b $28,$2E,$33,$38,$3D,$02,$07,$0C,$11,$17,$1C,$21,$26,$2B,$30,$35
        dc.b $3A,$00,$05,$0A,$0F,$14,$19,$1E,$23,$28,$2E,$33,$38,$3D,$02,$07
        dc.b $0C,$11,$17,$1C,$21,$26,$2B,$30,$35,$3A,$00,$05,$0A,$0F,$14,$19
HighRem:
        dc.b $00,$06,$0C,$12,$18,$1E,$24,$2A,$30,$04,$0A,$10,$16,$1C,$22,$28
        dc.b $2E,$02,$08,$0E,$14,$1A,$20,$26,$2C,$00,$06,$0C,$12,$18,$1E,$24
        dc.b $2A,$30,$04,$0A,$10,$16,$1C,$22,$28,$2E,$02,$08,$0E,$14,$1A,$20
        dc.b $26,$2C,$00,$06,$0C,$12,$18,$1E,$24,$2A,$30,$04,$0A,$10,$16,$1C
        dc.b $22,$28,$2E,$02,$08,$0E,$14,$1A,$20,$26,$2C,$00,$06,$0C,$12,$18
        dc.b $1E,$24,$2A,$30,$04,$0A,$10,$16,$1C,$22,$28,$2E,$02,$08,$0E,$14
        dc.b $1A,$20,$26,$2C,$00,$06,$0C,$12,$18,$1E,$24,$2A,$30,$04,$0A,$10
        dc.b $16,$1C,$22,$28,$2E,$02,$08,$0E,$14,$1A,$20,$26,$2C,$00,$06,$0C
        dc.b $12,$18,$1E,$24,$2A,$30,$04,$0A,$10,$16,$1C,$22,$28,$2E,$02,$08
        dc.b $0E,$14,$1A,$20,$26,$2C,$00,$06,$0C,$12,$18,$1E,$24,$2A,$30,$04
        dc.b $0A,$10,$16,$1C,$22,$28,$2E,$02,$08,$0E,$14,$1A,$20,$26,$2C,$00
        dc.b $06,$0C,$12,$18,$1E,$24,$2A,$30,$04,$0A,$10,$16,$1C,$22,$28,$2E
        dc.b $02,$08,$0E,$14,$1A,$20,$26,$2C,$00,$06,$0C,$12,$18,$1E,$24,$2A
        dc.b $30,$04,$0A,$10,$16,$1C,$22,$28,$2E,$02,$08,$0E,$14,$1A,$20,$26
        dc.b $2C,$00,$06,$0C,$12,$18,$1E,$24,$2A,$30,$04,$0A,$10,$16,$1C,$22
        dc.b $28,$2E,$02,$08,$0E,$14,$1A,$20,$26,$2C,$00,$06,$0C,$12,$18,$1E

Act1Room1Voice2:
        dc.b $1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$5C,$5C
        dc.b $5D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D
        dc.b $3F,$3F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F
        dc.b $00,$00,$00,$00,$00,$00,$00,$20,$20,$20,$20,$20,$20,$20,$20,$20
        dc.b $40,$40,$40,$40,$00,$00,$00,$00,$20,$20,$20,$00,$00,$00,$00,$00
        dc.b $1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A
        dc.b $3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C,$3C
        dc.b $3D,$3D,$3D,$3D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D
        dc.b $1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$5D,$5D,$1D,$1D,$1D,$1D,$5D
        dc.b $5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E,$3E,$3E,$3E,$3E,$1E,$1E,$1E
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        dc.b $1A,$1A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A
        dc.b $3A,$3A,$3A,$3A,$3A,$3A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A
        dc.b $1B,$1B,$1B,$1B,$1B,$1B,$1B,$1B,$1B,$1B,$1B,$3B,$3B,$5B,$5B,$5B
        dc.b $5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$3D,$1D
        dc.b $1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E
LowBeat:
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        dc.b $00,$00,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
        dc.b $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
        dc.b $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
        dc.b $01,$01,$01,$01,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
        dc.b $02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
        dc.b $02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
        dc.b $02,$02,$02,$02,$02,$02,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03
        dc.b $03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03
        dc.b $03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03
        dc.b $03,$03,$03,$03,$03,$03,$03,$03,$04,$04,$04,$04,$04,$04,$04,$04
        dc.b $04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04
        dc.b $04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04
        dc.b $04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$05,$05,$05,$05,$05,$05
LowRem:
        dc.b $00,$01,$02,$03,$04,$05,$06,$07,$08,$09,$0A,$0B,$0C,$0D,$0E,$0F
        dc.b $10,$11,$12,$13,$14,$15,$16,$17,$18,$19,$1A,$1B,$1C,$1D,$1E,$1F
        dc.b $20,$21,$22,$23,$24,$25,$26,$27,$28,$29,$2A,$2B,$2C,$2D,$2E,$2F
        dc.b $30,$31,$00,$01,$02,$03,$04,$05,$06,$07,$08,$09,$0A,$0B,$0C,$0D
        dc.b $0E,$0F,$10,$11,$12,$13,$14,$15,$16,$17,$18,$19,$1A,$1B,$1C,$1D
        dc.b $1E,$1F,$20,$21,$22,$23,$24,$25,$26,$27,$28,$29,$2A,$2B,$2C,$2D
        dc.b $2E,$2F,$30,$31,$00,$01,$02,$03,$04,$05,$06,$07,$08,$09,$0A,$0B
        dc.b $0C,$0D,$0E,$0F,$10,$11,$12,$13,$14,$15,$16,$17,$18,$19,$1A,$1B
        dc.b $1C,$1D,$1E,$1F,$20,$21,$22,$23,$24,$25,$26,$27,$28,$29,$2A,$2B
        dc.b $2C,$2D,$2E,$2F,$30,$31,$00,$01,$02,$03,$04,$05,$06,$07,$08,$09
        dc.b $0A,$0B,$0C,$0D,$0E,$0F,$10,$11,$12,$13,$14,$15,$16,$17,$18,$19
        dc.b $1A,$1B,$1C,$1D,$1E,$1F,$20,$21,$22,$23,$24,$25,$26,$27,$28,$29
        dc.b $2A,$2B,$2C,$2D,$2E,$2F,$30,$31,$00,$01,$02,$03,$04,$05,$06,$07
        dc.b $08,$09,$0A,$0B,$0C,$0D,$0E,$0F,$10,$11,$12,$13,$14,$15,$16,$17
        dc.b $18,$19,$1A,$1B,$1C,$1D,$1E,$1F,$20,$21,$22,$23,$24,$25,$26,$27
        dc.b $28,$29,$2A,$2B,$2C,$2D,$2E,$2F,$30,$31,$00,$01,$02,$03,$04,$05

Act1Room2Voice2:
        dc.b $1E,$1E,$1E,$1E,$1E,$1E,$1E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E
        dc.b $3F,$3F,$3F,$3F,$3F,$3F,$3F,$3F,$3F,$3F,$3F,$1F,$1F,$1F,$1F,$1F
        dc.b $1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A
        dc.b $3B,$3B,$3B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B
        dc.b $3D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D
        dc.b $1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$5E,$5E,$5E,$5E,$5E,$5E,$5E
        dc.b $5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$1F,$1F,$1F
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        dc.b $1A,$1A,$3A,$3A,$3A,$3A,$3A,$3A,$1A,$1A,$1A,$1A,$3A,$3A,$3A,$3A
        dc.b $3B,$3B,$3B,$3B,$3B,$3B,$1B,$1B,$1B,$1B,$1B,$1B,$1B,$1B,$1B,$1B
        dc.b $1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$3C,$3C,$3C,$3C,$3C
        dc.b $3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$3D,$1D
        dc.b $1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C
        dc.b $1D,$1D,$1D,$1D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D
        dc.b $5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$40,$40,$20
CampaignSfx:
        ; Presence retains original bank2 + bank1 VBLANK disturbances.
        lda $DB
        beq NoPresence
        jmp PresenceReturn
NoPresence:
        lda $D5
        beq TickSfx
        lda $D6
        cmp #2
        beq DeniedSfx
        cmp #1
        bne TickSfx
        lda $F2
        cmp $BF
        bne TreeSfx
        lda $F3
        cmp $C0
        bne TreeSfx
        lda $C3
        bne ReleaseSfx
        ldx #8
        lda $D5
        cmp #10
        bcs StoneEmit
        ldx #7
StoneEmit:
        lda #4
        jmp EmitSfx
ReleaseSfx:
        ldx #7
        lda $D5
        cmp #13
        bcs StoneEmit
        ldx #8
        cmp #7
        bcs StoneEmit
        ldx #10
        bne StoneEmit
TreeSfx:
        ldx #9
        lda $D7
        bmi TreeRestore
        lda $D5
        cmp #10
        bcs TreeEmit
        ldx #7
        bne TreeEmit
TreeRestore:
        ldx #7
        lda $D5
        cmp #10
        bcs TreeEmit
        ldx #9
TreeEmit:
        lda #3
        jmp EmitSfx
DeniedSfx:
        lda $D5
        cmp #11
        bcs AudioSkip3
        jmp QuietSfx
AudioSkip3:
        ldx #12
        lda #3
        jmp EmitSfx
TickSfx:
        lda $C3
        bne NoHoldSfx
        lda $BC
        cmp $BF
        bne NoHoldSfx
        lda $BD
        cmp $C0
        bne NoHoldSfx
        ldx #7
        lda $F0
        and #$10
        beq HoldLow
        lda #2
        beq AudioSkip4
        jmp EmitSfx
AudioSkip4:
HoldLow:
        lda #1
        beq AudioSkip5
        jmp EmitSfx
AudioSkip5:
NoHoldSfx:
        lda $C7
        cmp #39
        bcs AudioSkip6
        jmp QuietSfx
AudioSkip6:
        ldx $D4
        cpx #4
        beq BlockSfx
        cpx #1
        beq RegrowSfx
        cpx #3
        beq FlySfx
        cpx #6
        beq AudioSkip7
        jmp QuietSfx
AudioSkip7:
FlySfx:
        ldx #7
        lda $C3
        beq FlyLow
        ldx #10
FlyLow:
        lda #1
        beq AudioSkip8
        jmp EmitSfx
AudioSkip8:
BlockSfx:
        ldx #12
        lda $C7
        cmp #44
        bcs BlockEmit
        ldx #7
BlockEmit:
        lda #2
        beq AudioSkip9
        jmp EmitSfx
AudioSkip9:
RegrowSfx:
        ldx #7
        lda $C7
        cmp #46
        bcs RegrowEmit
        ldx #1
        cmp #43
        bcs RegrowEmit
        ldx #9
RegrowEmit:
        lda #2
        beq AudioSkip10
        jmp EmitSfx
AudioSkip10:
WinSfx:
        lda $C9
        cmp #48
        bcs AudioSkip11
        jmp QuietSfx
AudioSkip11:
        ldx #10
        cmp #62
        bcs WinEmit
        ldx #7
WinEmit:
        lda #2
        beq AudioSkip12
        jmp EmitSfx
AudioSkip12:
FreeSfx:
        lda $D5
        beq FreeDirection
        ldx #8
        lda #2
        beq AudioSkip13
        jmp EmitSfx
AudioSkip13:
FreeDirection:
        ldx $CE
        cpx #4
        bcc AudioSkip14
        jmp QuietSfx
AudioSkip14:
        cpx #1
        bne AudioSkip15
        jmp QuietSfx
AudioSkip15:
        lda FreeNotes,x
        tax
        lda #2
EmitSfx:
        sta AUDV1
        lda NoteControl,x
        sta AUDC1
        lda NoteDivisor,x
        sta AUDF1
PresenceReturn:
        jmp $FF96
FreeNotes:
        dc.b 10,7,9,13
        ds $FB00-*, $EA
Act1Room3Voice2:
        dc.b $20,$20,$20,$20,$20,$20,$20,$20,$20,$20,$20,$20,$20,$20,$20,$20
        dc.b $3A,$5A,$5A,$5A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A
        dc.b $1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$3C,$3C,$3C,$3C,$3C,$3C,$3C
        dc.b $3D,$3D,$3D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$1D,$1D,$1D
        dc.b $1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D
        dc.b $1E,$1E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E
        dc.b $20,$20,$20,$20,$20,$20,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        dc.b $1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$3A,$3A,$3A,$3A,$3A
        dc.b $5C,$5C,$5C,$5C,$5C,$1C,$1C,$1C,$1C,$3C,$3C,$3C,$3C,$3C,$3C,$1C
        dc.b $1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D
        dc.b $1F,$1F,$1F,$1F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F
        dc.b $40,$40,$40,$40,$40,$40,$40,$40,$00,$00,$00,$00,$00,$00,$00,$00
        dc.b $1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E
        dc.b $5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$5F,$3F,$3F,$3F
        dc.b $3A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A,$1A
        dc.b $1B,$1B,$1B,$1B,$1B,$1B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$3B
BassNotes:
        dc.b $05,$05,$00,$02,$00,$00,$04,$00,$03,$03,$00,$00,$04,$04,$01,$04
        dc.b $05,$05,$05,$00,$00,$00,$00,$04,$03,$03,$03,$00,$04,$04,$04,$04
        dc.b $05,$05,$02,$05,$00,$00,$04,$00,$03,$03,$00,$03,$04,$04,$01,$04
        dc.b $05,$05,$00,$05,$00,$00,$00,$00,$03,$03,$00,$00,$04,$04,$04,$04
BassVolume:
        dc.b $03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02
        dc.b $03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02
        dc.b $03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02
        dc.b $03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02,$03,$02,$02,$02
NoteControl:
        dc.b $01,$0C,$01,$01,$01,$06,$0C,$0C,$0C,$01,$0C,$0C,$0C,$0C,$04
NoteDivisor:
        dc.b $17,$1A,$12,$11,$0F,$06,$1F,$1D,$17,$08,$13,$11,$0F,$0E,$13
        ds $FE00-*, $EA
Act1Room4Voice2:
        dc.b $5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$5B,$1B,$1B,$1B
        dc.b $1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C
        dc.b $1E,$1E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E,$3E
        dc.b $3F,$3F,$3F,$5F,$5F,$5F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$20,$20,$20,$20,$20
        dc.b $3A,$3A,$3A,$3A,$3A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$5A,$1A
        dc.b $1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C
        dc.b $1D,$1D,$1D,$1D,$3D,$3D,$3D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D,$5D
        dc.b $3D,$3D,$1D,$1D,$1D,$1D,$3D,$3D,$1D,$1D,$1D,$1D,$1D,$1D,$1D,$1D
        dc.b $1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$1E,$5E,$5E,$5E
        dc.b $5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E,$5E
        dc.b $5F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F,$1F
        dc.b $00,$00,$00,$00,$00,$00,$40,$40,$40,$00,$00,$00,$00,$20,$20,$20
        dc.b $3A,$3A,$3A,$3A,$3A,$3A,$3A,$3A,$3A,$3A,$1A,$1A,$1A,$1A,$1A,$1A
        dc.b $1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$1C,$5C
        dc.b $5D,$5D,$5D
; TIA runtime: this is banked code at $FF00, not inert lookup data.
; The shared $FF90 stub switches F6 bank on call and switches back on return.
        ORG $FEF3
        jmp TonalEngine
        ORG $FF00
BankScorePlay:
        lda M_mode
        beq BankTitle
        lda M_room
        jmp BankModFive
BankTitle:
        lda #0
BankModFive:
        cmp #5
        bcc BankSlot
        sec
        sbc #5
        bcs BankModFive
BankSlot:
        tax
        lda TrackHigh,x
        sta M_workY
        lda #0
        sta M_workX
        ldy M_soundStep
        lda (M_workX),y
        tax
        and #$1F
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        txa
        lsr
        lsr
        lsr
        lsr
        lsr
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        inc M_workY
        lda (M_workX),y
        tax
        and #$0F
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        txa
        lsr
        lsr
        lsr
        lsr
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        inc M_workY
        lda (M_workX),y
        tax
        and #$1F
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        txa
        lsr
        lsr
        lsr
        lsr
        lsr
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        jmp CampaignBackground
        nop
        nop
        nop
BackgroundDone:
        lda M_mode
        beq BankWarning
        lda M_presence
        beq BankScoreDone
        cmp #2
        bne BankWarning
        lda M_soundStep
        and #$0F
        cmp #4
        bcs BankQuiet
        lda #$08
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda #$1D
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda #3
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        rts
BankQuiet:
        lda #0
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        rts
BankWarning:
        lda M_soundStep
        cmp #24
        bcs BankScoreDone
        lda #8
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda #2
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
BankScoreDone:
        rts
TrackHigh:
        dc.b $F0,$F3,$F6,$F9,$FC

        ; Shared F6 crossbank execution layout; source bank3 at same PC.
        ORG $FF90
F6BankCall:
        lda $FFF6,x
        jsr BankScorePlay
        lda $FFF9
F6BankReturn:
        rts
        ; If reset happens while a score bank is selected, boot game bank3.
        ORG $FF9A
F6BankReset:
        lda $FFF9
        jmp $F000
        ; Campaign-only stable dark forest. Title retains original volume coupling.
        ORG $FFA0
CampaignBackground:
        ldy M_mode
        beq OriginalBackground
        lda #$B6
        sta $08
        lda #0
OriginalBackground:
        and #$06
        ora #$A0
        sta COLUBK
        jmp BackgroundDone
        ORG $FFB3
BankPhase:
        lda $BA
        cmp #3
        bne V6PhaseDone
        inc $C5
        lda $C3
        beq V6PhaseFour
        lda #6
        bne V6PhaseCheck
V6PhaseFour:
        lda #4
V6PhaseCheck:
        cmp $C5
        bcc V6PhaseFlip
        bne V6PhaseDone
V6PhaseFlip:
        lda #0
        sta $C5
        lda $C4
        eor #1
        sta $C4
V6PhaseDone:
        jmp $FF96
        ORG $FFFC
        dc.w F6BankReset
        dc.w F6BankReset
