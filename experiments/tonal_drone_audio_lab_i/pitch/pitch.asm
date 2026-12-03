        processor 6502
        ORG $F000
Reset:
        sei
        cld
        ldx #$FF
        txs
        lda #0
        ldx #$7F
Clear:
        sta $80,x
        dex
        bpl Clear
        sta $1A
        lda #4
        sta $19
Frame:
        lda #2
        sta $00
        sta $01
        sta $02
        sta $02
        sta $02
        lda #0
        sta $00
        ldx $80
        txa
        and #31
        sta $17
        txa
        lsr
        lsr
        lsr
        lsr
        lsr
        tax
        lda Controls,x
        sta $15
        ldx #37
VB:
        sta $02
        dex
        bne VB
        lda #0
        sta $01
        ldx #192
Visible:
        sta $02
        dex
        bne Visible
        lda #2
        sta $01
        inc $81
        lda $81
        cmp #120
        bcc NoNext
        lda #0
        sta $81
        inc $80
        lda $80
        cmp #160
        bcc NoNext
        lda #0
        sta $80
NoNext:
        ldx #30
OS:
        sta $02
        dex
        bne OS
        jmp Frame
Controls:
        dc.b 1,4,6,12,14
        ORG $FFFC
        dc.w Reset,Reset
