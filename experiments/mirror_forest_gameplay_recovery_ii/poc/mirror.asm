        processor 6502
VSYNC=$00
VBLANK=$01
WSYNC=$02
COLUP0=$06
COLUPF=$08
COLUBK=$09
CTRLPF=$0A
PF0=$0D
PF1=$0E
PF2=$0F
RESP0=$10
GRP0=$1B
HMP0=$20
HMOVE=$2A
SWCHA=$0280
INPT4=$0C
TIM64T=$0296
INTIM=$0284
        SEG.U ram
        ORG $80
left1 ds 16
left2 ds 16
right1 ds 16
right2 ds 16
cursorX ds 1
cursorY ds 1
opened ds 1
oldFire ds 1
oldDir ds 1
scratch ds 1
mask ds 1
row ds 1
col ds 1
candidateX ds 1
candidateY ds 1
probeLeft ds 1
probeRight ds 1
passBits ds 1
ack ds 1
        SEG code
        ORG $F000
Reset:
        sei
        cld
        ldx #$FF
        txs
        lda #0
        ldx #127
Clear:  sta $80,x
        dex
        bpl Clear
        lda #$FF
        sta opened
        lda #1
        sta cursorX
        lda #3
        sta cursorY
        lda #$A0
        sta COLUBK
        lda #$B6
        sta COLUPF
        lda #$0E
        sta COLUP0
        lda #1
        sta CTRLPF
Frame:
        lda #2
        sta VSYNC
        sta WSYNC
        sta WSYNC
        sta WSYNC
        lda #0
        sta VSYNC
        lda #2
        sta VBLANK
        lda #43
        sta TIM64T
        jsr Input
        jsr BuildMasks
        jsr CollisionMatrix
        lda cursorX
        asl
        asl
        asl
        asl
        clc
        adc #4
        sta WSYNC
        sec
Pos:    sbc #15
        bcs Pos
        eor #7
        asl
        asl
        asl
        asl
        sta HMP0
        sta RESP0
        sta WSYNC
        sta HMOVE
WaitVB: lda INTIM
        bne WaitVB
        sta WSYNC
        lda #0
        sta VBLANK
        sta GRP0
        sta PF0
        sta PF1
        sta PF2
        ldx #16
Top:    sta WSYNC
        dex
        bne Top
        ldy #0
Band:
        ldx #10
Line:
        sta WSYNC          ; c0 following write
        lda #$F0           ; c2
        sta PF0            ; c5
        lda left1,y        ; c9 (absolute,Y no page cross)
        sta PF1            ; c12
        lda left2,y        ; c16
        sta PF2            ; c19
        tya                ; c21
        lsr                ; c23
        cmp cursorY        ; c26
        bne Blank          ; c28/29
        lda #$81           ; c30
        bne Marker         ; c33
Blank:  lda #0             ; c31
        nop                ; c33
Marker: sta GRP0           ; c36
        lda right1,y       ; c40
        sta PF1            ; c43
        lda right2,y       ; c47
        sta PF2            ; c50
        dex                ; c52
        bne Line           ; c55
        iny
        cpy #16
        bne Band
        sta WSYNC          ; 161st visible scanline after 16 top
        lda #0
        sta PF0
        sta PF1
        sta PF2
        sta GRP0
        ldx #15
Bottom: sta WSYNC
        dex
        bne Bottom
        lda #2
        sta VBLANK
        lda #35
        sta TIM64T
WaitOS: lda INTIM
        bne WaitOS
        sta WSYNC
        sta WSYNC
        sta WSYNC
        jmp Frame
Input:
        lda SWCHA
        and #$F0
        cmp oldDir
        beq Fire
        sta oldDir
        cmp #$70
        bne NoRight
        ldx cursorX
        cpx #8
        beq Fire
        inc cursorX
        bne Fire
NoRight:
        cmp #$B0
        bne NoLeft
        ldx cursorX
        cpx #1
        beq Fire
        dec cursorX
        bne Fire
NoLeft: cmp #$D0
        bne NoDown
        ldx cursorY
        cpx #6
        beq Fire
        inc cursorY
        bne Fire
NoDown: cmp #$E0
        bne Fire
        ldx cursorY
        cpx #1
        beq Fire
        dec cursorY
Fire:   lda INPT4
        bmi Release
        lda oldFire
        bne EndInput
        inc oldFire
        lda cursorY
        asl
        asl
        asl
        asl
        ora cursorX
        cmp opened
        beq Denied
        lda cursorY
        cmp #3
        beq Valid
        cmp #5
        bne Denied
Valid:  lda #9
        sec
        sbc cursorX
        sta scratch
        lda cursorY
        asl
        asl
        asl
        asl
        ora scratch
        cmp opened
        bne Open
        lda #$FF
Open:   sta opened
        lda #1
        sta ack
        rts
Denied: lda #2
        sta ack
EndInput: rts
Release: lda #0
        sta oldFire
        rts
BuildMasks:
        ; fixed symmetric diagnostic forest, two dense tree rows
        ldx #15
Copy:   lda Base1,x
        sta left1,x
        sta right1,x
        lda Base2,x
        sta left2,x
        sta right2,x
        dex
        bpl Copy
        lda #0
        sta probeLeft
        sta probeRight
        lda opened
        bmi NoOpen
        and #$0F
        sta col
        lda opened
        lsr
        lsr
        lsr
        tay                ; y = physical row*2 (column < 8 except x8 -> +1, correct below)
        and #$FE
        tay
        lda col
        cmp #5
        bcc LeftOpen
        lda #1
        sta probeRight
        lda #9
        sec
        sbc col
        tax
        lda right1,y
        and Crown1,x
        sta right1,y
        lda right2,y
        and Crown2,x
        sta right2,y
        iny
        lda right1,y
        and Stem1,x
        sta right1,y
        lda right2,y
        and Stem2,x
        sta right2,y
        rts
LeftOpen:
        lda #1
        sta probeLeft
        ldx col
        lda left1,y
        and Crown1,x
        sta left1,y
        lda left2,y
        and Crown2,x
        sta left2,y
        iny
        lda left1,y
        and Stem1,x
        sta left1,y
        lda left2,y
        and Stem2,x
        sta left2,y
NoOpen: rts
; Actual collision oracle: probe all physical columns in row under cursor.
; carry set = passable; no mirrored bit alias.
CollisionMatrix:
        lda #0
        sta passBits
        lda cursorY
        sta candidateY
        ldx #8
ProbeLoop:
        stx candidateX
        jsr Passable
        rol passBits
        dex
        bne ProbeLoop
        rts
Passable:
        lda candidateX
        beq Blocked
        cmp #9
        bcs Blocked
        lda candidateY
        beq Blocked
        cmp #7
        bcs Blocked
        cmp #3
        beq TreeRow
        cmp #5
        bne ClearCell
TreeRow:
        asl
        asl
        asl
        asl
        ora candidateX
        cmp opened
        bne Blocked
ClearCell:
        sec
        rts
Blocked:
        clc
        rts
        ALIGN 256
Base1:  dc.b $FF,$66,0,0,0,0,$EE,$44,0,0,$EE,$44,0,0,$FF,$66
Base2:  dc.b $FF,$66,0,0,0,0,$77,$22,0,0,$77,$22,0,0,$FF,$66
Crown1: dc.b $FF,$1F,$F1,$FF,$FF
Crown2: dc.b $FF,$FF,$FF,$F8,$8F
Stem1:  dc.b $FF,$BF,$FB,$FF,$FF
Stem2:  dc.b $FF,$FF,$FF,$FD,$DF
        ORG $FFFC
        dc.w Reset,Reset
