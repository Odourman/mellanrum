; bank 3 renderer
 org $3000
 rorg $f000
 jmp Init
 jmp OverscanWait
Init:
 sei
 cld
 ldx #$ff
 txs
 lda #0
Clear:
 sta $00,x
 dex
 bne Clear
 sta VSYNC
 lda #1
 sta title
 ; set initial room via logic reset style (initialize here)
 lda #4
 sta shade
 sta renderShade
 lda #3
 sta stone
 lda #$f0
 sta joyprev
 lda #$0e
 sta COLUP0
 lda #$02
 sta COLUP1
 lda #$c8
 sta COLUPF
 lda #$c2
 sta COLUBK
 lda #0
 sta NUSIZ0
 sta NUSIZ1
 sta CTRLPF
 lda #2
 sta VBLANK
FrameStart:
 lda #2
 sta VSYNC
 sta WSYNC
 sta WSYNC
 sta WSYNC
 lda #0
 sta VSYNC
 lda #43
 sta TIM64T
 ; VBLANK helper computes both interpolated positions and six clipped row pointers.
 jmp $ff90
VBlankContinue:
 ; Bank2 has prepared position and six low-byte pointers per sprite.
 lda ox
 ldx #0
 jsr Position
 lda hx
 ldx #1
 jsr Position
 sta WSYNC
 sta HMOVE
 lda #>TerrainNormalBlank
 sta PFLeft1Ptr+1
 sta PFRight1Ptr+1
 lda #>TerrainReverseBlank
 sta PFLeft2Ptr+1
 sta PFRight2Ptr+1
 lda #$ff
 sta row
 lda #6
 sta rowsLeft
 lda title
 beq GameMap
 cmp #2
 beq CodaMap
 lda #0
 sta COLUBK
 sta COLUP1
 lda #$0e
 sta COLUP0
 ldx #0
 jmp ChoosePF
CodaMap:
 ldy codaStage
 lda CodaBG,y
 sta COLUBK
 lda #0
 sta COLUP1
 lda CodaOwl,y
 sta COLUP0
 tya
 clc
 adc #6
 tax
 jmp ChoosePF
GameMap:
 ldx slot
 lda ActBySlot,x
 tay
 lda ActBG,y
 sta COLUBK
 lda ActOwl,y
 sta COLUP0
 lda #0
 sta COLUP1
 tya
 ldx won
 beq ChooseColor
 clc
 adc #3
ChooseColor:
 tax
ChoosePF:
 ; X selects one of ten 32-byte scanline color profiles.
 lda GreenByProfile,x
 sta Green
 lda GrayByProfile,x
 sta Gray
 ldx map
 lda MapPF,x
 sta pfindex
 lda StoneRowsG1,x
 sta StoneRow
 lda StoneKernelLo,x
 sta StoneK
 lda StoneKernelHi,x
 sta StoneK+1
 lda #0
 sta PF0
BlankWait:
 lda INTIM
 bne BlankWait
RowSetup:
 ; Two setup scanlines per 32-line cell, then 30 visible terrain rows.
 sta WSYNC
RowSetupBody:
 lda #0
 sta PF1
 sta PF2
SetupCommon:
 inc row
 sta VBLANK
 sta GRP0
 sta GRP1
 ldx row
 lda OwlRows,x
 sta optr
 lda Green
 sta COLUPF
 cpx StoneRow
 beq UseStoneKernel
 lda #<Kernel
 sta RowKernel
 lda #>Kernel
 sta RowKernel+1
 bne KernelSelected
UseStoneKernel:
 lda StoneK
 sta RowKernel
 lda StoneK+1
 sta RowKernel+1
KernelSelected:
 sta WSYNC
 lda #0
 sta PF0
 sta PF1
 sta PF2
 ldx row
 lda ShadeRows,x
 sta hptr
 ldx pfindex
 lda PFLeft1Lo,x
 sta PFLeft1Ptr
 lda PFLeft2Lo,x
 sta PFLeft2Ptr
 lda PFRight1Lo,x
 sta PFRight1Ptr
 lda PFRight2Lo,x
 sta PFRight2Ptr
 ldy #29
 ldx Green
 jmp (RowKernel)
Kernel:
 ; Y counts down 29..0. Color preloaded before WSYNC. Page-safe pointers.
 ; Preserve order: COLUPF, P0, P1, left PF1/PF2, right PF1/PF2.
 sta WSYNC
 stx COLUPF
 lda (optr),y
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 lda (PFRight1Ptr),y
 sta PF1
 lda (PFRight2Ptr),y
 sta PF2
 dey
 bmi NextRow
 jmp Kernel
NextRow:
 sta WSYNC
 inc pfindex
 dec rowsLeft
 beq RowsDoneAfterSync
 jmp RowSetupBody
RowsDoneAfterSync:
 ; overscan starts at existing WSYNC
 lda #2
 sta VBLANK
 lda #0
 sta PF1
 sta PF2
 sta GRP0
 sta GRP1
 lda #37
 sta TIM64T
 jmp $ffb0
OverscanWait:
 jmp $ffc6
WaitTimer:
 lda INTIM
 bne WaitTimer
 sta WSYNC
 jmp FrameStart
Position:
 sec
 sta WSYNC
Coarse:
 sbc #15
 bcs Coarse
 eor #7
 asl
 asl
 asl
 asl
 sta HMP0,x
 sta RESP0,x
 rts
ActBySlot: byte 0,0,0,0,0,1,1,1,1,1,2,2,2,2,2
ActBG: byte $b0,$f2,$a0
; Legacy constant tables retained for byte identity; active field uses ColorProfile*.
ActPF: byte $ca,$da,$b8
ActOwl: byte $0e,$0e,$0c
ActWin: byte $cc,$1a,$bc
CodaBG: byte $a2,$82,$02,$00
; Legacy coda PF constants retained; active coda uses ColorProfile*.
CodaPF: byte $0a,$08,$04,$00
CodaOwl: byte $0e,$0a,$04,$00
RenderEnd:
 include "terrain_g.inc"
 include "sprites_g.inc"

; G1 position-specific kernel loops; X holds stable restore color (col1 gray).
KernelStone1:
 sta WSYNC
 lda Gray
 sta COLUPF
 lda (optr),y
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 stx COLUPF
 lda (PFRight1Ptr),y
 sta PF1
 lda (PFRight2Ptr),y
 sta PF2
 dey
 bpl KernelStone1
 jmp NextRow
KernelStone2:
 sta WSYNC
 lda (PFLeft1Ptr),y
 sta PF1
 lda (optr),y
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft2Ptr),y
 sta PF2
 lda Gray
 sta COLUPF
 bit Green
 stx COLUPF
 lda (PFRight1Ptr),y
 sta PF1
 lda (PFRight2Ptr),y
 sta PF2
 dey
 bpl KernelStone2
 jmp NextRow
KernelStone3:
 sta WSYNC
 lda (PFLeft1Ptr),y
 sta PF1
 lda (optr),y
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft2Ptr),y
 sta PF2
 lda Gray
 nop
 nop
 nop
 sta COLUPF
 lda (PFRight1Ptr),y
 sta PF1
 stx COLUPF
 lda (PFRight2Ptr),y
 sta PF2
 dey
 bpl KernelStone3
 jmp NextRow
KernelStone4:
 sta WSYNC
 lda (PFLeft1Ptr),y
 sta PF1
 lda (optr),y
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft2Ptr),y
 sta PF2
 lda (PFRight1Ptr),y
 sta PF1
 lda Gray
 nop
 nop
 sta COLUPF
 lda (PFRight2Ptr),y
 nop
 stx COLUPF
 sta PF2
 dey
 bpl KernelStone4
 jmp NextRow
KernelStone6:
 sta WSYNC
 stx COLUPF
 lda (PFLeft1Ptr),y
 sta PF1
 lda (optr),y
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft2Ptr),y
 sta PF2
 lda (PFRight1Ptr),y
 sta PF1
 lda (PFRight2Ptr),y
 sta PF2
 lda Gray
 nop
 nop
 nop
 nop
 sta COLUPF
 dey
 bpl KernelStone6
 jmp NextRow
GreenByProfile: byte $c6,$c6,$c4,$c6,$c6,$c4,$c4,$c2,$c2,0
GrayByProfile: byte 8,8,6,10,10,8,6,4,2,0
StoneRowsG1: byte 0,1,3,1,3,0,4,2,2,2,5,3,3,2,4,4,5,5,1,3,3,2,3,255
StoneKernelLo: byte <KernelStone3,<KernelStone4,<KernelStone6,<KernelStone3,<KernelStone2,<KernelStone6,<KernelStone4,<KernelStone2,<KernelStone3,<KernelStone4,<KernelStone3,<KernelStone6,<KernelStone4,<KernelStone4,<KernelStone1,<KernelStone2,<KernelStone6,<KernelStone3,<KernelStone3,<KernelStone3,<KernelStone6,<KernelStone4,<KernelStone3,<KernelStone1
StoneKernelHi: byte >KernelStone3,>KernelStone4,>KernelStone6,>KernelStone3,>KernelStone2,>KernelStone6,>KernelStone4,>KernelStone2,>KernelStone3,>KernelStone4,>KernelStone3,>KernelStone6,>KernelStone4,>KernelStone4,>KernelStone1,>KernelStone2,>KernelStone6,>KernelStone3,>KernelStone3,>KernelStone3,>KernelStone6,>KernelStone4,>KernelStone3,>KernelStone1
StoneUsesGrayX: byte 0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1

DataEnd:
 org $3f90
 rorg $ff90
 bit $fff8
 org $3f99
 rorg $ff99
 jmp VBlankContinue
 org $3fb0
 rorg $ffb0
 bit $fff7
 jmp $f000
 org $3fc3
 rorg $ffc3
 jmp $f003
 org $3fc6
 rorg $ffc6
 bit $fff6
 org $3fd3
 rorg $ffd3
 jmp WaitTimer
 org $3fe0
 rorg $ffe0
 bit $fff9
 jmp $f000
 org $3ffc
 rorg $fffc
 word $ffe0,$ffe0
