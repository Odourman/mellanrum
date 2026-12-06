MirrorX:
        dc.b $00,$01,$02,$03,$04,$04,$03,$02,$01,$00
; MAIN II: five deterministic visible crown families after Towering Inferno
; compositional research. Only upper PF1/PF2 needles of rows 1..6 change.
; Every stem byte (offset 3..5) and all 15 GeoMap collision maps remain
; byte-identical, as do walls on boundary rows 0/7. U3/S3 remain approved.
; BASELINE: scripts/generate_rom_data.py; U3/S3/Presence B overlay: issue15/build_issue15.py
; EXACT source geometry: V5.1 rooms.json; PF and bitmaps: GRAPHICS V5.1.
; Exact owl U3 + glyph S3 from GRAPHICS U3 horizontal mirror + MEL-046 source.
DeltaX:
        dc.b $01,$00,$FF,$00
DeltaY:
        dc.b $00,$01,$00,$FF
TurnOffset:
        dc.b $00,$01,$03,$02
BitMask:
        dc.b $01,$02,$04,$08,$10
UpperPFOffset:
        dc.b $00,$00,$00,$01,$01
PresenceHUD:
        dc.b $00,$04,$0A,$01
PaletteBG:
        dc.b $A0,$A0,$F0,$82,$84
PalettePF:
        dc.b $B6,$B6,$C8,$B4,$B6
PaletteOwl:
        dc.b $0E,$3C,$3C,$3C,$0E  ; warm marker/wing tone in all campaign acts
PaletteGlyph:
        dc.b $3A,$3A,$38,$36,$3A  ; S3 symbols, valid NTSC TIA orange/amber
RoomMetaA:
        dc.b $1B,$5D,$26,$4D,$21,$72,$72,$09,$16,$4E,$76,$1A,$76,$0D,$0D,$2C,$5D,$2A,$24
RoomMetaB:
        dc.b $03,$33,$54,$72,$8E,$1D,$AC,$4E,$D9,$91,$11,$26,$52,$C1,$ED,$0A,$23,$42,$C3
CommonTopPF:
        dc.b $FF,$FF,$66,$66
RoomData0:
        dc.b $02,$00,$40
RoomData1:
        dc.b $00,$F4,$00
RoomData2:
        dc.b $25,$69,$84
RoomData3:
        dc.b $41,$1F,$06
RoomData4:
        dc.b $F0,$20,$04
RoomData5:
        dc.b $21,$4C,$3E
RoomData6:
        dc.b $68,$45,$08
RoomData7:
        dc.b $E2,$8A,$E7
RoomData8:
        dc.b $24,$B7,$82
RoomData9:
        dc.b $C6,$3B,$08
RoomData10:
        dc.b $62,$95,$27
RoomData11:
        dc.b $65,$17,$E5
RoomData12:
        dc.b $E5,$13,$4B
RoomData13:
        dc.b $80,$9C,$4A
RoomData14:
        dc.b $F2,$7E,$FE
RoomData15:
        dc.b $00,$2F,$82
RoomData16:
        dc.b $80,$C4,$02
RoomData17:
        dc.b $41,$2D,$A4
RoomData18:
        dc.b $C5,$4C,$53
LowerPair1:
        dc.b $00,$40,$04,$44
LowerPair2:
        dc.b $00,$02,$20,$22
PoCStoneColor:
        sta workKey
        ldx polarity
        lda mode
        cmp #4
        beq LegacyStoneColor
        lda room
        asl
        asl
        adc room ; carry clear
        sta rowIndex
        lda #10
        sta pfIndex
        lda #$46
        cpx #0
        beq PoCColorDone
        lda #$9A
        bne PoCColorDone
LegacyStoneColor:
        lda workKey
        cpx #0
        beq PoCColorDone
        lda #$46
PoCColorDone:
        jmp FieldPulse
EventSound:
        lda mode
        cmp #1
        bne EventSoundEnd
        jmp CampaignEventEntry
EventSoundEnd:
        rts
CampaignStonePulse:
        sta attempt
        lda ackFrames
        beq PulseHold
        lda ackType
        cmp #1
        bne PulseHold
        lda fireX
        cmp stoneX
        bne PulseHold
        lda fireY
        cmp stoneY
        beq PulseBright
PulseHold:
        lda owlX
        cmp stoneX
        bne PulseDone
        lda owlY
        cmp stoneY
        bne PulseDone
        lda soundStep
        and #$10
        beq PulseDone
PulseBright:
        lda attempt
        ora #$0E
        sta attempt
PulseDone:
        jmp PlayScore
PFLoadPad:
        ldx #5
PFLoadPadLoop:
        dex
        bne PFLoadPadLoop
        nop
        nop
        rts
PresenceMask:
        dc.b $FF,$FF,$3F,$1F,$3F,$FF,$FF,$FF
        dc.b $FF,$FF,$1F,$3F,$1F,$FF,$FF,$FF
        dc.b $FF,$FF,$1F,$07,$1F,$FF,$FF,$FF
DrawRoomHeader:
        lda room
        clc
        adc #1
        ldy #0
        cmp #10
        bcc HeaderOne
        sbc #10
        ldy #$20
HeaderOne:
        sty pendingKey
        tax
        lda HeaderLo,x
        sta mapPtr
        lda HeaderHi,x
        sta mapPtr+1
        ldy #5
        lda #0
        sta CTRLPF
        sta WSYNC
        jmp HeaderRows
        ds $FD50-*, $EA
; RDVIII: all 15 rooms have 6 mutable-row nibbles (3 bytes per room).
; Mask means mutable TREE foot, not fixed-tree occupancy. Use existing LF1L/LF2L
; symmetric reflection LUTs; top/bottom rows have no mutable trees.
LFFootPacked:
        dc.b $00,$04,$00
        dc.b $00,$00,$01
        dc.b $84,$00,$00
        dc.b $20,$00,$02
        dc.b $30,$01,$00
        dc.b $80,$02,$04
        dc.b $04,$20,$0A
        dc.b $80,$09,$04
        dc.b $80,$8A,$00
        dc.b $2A,$01,$20
        dc.b $10,$05,$10
        dc.b $44,$4C,$00
        dc.b $06,$C0,$04
        dc.b $03,$41,$06
        dc.b $06,$42,$03
LFFootExpand:
        lda room
        asl
        adc room
        sta workX
        ldx #4
LFFootExpandPair:
        ldy workX
        lda LFFootPacked,y
        sta workY
        and #15
        tay
        lda LF1L,y
        sta pfbuf,x
        sta pfbuf+2,x
        lda LF2L,y
        sta pfbuf+1,x
        sta pfbuf+3,x
        inx
        inx
        inx
        inx
        lda workY
        lsr
        lsr
        lsr
        lsr
        tay
        lda LF1L,y
        sta pfbuf,x
        sta pfbuf+2,x
        lda LF2L,y
        sta pfbuf+1,x
        sta pfbuf+3,x
        inx
        inx
        inx
        inx
        inc workX
        cpx #28
        bne LFFootExpandPair
        jmp LFResetFlight
LFFootExpandEnd:
HeaderHi:
        dc.b $7B,$74,$79,$73,$13,$73,$7B,$12,$7B,$73
        ds $FDD0-*, $EA
TitleLeftPF0:
        dc.b $00,$40,$C0,$C0,$40,$40,$00
TitleRightPF0:
        dc.b $00,$40,$D0,$D0,$D0,$50,$00
HeaderRows:
        lda mapPtr
        and #7
        asl
        ora pendingKey
        sta PF1
        sta WSYNC
        ldx #3
HeaderShift:
        lsr mapPtr+1
        ror mapPtr
        dex
        bne HeaderShift
        sta WSYNC
        dey
        beq HeaderEnd
        sta WSYNC
        bne HeaderRows
HeaderEnd:
        jmp HeaderContinue
        ds $FE00-*, $EA
; Dedicated F6 callsite. Fetch at FE03 occurs in bank1, not bank3.
MapDecodeGate:
        lda $FFF7
        ds $FE06-*, $EA
CompassGate:
        lda $FFF7
        jmp CompassFinish ; reached only after bank1 CompassReturn reads FFF9
        ds $FE0C-*, $EA
OwlFrameLo:
        dc.b <OwlB0,<OwlDown0,<OwlB0,<OwlUp0
        dc.b <OwlB1,<OwlDown1,<OwlB1,<OwlUp1
        dc.b <OwlB2,<OwlDown2,<OwlB2,<OwlUp2
OwlReflect:
        dc.b $00,$00,$08,$00
BlankSprite:
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00
; U3 mirrored horizontally with vertical beak; user-approved B0/B1/B2.
OwlB0:
        dc.b $24,$7E,$7E,$F7,$F7,$DB,$7E,$18,$00
OwlB1:
        dc.b $24,$BD,$FF,$F7,$F7,$DB,$7E,$18,$00
OwlB2:
        dc.b $24,$FF,$FF,$F7,$F7,$DB,$7E,$18,$00
OwlDown0:
        dc.b $1C,$7E,$FA,$67,$7F,$FA,$7E,$1C,$00
OwlDown1:
        dc.b $7C,$3E,$FA,$67,$7F,$FA,$3E,$7C,$00
OwlDown2:
        dc.b $7C,$7E,$FA,$67,$7F,$FA,$7E,$7C,$00
OwlUp0:
        dc.b $38,$7E,$5F,$FE,$E6,$5F,$7E,$38,$00
OwlUp1:
        dc.b $3E,$7C,$5F,$FE,$E6,$5F,$7C,$3E,$00
OwlUp2:
        dc.b $3E,$7E,$5F,$FE,$E6,$5F,$7E,$3E,$00
; FP3B: retain all U3 ROM masks and their page. Repack only trailing data.
GlyphA:
        dc.b $24,$5A,$24,$18,$24,$42,$24,$18,$00
GlyphB:
        dc.b $42,$66,$3C,$5A,$24,$3C,$66,$42,$00
CursorPlayNeutral:
        dc.b $00,$06,$06,$06,$06,$06,$06,$00 ; two clear brackets
CursorPlayAccepted:
        dc.b $00,$04,$04,$04,$02,$02,$02,$00 ; angled causal tick
CursorPlayDenied:
        dc.b $06,$00,$00,$06,$06,$00,$00,$06 ; blocked ends
CursorPlayIntercept:
        dc.b $02,$00,$04,$00,$04,$00,$02,$00 ; broken Presence
        IF >BlankSprite != >(CursorPlayIntercept+7)
        ERR
        ENDIF
TitleLeftPF1:
        dc.b $00,$BA,$A2,$B2,$A2,$BB,$00
TitleRightPF1:
        dc.b $00,$B2,$AA,$B2,$AA,$AB,$00
TitleLeftPF2:
        dc.b $00,$84,$44,$C4,$44,$5D,$00
TitleRightPF2:
        dc.b $00,$15,$1D,$1D,$15,$15,$00
; Explicit shared immutable shadow streams. Crown domain 0..32, stem 0..31.
; Continuation aliases are intentional legacy visual values, not unrelated reads.
; The assembler and native ROM audit both enforce the layout and all tail bytes.
; Preserve same-page HUD low pointers; play cursor uses explicit hi/lo tables.
CursorPlayLo:
        dc.b <CursorPlayNeutral,<CursorPlayAccepted,<CursorPlayDenied,<CursorPlayIntercept
CursorIdle:
        dc.b $00,$3C,$42,$81,$81,$42,$3C,$00 ; open circle
CursorAck:
        dc.b $00,$04,$0C,$1C,$38,$70,$E0,$40 ; check mark
CursorDenied:
        dc.b $00,$81,$42,$24,$18,$24,$42,$81 ; blocked X
CursorIntercept:
        dc.b $00,$99,$24,$42,$81,$18,$42,$99 ; broken contradictory mark
