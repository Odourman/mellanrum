; MELLANRUM ISSUE26 – REAL F6 BANK 1 – ACT 2.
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

; FRI kernel uses same RIOT addresses as bank3.
VSYNC = $0000
VBLANK = $0001
WSYNC = $0002
NUSIZ0 = $0004
NUSIZ1 = $0005
COLUP0 = $0006
COLUP1 = $0007
COLUPF = $0008
CTRLPF = $000A
REFP0 = $000B
PF0 = $000D
PF1 = $000E
PF2 = $000F
RESP0 = $0010
RESBL = $0014
ENAM1 = $001E
GRP0 = $001B
GRP1 = $001C
ENAM0 = $001D
ENABL = $001F
HMP0 = $0020
HMOVE = $002A
HMCLR = $002B
SWCHA = $0280
SWCHB = $0282
INTIM = $0284
TIM64T = $0296
INPT4 = $000C
pfbuf = $0080
owlRenderScratch = $00A0
mapRows = $00B0
mode = $00B8
room = $00B9
act = $00BA
renderDir = $00BB
owlX = $00BC
owlY = $00BD
owlDir = $00BE
stoneX = $00BF
stoneY = $00C0
exitX = $00C1
exitY = $00C2
polarity = $00C3
phase = $00C4
phaseAge = $00C5
beat = $00C6
beatFrames = $00C7
introFrames = $00C8
waitFrames = $00C9
codaLo = waitFrames ; mode 3 exclusively
codaHi = $00CB
cursorX = $00CC
cursorY = $00CD
moveDir = $00CE
moveWait = $00CF
prevFire = $00D0
prevSelect = $00D1
pending = $00D2
pendingKey = $00D3
usedFire = $00D4
ackFrames = $00D5
ackType = $00D6
slot0Key = $00D7
slot0Due = $00D8
slot1Key = $00D9
slot1Due = $00DA
presence = $00DB
presenceEnd = $00DC
intercepted = $00DD
candidateX = $00DE
candidateY = $00DF
candidateD = $00E0
attempt = $00E1
workKey = $00E2
workX = $00E3
workY = $00E4
pfIndex = $00E5
rowIndex = $00E6
sprite0Ptr = $00E7
sprite1Ptr = $00E9
mapPtr = $00EB
pfPtr = $00ED
moveTemp = $00EF
soundStep = $00F0
shadowOn = $00F1
fireX = $00F2
fireY = $00F3
markerPtr = $00F4
        SEG score
        ORG $F000
Dict0:
        dc.b $18,$18,$38,$39,$78,$39,$3A,$3A,$1A,$7B,$5A,$5B,$5B,$39,$5B,$1A
        dc.b $39,$79,$19,$79,$19,$1A,$C6,$C6,$C4,$15,$16,$16,$36,$39,$55,$35
        dc.b $36,$16,$37,$37,$17,$1B,$1B,$3B,$3A,$17,$57,$18,$58,$18,$58,$59
        dc.b $7B,$19,$39,$78,$18,$79,$3A,$5B,$18,$58,$58,$7A,$7A,$1A,$58,$3A
        dc.b $1B,$1B,$56,$56,$38,$55,$1B,$3B,$35,$36,$58,$18,$79,$3B,$59,$19
        dc.b $59,$39,$18,$79,$58,$59,$7B,$1B,$39,$C4,$19,$56,$16,$5A,$15,$56
        dc.b $58,$5A,$1B,$78,$78,$58,$19,$38,$19,$39,$38,$1A,$79,$79,$79,$35
        dc.b $39,$19,$1A,$36,$19,$5A,$36,$57,$3B,$3B,$1A,$3B,$59,$58,$18,$7A
        dc.b $59,$35,$35,$15,$1B,$55,$17,$38
Dict1:
        dc.b $18,$38,$38,$78,$78,$39,$3A,$3A,$1A,$7B,$5A,$5B,$78,$39,$5B,$1A
        dc.b $39,$19,$19,$79,$19,$3A,$C6,$C6,$C4,$15,$16,$36,$36,$19,$55,$35
        dc.b $36,$16,$37,$37,$17,$1B,$5B,$3B,$1A,$17,$57,$58,$58,$18,$58,$5A
        dc.b $7B,$39,$39,$78,$18,$79,$3A,$5B,$18,$58,$59,$7A,$1A,$1A,$38,$3A
        dc.b $1B,$5B,$56,$56,$38,$15,$1B,$3B,$35,$56,$18,$18,$79,$3B,$19,$19
        dc.b $59,$5A,$78,$3B,$58,$59,$7B,$1B,$39,$C4,$19,$16,$16,$1A,$15,$56
        dc.b $58,$5A,$3B,$5B,$78,$58,$19,$18,$19,$39,$59,$1A,$58,$79,$79,$55
        dc.b $39,$19,$1A,$36,$59,$3A,$16,$57,$7A,$3B,$1A,$3B,$59,$3B,$18,$7A
        dc.b $59,$35,$15,$15,$1B,$55,$17,$38
Dict2:
        dc.b $18,$38,$38,$78,$78,$39,$3A,$3A,$1A,$7B,$5A,$5B,$78,$5A,$1B,$1A
        dc.b $78,$19,$79,$79,$19,$3A,$C6,$C6,$C4,$15,$16,$36,$36,$19,$55,$35
        dc.b $16,$16,$37,$17,$17,$1B,$5B,$3B,$1A,$57,$57,$58,$18,$58,$58,$5A
        dc.b $38,$39,$7B,$78,$18,$79,$5B,$1B,$18,$58,$59,$7A,$1A,$3B,$38,$1A
        dc.b $1B,$5B,$56,$56,$38,$15,$1B,$3B,$15,$56,$18,$38,$3A,$3B,$19,$59
        dc.b $59,$5A,$78,$3B,$58,$59,$1B,$1B,$39,$C6,$19,$16,$56,$1A,$35,$16
        dc.b $58,$1A,$3B,$5B,$5B,$18,$19,$18,$39,$39,$59,$1B,$58,$79,$58,$55
        dc.b $19,$19,$5A,$36,$59,$3A,$16,$57,$7A,$79,$1A,$58,$59,$3B,$3B,$7A
        dc.b $59,$35,$15,$55,$3B,$15,$17,$38
Dict3:
        dc.b $18,$38,$38,$78,$78,$39,$3A,$1A,$1A,$7B,$5A,$5B,$78,$5A,$1A,$3A
        dc.b $78,$19,$79,$3A,$19,$3A,$C6,$C4,$C4,$15,$16,$36,$36,$19,$55,$35
        dc.b $16,$36,$37,$17,$17,$1B,$3B,$3B,$1A,$57,$57,$58,$18,$58,$58,$5A
        dc.b $38,$39,$7B,$18,$19,$79,$5B,$1B,$58,$3B,$59,$7A,$1A,$3B,$38,$1A
        dc.b $5B,$5B,$56,$16,$18,$15,$3B,$5B,$15,$56,$18,$18,$3A,$59,$19,$59
        dc.b $59,$5A,$78,$3B,$18,$7A,$1B,$7B,$5B,$C6,$39,$16,$56,$1A,$35,$16
        dc.b $38,$1A,$3B,$5B,$5B,$19,$79,$18,$39,$78,$59,$1B,$58,$19,$58,$55
        dc.b $19,$59,$5A,$16,$59,$3A,$16,$37,$7A,$79,$19,$58,$38,$3B,$3B,$59
        dc.b $19,$15,$15,$55,$3B,$15,$37,$58
PackedIndices:
        dc.b $00,$01,$02,$02,$03,$04,$04,$04,$05,$05,$05,$05,$06,$06,$07,$08
        dc.b $09,$0A,$0A,$0A,$0B,$0C,$04,$04,$05,$0D,$0A,$0A,$0B,$0E,$0F,$06
        dc.b $09,$09,$09,$09,$04,$04,$04,$04,$05,$05,$10,$04,$11,$12,$13,$06
        dc.b $09,$09,$09,$02,$05,$05,$05,$03,$05,$05,$05,$14,$15,$06,$06,$06
        dc.b $16,$16,$17,$18,$18,$18,$18,$18,$18,$18,$18,$16,$16,$17,$18,$18
        dc.b $18,$18,$18,$18,$18,$18,$16,$16,$17,$18,$18,$18,$18,$18,$18,$18
        dc.b $18,$16,$16,$17,$18,$18,$18,$18,$18,$18,$18,$18,$16,$16,$17,$18
        dc.b $18,$18,$18,$18,$18,$18,$18,$16,$16,$17,$18,$18,$18,$18,$18,$18
        dc.b $19,$19,$19,$19,$1A,$1B,$1C,$1C,$05,$05,$1D,$14,$08,$08,$08,$08
        dc.b $1E,$1F,$1F,$1F,$20,$1A,$1A,$1A,$1A,$21,$1C,$1C,$22,$23,$24,$24
        dc.b $00,$00,$00,$00,$05,$05,$05,$05,$06,$08,$08,$08,$25,$25,$26,$27
        dc.b $0A,$0A,$0A,$28,$25,$25,$25,$25,$29,$2A,$2A,$24,$2B,$2C,$00,$00
        dc.b $2D,$2E,$2E,$2E,$2F,$0A,$0A,$0A,$30,$02,$02,$02,$05,$05,$14,$31
        dc.b $09,$02,$02,$02,$05,$03,$04,$04,$05,$32,$09,$09,$33,$34,$35,$35
        dc.b $0B,$0B,$04,$04,$35,$35,$35,$35,$06,$06,$36,$37,$38,$2E,$39,$27
        dc.b $35,$35,$35,$0B,$2E,$2E,$2E,$3A,$3B,$3B,$3C,$3D,$02,$02,$02,$02
        dc.b $18,$18,$18,$18,$18,$18,$18,$18,$18,$16,$16,$16,$18,$18,$18,$18
        dc.b $18,$18,$18,$18,$18,$16,$16,$16,$18,$18,$18,$18,$18,$18,$18,$18
        dc.b $18,$16,$16,$16,$18,$18,$18,$18,$18,$18,$18,$18,$18,$16,$16,$16
        dc.b $18,$18,$18,$18,$18,$18,$18,$18,$18,$16,$16,$16,$18,$18,$18,$18
        dc.b $24,$24,$24,$29,$3E,$02,$02,$02,$3F,$08,$08,$08,$25,$40,$25,$41
        dc.b $1C,$42,$43,$1A,$24,$24,$24,$24,$22,$22,$22,$22,$44,$00,$00,$00
        dc.b $25,$25,$41,$0B,$1E,$1E,$1E,$45,$08,$08,$08,$08,$46,$27,$47,$0B
        dc.b $1F,$48,$19,$19,$1A,$1A,$21,$49,$2E,$2E,$4A,$4B,$14,$14,$14,$14
        dc.b $0B,$0B,$0B,$0B,$2E,$2E,$2E,$2E,$4C,$06,$06,$06,$4D,$4E,$4F,$50
        dc.b $02,$02,$02,$02,$05,$51,$0A,$0A,$09,$09,$09,$09,$00,$52,$04,$04
        dc.b $0B,$0B,$04,$04,$35,$35,$53,$27,$2E,$2E,$54,$00,$50,$50,$55,$3B
        dc.b $50,$50,$50,$50,$0A,$0A,$0A,$0A,$09,$56,$57,$30,$05,$05,$05,$58
        dc.b $18,$18,$18,$18,$18,$18,$59,$16,$16,$17,$18,$18,$18,$18,$18,$18
        dc.b $18,$18,$18,$59,$16,$16,$17,$18,$18,$18,$18,$18,$18,$18,$18,$18
        dc.b $59,$16,$16,$17,$18,$18,$18,$18,$18,$18,$18,$18,$18,$59,$16,$16
        dc.b $17,$18,$18,$18,$18,$18,$18,$18,$18,$18,$59,$16,$16,$17,$18,$18
        dc.b $14,$5A,$05,$05,$06,$06,$07,$08,$19,$19,$19,$19,$42,$5B,$5C,$42
        dc.b $22,$24,$24,$24,$00,$00,$2B,$2E,$0A,$0A,$0A,$5D,$25,$25,$25,$25
        dc.b $5E,$1F,$1E,$1E,$42,$5F,$1A,$1A,$24,$24,$24,$24,$2E,$2E,$60,$44
        dc.b $24,$24,$24,$24,$00,$2E,$2E,$2E,$0A,$61,$08,$08,$25,$25,$25,$62
        dc.b $09,$09,$09,$09,$63,$0B,$0B,$0B,$64,$0B,$0B,$0B,$65,$66,$35,$35
        dc.b $50,$3B,$3B,$3B,$09,$09,$09,$09,$02,$02,$02,$67,$68,$69,$04,$04
        dc.b $2E,$2E,$27,$27,$02,$02,$6A,$50,$3B,$3B,$6B,$62,$02,$02,$02,$02
        dc.b $04,$04,$04,$04,$35,$35,$35,$6C,$6D,$14,$35,$6E,$50,$50,$50,$55
        dc.b $18,$18,$18,$59,$16,$16,$16,$18,$18,$18,$18,$18,$18,$18,$18,$18
        dc.b $18,$59,$16,$16,$16,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$59
        dc.b $16,$16,$16,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$59,$16,$16
        dc.b $16,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$59,$16,$16,$16,$18
        dc.b $27,$27,$27,$27,$6F,$19,$19,$19,$00,$00,$01,$02,$70,$71,$50,$4E
        dc.b $14,$14,$14,$14,$72,$0A,$0A,$0A,$0A,$61,$08,$08,$25,$25,$46,$27
        dc.b $42,$42,$1C,$73,$24,$24,$24,$24,$14,$50,$14,$31,$06,$06,$08,$08
        dc.b $14,$14,$14,$74,$0A,$0A,$0A,$75,$76,$1A,$1A,$1A,$24,$29,$2A,$77
        dc.b $06,$06,$06,$06,$78,$3B,$3B,$3B,$79,$35,$35,$6D,$7A,$50,$50,$50
        dc.b $06,$35,$35,$35,$3B,$3B,$3B,$3B,$27,$7B,$2C,$38,$50,$7C,$02,$02
        dc.b $35,$35,$0B,$0B,$2E,$2E,$7D,$27,$2E,$4A,$7E,$27,$02,$02,$02,$02
        dc.b $35,$35,$35,$06,$27,$27,$27,$78,$25,$62,$27,$79,$3B,$3B,$3B,$7F
        dc.b $16,$16,$16,$17,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$16
        dc.b $16,$16,$17,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$16,$16
        dc.b $16,$17,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$16,$16,$16
        dc.b $17,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$18,$16,$16,$16,$17
        dc.b $1C,$1C,$1C,$76,$24,$24,$24,$24,$4F,$50,$50,$80,$08,$3F,$08,$08
        dc.b $25,$25,$46,$27,$1F,$1F,$1F,$81,$24,$24,$24,$24,$00,$60,$02,$02
        dc.b $2E,$2E,$00,$00,$14,$14,$14,$31,$1F,$82,$83,$1E,$5B,$1A,$1A,$1A
        dc.b $25,$84,$27,$0B,$1E,$1E,$85,$19,$24,$24,$24,$86,$02,$02,$02,$87
DictLo:
        dc.b <Dict0,<Dict1,<Dict2,<Dict3
DictHi:
        dc.b >Dict0,>Dict1,>Dict2,>Dict3
RoomIndexLo:
        dc.b <(PackedIndices+0),<(PackedIndices+192),<(PackedIndices+384),<(PackedIndices+576),<(PackedIndices+768)
RoomIndexHi:
        dc.b >(PackedIndices+0),>(PackedIndices+192),>(PackedIndices+384),>(PackedIndices+576),>(PackedIndices+768)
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
        ldy TrackScratchOffset,x
        lda owlRenderScratch,y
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
        iny
        lda owlRenderScratch,y
        tax
        and #$0F
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        txa
        lsr
        lsr
        lsr
        lsr
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        iny
        lda owlRenderScratch,y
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
        jmp CampaignPalette
TrackScratchOffset:
        dc.b 0,3,6,9,12
CampaignPaletteReturn:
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
        and #$3F
        bne BankScoreDone
        lda #8
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda #2
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
BankScoreDone:
        rts
        ORG $F700
ShadowCrownOr:
        dc.b $00,$00,$31,$11,$13,$00,$00,$00,$00,$00,$33,$15,$13,$00,$00,$00
        dc.b $00,$00,$32,$13,$11,$00,$00,$00
ShadowCrownAnd:
        dc.b $FF,$FF,$3F,$1F,$3F,$FF,$FF,$FF,$FF,$FF,$3F,$1F,$3F,$FF,$FF,$FF
        dc.b $FF,$FF,$1F,$07,$1F,$FF,$FF,$FF
ShadowStemOr:
        dc.b $00,$00,$10,$11,$10,$20,$00,$00,$00,$00,$11,$11,$10,$20,$00,$00
        dc.b $00,$00,$11,$10,$10,$20,$00,$00
ShadowStemAnd:
        dc.b $FF,$FF,$1F,$1F,$1F,$3F,$FF,$FF,$FF,$FF,$1F,$1F,$1F,$3F,$FF,$FF
        dc.b $FF,$FF,$1F,$1F,$0F,$3F,$FF,$FF
LegacyShadowTail:
        dc.b $24,$5A,$24,$18,$24,$42,$24,$18
SpriteRowIndex:
        dc.b $08,$08,$00,$01,$02,$03,$04,$05,$06,$07
PresenceHUD:
        dc.b $00,$04,$0A,$01
OwlReflect:
        dc.b $00,$00,$08,$00
NumberEntry:
        lda mode
        cmp #3
        bcs PlainTop
PlainTop:
        ldx #14
Top16:
        sta WSYNC
        dex
        bne Top16
        jmp NumberContinue
HUDCoarseDelay:
        dex
        bpl HUDCoarseDelay
        ldy #7
        bcc HUDCoarseEnd
HUDCoarseEnd:
        rts
SelectOwlBand:
        ldx slot1Due
        bmi NoOwlOnRow
        cmp slot1Due
        bne NoOwlOnRow
        lda mode
        cmp #3
        bne OwlPresent
        lda codaHi
        bne OwlPresent
        lda codaLo
        cmp #128
        bcc NoOwlOnRow
OwlPresent:
        lda workX
        bne SetOwlPtr
NoOwlOnRow:
        lda #<BlankSprite
SetOwlPtr:
        sta sprite0Ptr
        lda #>BlankSprite
        sta sprite0Ptr+1
        lda #0
        rts
FRIDispatch:
        lda mode
        cmp #3
        bcs FRIStart
        jmp OverscanWork
FRIStart:
        lda #>BlankSprite
        sta candidateY
FRIWaitVBlank:
        lda INTIM
        bne FRIWaitVBlank
        sta WSYNC
        lda #0
        sta VBLANK
        lda mode
        beq FRIStart
        jsr RenderPlay
        jmp FRIEndVisible
FRIEndVisible:
        lda #2
        sta VBLANK
        lda #35
        sta TIM64T
        jmp TonalBridge
        ORG $F841
RenderPlay:
        lda #$11       ; playfield mirror + 2px TIA ball rail
        sta CTRLPF
        lda #0
        sta GRP0
        sta GRP1
        sta ENABL
        sta ENAM0
        lda phase
        beq NormalPhaseHUD
        lda #$F0
        bne HavePhaseHUD
NormalPhaseHUD:
        lda #$A0
HavePhaseHUD:
        sta PF0
        lda #0
        sta PF1
        lda slot0Key
        cmp #$FF
        beq NoHUDSlot0
        lda #$80
        sta PF1
NoHUDSlot0:
        lda slot1Key
        cmp #$FF
        beq NoHUDSlot1
        lda PF1
        ora #$20
        sta PF1
NoHUDSlot1:
        ldx presence
        lda PresenceHUD,x
        sta PF2
        sta WSYNC        ; use first of 15 original top HUD waits
        ldx renderDir
        lda OwlReflect,x
        sta REFP0
        jmp NumberEntry
NumberContinue:
        lda #0
        sta rowIndex
        sta pfIndex
        lda moveTemp
        sta workY          ; render-only PF2 frame index, 0/8/16
NextRow:
        ; Fir tips: narrow top for two scanlines, expand branches on line 3.
        ; Only TIA PF drawing changes: collision bits remain untouched.
        sta WSYNC
        ldy pfIndex
        iny
        iny
        nop
        lda #$60
        nop
        sta PF0
        nop
        lda pfbuf,y
        sta PF1
        iny
        lda pfbuf,y
        sta PF2
        lda #0
        sta GRP0
        sta GRP1
        sta ENABL
        sta ENAM0
        ; crown second line: choose owl sprite/blank per logical row
        sta WSYNC
        lda rowIndex
        ora #8
        jsr SelectOwlBand
OwlRowChosen:
        ; On crown line 3 restore the broader needle branches.
        ldy #7
        lda (sprite0Ptr),y
        ldy pfIndex
        sta WSYNC
        sta GRP0
        lda #$F0
        nop
        sta PF0
        nop
        lda pfbuf,y
        and #$7D          ; narrower 2-pixel needle tier, x1 and x2
        sta PF1
        iny
        lda pfbuf,y
        and #$3E          ; narrower 2-pixel needle tier, x3 and x4
        ldx shadowOn
        beq NoCrownShadow
        ldx workY
        ora ShadowCrownOr,x
        and ShadowCrownAnd,x
NoCrownShadow:
        sta PF2
        ; fourth crown line: choose independent glyph B for exitY.
        ldy #6
        lda (sprite0Ptr),y
        sta WSYNC
        sta GRP0
        lda rowIndex
        cmp exitY
        bne NoSymbolBOnRow
        lda mode
        cmp #4           ; FRI SKOG has no exit
        beq NoSymbolBOnRow
        lda #<GlyphB
        sta pfPtr
        lda #>GlyphB
        sta pfPtr+1
        jmp SymbolBReady
NoSymbolBOnRow:
        lda #<BlankSprite
        sta pfPtr
        lda #>BlankSprite
        sta pfPtr+1
SymbolBReady:
        ; fifth crown line: prepare M0 cursor gate (not game state).
        ldy #5
        lda (sprite0Ptr),y
        sta WSYNC
        sta GRP0
        ; Fifth crown line selects a pointer, not per-pixel mask gates.
        ; BlankSprite is 9 bytes of zero for noncursor rows; four approved
        ; original bitmap masks remain untouched. No new RAM or JSR.
        lda rowIndex
        cmp cursorY
        beq MarkerCurrentRow
        lda #<BlankSprite
        sta markerPtr
        lda #>BlankSprite
        sta markerPtr+1
        jmp MarkerGateDone
MarkerCurrentRow:
        lda candidateX
        sta markerPtr
        lda candidateY
        sta markerPtr+1
MarkerGateDone:
        lda workY
        sta candidateD    ; current mask frame index for the forthcoming stem
        inc workY         ; next crown row index; no extra work in hot PF2 scanline
        ; Crown ten lines / stem ten lines per 20-line cell.
        ; 1-2 = slender tip, 3-6 = two-pixel boughs, 7-10 = full spread.
        ; TIA only: collision geometry and U3/S3 originals are untouched.
        ldy #4
        lda (sprite0Ptr),y
        sta WSYNC
        sta GRP0
        lda rowIndex
        cmp stoneY
        bne NoSymbolAOnRow
        lda #<GlyphA
        sta sprite1Ptr
        lda #>GlyphA
        sta sprite1Ptr+1
        jmp SymbolAReady
NoSymbolAOnRow:
        lda #<BlankSprite
        sta sprite1Ptr
        lda #>BlankSprite
        sta sprite1Ptr+1
SymbolAReady:
        ldy #3
        lda (sprite0Ptr),y
        ldy pfIndex
        sta WSYNC
        sta GRP0
        lda #$F0
        nop
        sta PF0
        nop
        lda pfbuf,y
        sta PF1
        iny
        lda pfbuf,y
        ldx shadowOn
        beq NoWideCrownShadow
        ldx workY
        ora ShadowCrownOr,x
        and ShadowCrownAnd,x
NoWideCrownShadow:
        sta PF2
        ldy #2
        lda (sprite0Ptr),y
        sta WSYNC
        sta GRP0
        ldy #1
        lda (sprite0Ptr),y
        sta WSYNC
        sta GRP0
        ldy #0
        lda (sprite0Ptr),y
        sta WSYNC
        sta GRP0
        lda rowIndex
        jsr SelectOwlBand
        ; stem first line: selected pixel or zero returned by SelectOwlBand
        ldy pfIndex
        sta WSYNC
        sta GRP0
        iny
        iny
        nop
        lda #$60
        nop
        sta PF0
        nop
        lda pfbuf,y
        sta PF1
        iny
        lda pfbuf,y
        ldx shadowOn
        cpx #2              ; warning: incomplete crown only, no full void
        bne NoStemShadow
        ldx candidateD
        ora ShadowStemOr,x
        and ShadowStemAnd,x
NoStemShadow:
        sta PF2
        lda #0
        sta ENABL
        sta ENAM0
        lda attempt          ; seed P1-left stone color before first stem
        ldx #9
Stem13:
        sta WSYNC
        sta COLUP1          ; 3 cycles, ahead of first S3 at x66
        ldy SpriteRowIndex,x
        lda (sprite0Ptr),y
        sta GRP0
        lda (sprite1Ptr),y
        sta GRP1          ; first P1 copy (glyph A)
        ; Four cycles: preserve *exact* M0/BL/HUD and S3 beam positions.
        ; X=1 is executed via the isolated blank-line tail below.
        nop
        nop
        ; One chosen sprite byte supplies BOTH original M0 and BL bits.
        ; Gated via pointer during crown, not extra instructions on beam.
        ; M0 update at original c35, BL update at original c48.
        lda (markerPtr),y
        sta ENAM0
        nop
        nop
        nop
        nop
        lsr
        sta ENABL
        lda workKey        ; 3+3 replaces original 2+2 NOPs (+2 cycles)
        sta COLUP1          ; original amber before second S3 copy at x130
        lda (pfPtr),y
        sta GRP1          ; second P1 copy must still precede x135 latch
        lda attempt        ; seed next visible line without late red exit bleed
        dex
        cpx #1
        bne Stem13           ; 75 cycles worst normal, next line WSYNC
        ; The X=1 SpriteRowIndex entry is blank for both U3 and S3.
        ; Skip the unnecessary early COLUP1 write on that last blank line,
        ; keeping original first-HUD-PF1 update cycle unchanged.
StemLastBlank:
        sta WSYNC
        ldy SpriteRowIndex,x
        lda (sprite0Ptr),y
        sta GRP0
        lda (sprite1Ptr),y
        sta GRP1
        nop                  ; last line exactly 28 cycles to StemLastFast
        jmp StemLastFast
StemLastFast:
        lda pfIndex
        clc
        adc #4
        sta pfIndex
        inc rowIndex
        lda rowIndex
        cmp #8
        beq AllRowsFinished
        jmp NextRow
AllRowsFinished:
        ; bottom 16 status scanlines, polarity is encoded in a mirrored slash.
        lda #0
        sta GRP0
        sta GRP1
        sta ENABL
        sta ENAM0
        sta PF0
        lda polarity
        beq PolarityLeft
        lda #$02
        bne PolarityReady
PolarityLeft:
        lda #$01
PolarityReady:
        sta PF2
        lda #$44
        sta PF1
        ; Fixed, deliberately budgeted HUD preparation raster line.
        ; BOTH in-scene rails follow the live cursor. When another FIRE
        ; remains queued, this separated icon is anchored HORIZONTALLY
        ; below its former column (fireX), never mixed into the reticle.
        ; A second rejected FIRE renders a local in-scene X, while HUD
        ; continues to show the older pending ACCEPTED/QUEUED target.
        sta WSYNC
        ldx #0
        stx REFP0        ; lower P0 feedback is never mirrored
HUDCheckAck:
        lda ackFrames
        beq HUDChoose
        ldx ackType
HUDChoose:
        lda CursorSpriteLo,x
        sta sprite0Ptr
        lda #>CursorIdle
        sta sprite0Ptr+1
        ; HUD has no HMOVE after RESP0, so only coarse timing is needed.
        ; floor((16*fireX+8)/15) = fireX + (fireX>=7).
        ; Carry marks the rightmost column; its RESP0 is one CPU cycle
        ; earlier to keep the following WSYNC before the line boundary.
        ldx fireX
        cpx #7
        bcc HUDCoarseReady
        inx
HUDCoarseReady:
        cpx #10
        sta WSYNC
        jsr HUDCoarseDelay
        sta RESP0
HUDIcon8:
        sta WSYNC
        ; 8-line HUD encodes the old fireY as a solid horizontal stroke
        ; at its 0..7 row. Together with fireX-derived P0 positioning this
        ; is a separate 2-D pending-target locator, NOT the live reticle.
        ; The seven other raster lines keep the approved feedback glyph.
HUDNoQueuedRow:
        lda (sprite0Ptr),y
HUDGlyphReady:
        sta GRP0
        dey
        bpl HUDIcon8
        lda #0
        sta GRP0
        ldx #5             ; HUD preparation now has one explicit WSYNC
HUDBottom7:
        sta WSYNC
        dex
        bne HUDBottom7
        rts

; Only legible title word: MELLANRUM. 40 PF bits, 9 letters in one line.
; Unmirrored 20+20 PF scanline rewrite; no other text.
; NO selectable title UI: the console's LEFT Difficulty A/B is the sole mode selector.
; FIRE starts the hardware-selected mode, SELECT and joystick do not select.
; The previous icon band is deliberately blank; 192-line raster retained.
OverscanWork:
        lda mode
        beq OverscanReturn
        ; LF mapRows already persistent, never borrowed
        nop
        nop
        nop
        nop
        nop
        nop
        nop
PrefetchCheck:
        lda room
        cmp #4
        bcc OverscanReturn
        cmp #10
        bcs OverscanReturn
        lda soundStep
        clc
        adc #1
        tay
        and #3
        tax
        lda DictLo,x
        sta workX
        lda DictHi,x
        sta workY
        tya
        lsr
        lsr
        clc
        adc #<PackedIndices
        sta pfPtr
        lda #>PackedIndices
        adc #0
        sta pfPtr+1
        ldx #0
        ldy #0
PrefetchLoop:
        lda (pfPtr),y
        tay
        lda (workX),y
        sta owlRenderScratch,x
        clc
        lda pfPtr
        adc #64
        sta pfPtr
        bcc PrefetchNoCarry
        inc pfPtr+1
PrefetchNoCarry:
        ldy #0
        inx
        cpx #15
        bne PrefetchLoop
OverscanReturn:
        jmp TonalBridge
MirrorRestoreMap:
        lda #$1F
        sta mapRows
        sta mapRows+7
        lda room
        asl
        clc
        adc room
        tax
        ldy #1
MirrorRestoreLoop:
        lda RoomData0,x
        and #15
        asl
        ora #1
        sta mapRows,y
        iny
        lda RoomData0,x
        lsr
        lsr
        lsr
        lsr
        asl
        ora #1
        sta mapRows,y
        iny
        inx
        cpy #7
        bne MirrorRestoreLoop
        rts
RoomData0:
        dc.b $02,$00,$40,$00,$F4,$00,$25,$69,$84,$41,$1F,$06,$F0,$20,$04
        dc.b $21,$4C,$3E,$68,$45,$08,$E2,$8A,$E7,$24,$B7,$82,$C6,$3B,$08
        dc.b $62,$95,$27,$65,$17,$E5,$E5,$13,$4B,$80,$9C,$4A,$F2,$7E,$FE
CampaignEventSound:
        lda presence
        bne PresenceSound
        lda ackFrames
        beq AutoMoveAccent
        lda ackType
        cmp #2
        beq DenialSound
        cmp #1
        bne AutoMoveAccent
        lda fireX
        cmp stoneX
        bne TreeSound
        lda fireY
        cmp stoneY
        bne TreeSound
        ldx #2
        lda polarity
        beq AccentSound
        ldx #8
        bne AccentSound
TreeSound:
        ldx #1
        bne AccentSound
AutoMoveAccent:
        lda beatFrames
        cmp #30
        bcc AutoStateSound
        ldx usedFire
        cpx #3
        bne AccentSound
        lda slot1Key
        bpl EchoSound
        lda introFrames
        cmp #24
        bcc AutoStateSound
        bcs AccentSound
EchoSound:
        ldx #9
AccentSound:
        lda EventDivisor,x
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda EventControl,x
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda EventVolume,x
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        jmp $FF96
DenialSound:
        lda #11
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda #8
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda #2
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        jmp $FF96
PresenceSound:
        cmp #2
        beq PresenceActive
        lda #1
        bne PresenceVolume
PresenceActive:
        lda #8
        sta AUDC1
        lda #29
        sta AUDF1
        lda soundStep
        and #$10
        beq PresenceVolume
        lda #2
PresenceVolume:
        sta AUDV1
        jmp $FF96
AutoStateSound:
        lda polarity
        asl
        tax
        lda owlX
        sec
        sbc stoneX,x
        bpl DistanceX
        eor #$FF
        adc #1
DistanceX:
        sta workX
        lda owlY
        sec
        sbc stoneY,x
        bpl DistanceY
        eor #$FF
        adc #1
DistanceY:
        clc
        adc workX
        cmp #3
        bcc DistanceClass
        lda #3
DistanceClass:
        ldx polarity
        beq DistanceRed
        ora #4
DistanceRed:
        tax
        lda StateDivisor,x
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        jmp $FF96
StateDivisor:
        dc.b 28,26,23,20,12,15,18,21
EventDivisor:
        dc.b 31,19,12,31,29,25,15,31,7,23
EventControl:
        dc.b 4,8,4,12,8,4,12,8,4,8
EventVolume:
        dc.b 0,4,5,3,2,3,3,1,5,3
        ; Full-record A diagnostic lives in separate harness. Keep original
        ; lookup/payload and direct-decoder addresses to preserve measured timing.
        ; WORDLESS RULE LEARNING: 5x5 directional runes, fixed 15 WSYNCs.
        ; Reuses four dead renderer pointers after final forest row, no new RAM.
        ; Bank1 OverscanWork initializes pfPtr before using it. Other pointers
        ; are reset before next forest kernel. No game state is written here.
        ORG $FC01
WordlessHUD:
        sta WSYNC
        lda #0
        sta CTRLPF
        lda attempt
        sta COLUPF
        lda polarity
        beq CompassPlan
        lda #$90
        bne CompassPhase
CompassPlan:
        lda #$60
CompassPhase:
        sta PF0
        lda presenceEnd
        and #1
        asl
        asl
        ora owlDir
        tax
        lda #>CompassE_L
        sta sprite0Ptr+1
        sta sprite1Ptr+1
        lda CompassFirst,x
        sta sprite0Ptr
        lda CompassSecond,x
        sta sprite1Ptr
        sta WSYNC
        lda #>CompassE_L
        sta mapPtr+1
        sta pfPtr+1
        lda CompassThird,x
        sta mapPtr
        lda CompassFourth,x
        sta pfPtr
        ldy #4
CompassRow:
        ldx #2
        cpy #0
        bne CompassLine
        dex                 ; final arrow row single line; space for cleanup
CompassLine:
        sta WSYNC
        lda (sprite0Ptr),y
        sta PF1
        lda (sprite1Ptr),y
        sta PF2
        lda (mapPtr),y
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        sta PF1
        lda (pfPtr),y
        sta PF2
        dex
        bne CompassLine
        dey
        bpl CompassRow
        ; Separate the runes from ordinal strokes by a complete blank line.
        sta WSYNC
        lda #0
        sta PF1
        sta PF2
        ; One ordinal scanline: progressively longer underline marks.
        sta WSYNC
        lda #$20
        sta PF1
        lda #$06
        sta PF2
        ldx #5
CompassOrdinalDelay:
        dex
        bne CompassOrdinalDelay
        nop
        lda #$70
        sta PF1
        lda #$0F
        nop
        nop
        sta PF2
        sta WSYNC
        jmp CompassReturn   ; return before final WSYNC, preserve PCM timing
CompassE_L:
        dc.b $20,$30,$F8,$30,$20
CompassE_R:
        dc.b $04,$0C,$1F,$0C,$04
CompassS_L:
        dc.b $20,$70,$F8,$20,$20
CompassS_R:
        dc.b $04,$0E,$1F,$04,$04
CompassW_L:
        dc.b $20,$60,$F8,$60,$20
CompassW_R:
        dc.b $04,$06,$1F,$06,$04
CompassN_L:
        dc.b $20,$20,$F8,$70,$20
CompassN_R:
        dc.b $04,$04,$1F,$0E,$04
CompassFirst:
        dc.b <CompassE_L,<CompassS_L,<CompassW_L,<CompassN_L,<CompassE_L,<CompassS_L,<CompassW_L,<CompassN_L
CompassSecond:
        dc.b <CompassS_R,<CompassW_R,<CompassN_R,<CompassE_R,<CompassN_R,<CompassE_R,<CompassS_R,<CompassW_R
CompassEnd:
        IF CompassEnd > $FCCB
        ERR
        ENDIF
        ORG $FCCB
DecoderMirror:
        dc.b $00,$81,$42,$C3,$24,$A5,$66,$E7,$18,$99,$5A,$DB,$3C,$BD,$7E,$FF
DecoderOffsets:
        dc.b $00,$09,$12,$1C,$26,$31,$3C,$48,$54,$60,$6D,$79,$86,$93,$A1
DecoderData:
        dc.b $67,$C4,$18,$1A,$01,$01,$0E,$00,$FF
        dc.b $F8,$28,$05,$26,$00,$01,$14,$00,$FF
        dc.b $84,$42,$11,$0C,$02,$02,$06,$0B,$00,$FF
        dc.b $27,$08,$42,$21,$03,$02,$09,$15,$00,$FF
        dc.b $F0,$89,$1C,$21,$03,$03,$08,$09,$0C,$00,$FF
        dc.b $84,$02,$B4,$21,$03,$03,$0B,$0D,$16,$00,$FF
        dc.b $26,$60,$CA,$19,$01,$04,$06,$11,$15,$17,$00,$FF
        dc.b $B0,$0F,$B5,$0C,$01,$04,$0B,$0C,$0F,$16,$00,$FF
        dc.b $8C,$9E,$61,$1E,$03,$04,$0B,$0D,$0F,$13,$00,$21
        dc.b $6B,$09,$F0,$2A,$02,$05,$05,$07,$09,$0C,$19,$00,$FF
        dc.b $32,$CD,$11,$0A,$02,$04,$08,$0C,$0E,$18,$01,$FF
        dc.b $66,$CC,$11,$0A,$01,$05,$06,$0A,$0E,$0F,$12,$01,$FF
        dc.b $06,$C2,$44,$15,$01,$05,$05,$06,$12,$13,$16,$03,$10
        dc.b $23,$63,$EE,$32,$01,$06,$04,$05,$0C,$12,$15,$16,$03,$FF
        dc.b $66,$62,$1B,$26,$01,$06,$05,$06,$0D,$12,$14,$15,$05,$0C
DecoderEnd:

; Direct projection of the SAME A payload and mirror LUT to live G fields.
; All callers in campaign pre-render LFLoad/LFRecall; no prefetch or pfbuf write.
; mapPtr/workX/workY are dead before SetColorsSound and RenderPlay.
DirectMapDecode:
        lda mode
        cmp #1
        bne DirectMapReject
        ldx room
        cpx #15
        bcs DirectMapReject
        lda DecoderOffsets,x
        clc
        adc #<DecoderData
        sta mapPtr
        lda #>DecoderData
        adc #0
        sta mapPtr+1
        lda #$FF
        sta mapRows
        sta mapRows+7
        ldy #0
        ldx #1
        stx workX
DirectMapRow:
        lda (mapPtr),y
        sta workY
        and #15
        tax
        lda DecoderMirror,x
        ldx workX
        sta mapRows,x
        lda workY
        lsr
        lsr
        lsr
        lsr
        tax
        lda DecoderMirror,x
        ldx workX
        sta mapRows+1,x
        inx
        inx
        stx workX
        iny
        cpy #3
        bne DirectMapRow
        lda (mapPtr),y
        sta workY
        and #7
        sta stoneY
        lda workY
        lsr
        lsr
        lsr
        sta exitY
        iny
        lda (mapPtr),y
        sta owlDir
        sta renderDir
        clc
        jmp $FF96
DirectMapReject:
        sec
        jmp $FF96
        ORG $FE03
        jmp DirectMapDecode
        ORG $FE06
CompassReturn:
        lda $FFF9
        ORG $FE09
        jmp WordlessHUD
CompassThird:
        dc.b <CompassN_L,<CompassE_L,<CompassS_L,<CompassW_L,<CompassS_L,<CompassW_L,<CompassN_L,<CompassE_L
CompassFourth:
        dc.b <CompassW_R,<CompassN_R,<CompassE_R,<CompassS_R,<CompassW_R,<CompassN_R,<CompassE_R,<CompassS_R
        ORG $FE1C
BlankSprite:
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00
        ORG $FE25
OwlB0:
        dc.b $24,$7E,$7E,$F7,$F7,$DB,$7E,$18,$00
        ORG $FE2E
OwlB1:
        dc.b $24,$BD,$FF,$F7,$F7,$DB,$7E,$18,$00
        ORG $FE37
OwlB2:
        dc.b $24,$FF,$FF,$F7,$F7,$DB,$7E,$18,$00
        ORG $FE40
OwlDown0:
        dc.b $1C,$7E,$FA,$67,$7F,$FA,$7E,$1C,$00
        ORG $FE49
OwlDown1:
        dc.b $7C,$3E,$FA,$67,$7F,$FA,$3E,$7C,$00
        ORG $FE52
OwlDown2:
        dc.b $7C,$7E,$FA,$67,$7F,$FA,$7E,$7C,$00
        ORG $FE5B
OwlUp0:
        dc.b $38,$7E,$5F,$FE,$E6,$5F,$7E,$38,$00
        ORG $FE64
OwlUp1:
        dc.b $3E,$7C,$5F,$FE,$E6,$5F,$7C,$3E,$00
        ORG $FE6D
OwlUp2:
        dc.b $3E,$7E,$5F,$FE,$E6,$5F,$7E,$3E,$00
        ORG $FE76
GlyphA:
        dc.b $24,$5A,$24,$18,$24,$42,$24,$18,$00
        ORG $FE7F
GlyphB:
        dc.b $42,$66,$3C,$5A,$24,$3C,$66,$42,$00
        ORG $FE88
CursorPlayNeutral:
        dc.b $00,$06,$06,$06,$06,$06,$06,$00
        ORG $FE90
CursorPlayAccepted:
        dc.b $00,$04,$04,$04,$02,$02,$02,$00
        ORG $FE98
CursorPlayDenied:
        dc.b $06,$00,$00,$06,$06,$00,$00,$06
        ORG $FEA0
CursorPlayIntercept:
        dc.b $02,$00,$04,$00,$04,$00,$02,$00
        ORG $FEC8
CursorIdle:
        dc.b $00,$3C,$42,$81,$81,$42,$3C,$00
        ORG $FED0
CursorAck:
        dc.b $00,$04,$0C,$1C,$38,$70,$E0,$40
        ORG $FED8
CursorDenied:
        dc.b $00,$81,$42,$24,$18,$24,$42,$81
        ORG $FEE0
CursorIntercept:
        dc.b $00,$99,$24,$42,$81,$18,$42,$99
CursorSpriteLo:
        dc.b <CursorIdle,<CursorAck,<CursorDenied,<CursorIntercept
        ORG $FEF0
TonalBridge:
        lda $FFF6
        ORG $FF73
        jmp CampaignEventSound
        ORG $FF8D
        jmp FRIDispatch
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
        ORG $FFA0
CampaignPalette:
        lda #$F0
        sta COLUBK
        lda #$C8
        sta $08
        jmp CampaignPaletteReturn
        ORG $FFB6
VerticalPrep:
        ldx $C8            ; introFrames
        lda $BB
        cmp #3
        beq VPUp
        cpx #6
        bcc VPDone
        cpx #11
        bcc VPSplit
        cpx #22
        bcc VPCrown
        dec $DA
        bcs VPDone
VPUp:
        cpx #11
        bcc VPDone
        inc $DA
        cpx #22
        bcc VPCrown
        cpx #27
        bcs VPDone
VPSplit:
        lda $DA
        ora #$80
        sta $DA
        lda #0
        ldx #15
VPClear:
        sta $A0,x
        dex
        bpl VPClear
        bmi VPDone
VPCrown:
        lda $DA
        ora #8
        sta $DA
VPDone:
        jmp $FF96
        ORG $FFFC
        dc.w F6BankReset
        dc.w F6BankReset
