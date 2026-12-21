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
 ; 208 visible field lines versus 192 text lines. Reduce game VBLANK budget.
 ldx title
 lda VTimers,x
 nop
 sta TIM64T
 ; VBLANK helper computes both interpolated positions and six clipped row pointers.
 jmp $ff90
VBlankContinue:
 lda #1
 sta CTRLPF
 ; Bank2 has prepared position and six low-byte pointers per sprite.
 lda ox
 ldx #0
 jsr Position
 lda hx
 ldx #1
 jsr Position
 jsr RupturePosition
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
 cmp #2
 beq CodaMap
 jmp GameMap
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
 jmp CodaPFSelect
GameMap:
 ldx slot
 lda ActBySlot,x
 tay
 lda.w harmonicBeat
 IF DAMAGE
 ldx title
 bne DamageBGReady
 ldx hurtDelay
 beq WarningBGCheck
 lda #$02
 bne DamageBGReady
WarningBGCheck:
 ldx warnFlag
 beq DamageBGReady
 lda ActWarnBG,y
DamageBGReady:
 ENDIF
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
 ; X selects one of ten static green/neutral-gray profiles.
 lda GreenByProfile,x
 sta Green
 lda GrayByProfile,x
 sta Gray
 lda #0
 sta PF0
BlankWait:
 lda INTIM
 bne BlankWait
 lda #0
 sta GRP0
 sta GRP1
 lda Green
 sta COLUPF
 sta WSYNC
 lda #0
 sta VBLANK
 lda BorderPF0+9
 sta PF0
 lda BorderPF1+9
 sta PF1
 lda BorderPF2+9
 sta PF2
 lda #7
 sta TIM64T
 ldx map
 jsr UC_PFBase
 sta pfindex
 lda StoneRowsG1,x
 sta StoneRow
 lda StoneKernelLo,x
 sta StoneK
 lda StoneKernelHi,x
 sta StoneK+1
 lda StoneUsesGrayX,x
 beq StoneColorGreen
 lda Gray
 jmp StoneColorReady
StoneColorGreen:
 lda Green
StoneColorReady:
 sta StoneXMode
 sta HMCLR
 jsr RupturePrepareRows
 jsr BorderEffects
TopPrepWait:
 lda INTIM
 bne TopPrepWait
 ldy #3
TopBorder:
 sta WSYNC
 lda #0
 sta VBLANK
 lda BorderPF0,y
 sta PF0
 lda BorderPF1,y
 and TopLMask
 sta PF1
 lda BorderPF2,y
 sta PF2
 lda BorderPF1,y
 and TopRMask
 sta PF1
 dey
 bpl TopBorder
RowSetup:
 ; Two setup scanlines per 32-line cell, then 30 visible terrain rows.
 ldx #$ff
 sta WSYNC
RowSetupBody:
 lda #0
 sta PF1
 sta PF2
SetupCommon:
 sta GRP0
 sta GRP1
 inx
 stx row
 lda OwlRows,x
 sta optr
 lda RowKLo,x
 sta RowKernel
 lda RowKHi,x
 sta RowKernel+1
KernelSelected:
 lsr presencePhase
 ldy pfindex
 bpl UC_RowIndexed
 lda $ff00,y
 tay
UC_RowIndexed:
 sta WSYNC
 lda #$30
 sta PF0
 lda ShadeRows,x
 sta hptr
 lda RowColors,x
 tax
 bcc FryKeepRow
 ldy #112
FryKeepRow:
 lda PFLeft1Lo,y
 sta PFLeft1Ptr
 lda PFLeft2Lo,y
 sta PFLeft2Ptr
 lda PFRight1Lo,y
 sta PFRight1Ptr
 lda PFRight2Lo,y
 sta PFRight2Ptr
 ldy #29
 jmp (RowKernel)
KernelStart:
 lda (optr),y
Kernel:
 sta WSYNC
 sta GRP0
 lda SidePF,y
 sta PF0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 lda (PFRight1Ptr),y
 and attempt
 bit attempt
 sta PF2
 lda (PFRight2Ptr),y
 sta PF1
 dey
 bpl KernelStart
KernelDone:
NextRow:
 sta WSYNC
 ldx row
 cpx #5
 beq RowsDoneAfterSync
 inc pfindex
 bne RowSetupBody ; six indices, no wrap
RowsDoneAfterSync:
 lda title
 beq FirstFast
 ; First bottom-border scanline is the WSYNC already taken by NextRow. All legal exits Y=$ff.
 iny
BottomBorder:
 lda #0
 sta GRP0
 sta GRP1
 lda BottomPF0,y
 sta PF0
 lda BottomPF1,y
 and BottomLMask
 sta PF1
BottomPF2Part:
 lda BottomPF2,y
 sta PF2
 lda BottomPF1,y
 and BottomRMask
 sta PF1
 jmp BottomLatchTail
BottomEndSync:
 sta WSYNC
 bne BottomBorder
 lda #2
 sta VBLANK
 lda #0
 sta PF0
 sta PF1
 sta PF2
 sta GRP0
 sta GRP1
 lda #27
 sta TIM64T
 jmp $ffb0
OverscanWait:
 jmp $ffc6
FirstFast:
 lda #$10
 sta.w PF0
 lda #$04
 and BottomLMask
 sta PF1
 ldy #0
 sty GRP0
 sty GRP1
 jmp BottomPF2Part
 align 16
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
VTimers: byte 28,43,28,43,43,28,43,28,43
ActBySlot: byte 0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,2
ActBG: byte $b2,$72,$a2
 IF DAMAGE
ActWarnBG: byte $44,$34,$84
 ENDIF
; Legacy constant tables retained for byte identity; active field uses ColorProfile*.
ActOwl: byte $0e,$0e,$0c
CodaBG: byte $a2,$82,$02,$00
; Legacy coda PF constants retained; active coda uses ColorProfile*.
CodaOwl: byte $0e,$0a,$04,$00
RenderEnd:
SidePF: byte $10,$10,$30,$70,$30,$30,$10,$10,$10,$30,$30,$70,$f0,$f0,$70,$70,$30,$30,$70,$f0,$70,$70,$30,$30,$70,$30,$30,$10,$10,$10
BorderPF0: byte $30,$30,$70,$70,$70,$f0,$70,$70,$f0,$f0
BottomPF0: byte $10,$30,$30,$70,$70,$70,$f0,$70,$f0,$f0
BorderPF1: byte $00,$04,$04,$4e,$4e,$ee,$ff,$ee,$ff,$ff
BottomPF1: byte $04,$04,$0e,$0e,$4e,$5f,$ee,$ee,$ff,$ff
BorderPF2: byte $00,$00,$40,$40,$e4,$e4,$ee,$fe,$ff,$ff
BottomPF2: byte $00,$00,$04,$04,$0e,$4e,$4e,$ff,$ff,$ff

 include "terrain_g.inc"
 include "sprites_g.inc"
 include "uc_pfbase.inc"

KernelStone2Start:
 lda (optr),y
KernelStone2:
 sta WSYNC
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 lda Gray
 sta.w COLUPF
 lda (PFRight1Ptr),y
 nop
 stx COLUPF
 sta.w PF2
 lda (PFRight2Ptr),y
 sta PF1
 dey
 bmi KernelStone2Done
 lda (optr),y
 jmp KernelStone2
KernelStone2Done:
 jmp NextRow
KernelStone3Start:
 lda (optr),y
KernelStone3:
 sta WSYNC
 sta GRP0
 lda SidePF,y
 sta PF0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 lda Gray
 sta COLUPF
 lda (PFRight1Ptr),y
 sta PF2
 lda #0
 stx COLUPF
 sta PF1
 dey
 bmi KernelStone3Done
 lda (optr),y
 jmp KernelStone3
KernelStone3Done:
 jmp NextRow
KernelStone3aStart:
 lda (optr),y
KernelStone3a:
 sta WSYNC
 sta GRP0
 lda SidePF,y
 sta PF0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 lda #0
 nop
 bit Green
 stx COLUPF
 sta.w PF2
 lda #0
 sta PF1
 lda Green
 sta COLUPF
 dey
 bmi KernelStone3aDone
 lda (optr),y
 jmp KernelStone3a
KernelStone3aDone:
 jmp NextRow
KernelStone4Start:
 lda (optr),y
KernelStone4:
 sta WSYNC
 sta GRP0
 lda SidePF,y
 sta PF0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 lda Gray
 sta COLUPF
 lda (PFRight1Ptr),y
 sta PF2
 lda (PFRight2Ptr),y
 sta PF1
 stx COLUPF
 dey
 bmi KernelStone4Done
 lda (optr),y
 jmp KernelStone4
KernelStone4Done:
 jmp NextRow
KernelStone6Start:
KernelStone6:
 sta WSYNC
 lda (optr),y
 sta GRP0
 lda (hptr),y
 sta GRP1
 lda (PFLeft1Ptr),y
 sta PF1
 lda (PFLeft2Ptr),y
 sta PF2
 lda (PFRight1Ptr),y
 and attempt
 bit attempt
 nop
 sta PF2
 lda (PFRight2Ptr),y
 sta PF1
 stx COLUPF
 lda Green
 sta.w COLUPF
 dey
 bpl KernelStone6
 jmp NextRow
GreenByProfile: byte $c6,$c6,$c4,$c6,$c6,$c4,$c4,$c2,$c2,0
GrayByProfile: byte 8,8,6,10,10,8,14,8,2,0
StoneRowsG1:
 byte $00,$03,$03,$02,$03,$00,$05,$02,$02,$01,$03,$03,$04,$02,$03,$03
StoneKernelLo:
 byte <KernelStone3Start,<KernelStone6Start,<KernelStone4Start,<KernelStone4Start,<KernelStone2Start,<KernelStone6Start,<KernelStone6Start,<KernelStone2Start,<KernelStone3Start,<KernelStone3Start,<KernelStone3Start,<KernelStone6Start,<KernelStone4Start,<KernelStone4Start,<KernelStone3Start,<KernelStone3Start
StoneKernelHi:
 byte >KernelStone3Start,>KernelStone4Start,>KernelStone6Start,>KernelStone4Start,>KernelStone2Start,>KernelStone6Start,>KernelStone6Start,>KernelStone2Start,>KernelStone3Start,>KernelStone3Start,>KernelStone3Start,>KernelStone6Start,>KernelStone4Start,>KernelStone4Start,>KernelStone3Start,>KernelStone3Start
StoneUsesGrayX:
 byte 0,$01,$00,$00,$00,$01,$01,$00,$00,$00,$00,$01,$00,$00,$00,0
 include "rupture.inc"

OriginalDataEnd:
 if ((<*)+156)>256
 align 256
 endif
 ds 32,0
DeathFragmentThin:
 byte $00,$00,$00,$00,$00,$00,$00,$40,$08,$14,$02,$11,$28,$50,$a8,$44,$aa,$14,$20,$10,$2a,$04,$20,$00,$00,$00,$00,$00,$00,$00
 ds 32,0
DeathFragmentVanish:
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$08,$02,$11,$08,$22,$00,$08,$22,$10,$00,$20,$10,$08,$20,$00,$00,$00,$00,$00,$00,$00
 ds 28,0
DataEndC:
; Low bit preserves original stone classification; 2 selects old crossed-page nonstone entry.
HazardStone:
 byte $00,$02,$01,$00,$00,$00,$00,$00,$00,$00,$00,$00,$01,$00,$01,0
TopLByEvent: byte $ff,$ff,$0f,$ff,$ff,$0f,$ff,$ff,$c3,$c3,$c3,$ff,$ff,$3c,$81,$ff
TopRByEvent: byte $ff,$ff,$ff,$33,$ff,$ff,$ff,$33,$ff,$ff,$ff,$f3,$0f,$81,$e7,$ff
BottomLByEvent: byte $ff,$ff,$ff,$ff,$f7,$f7,$0f,$0f,$ff,$cf,$ff,$c3,$33,$c3,$18,$ff
BottomRByEvent: byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$f3,$ff,$3f,$3c,$ff,$ff,$0f,$81,$ff

UnseenActive:
 ldx map
 lda UnseenProtectedRestoreBits,x
 ldy effectTimer
 bne UnseenLatchValue
 lda BottomLByEvent,x ; cosmetic-only phase: exact left PF1 bit7, not old short-event latch
UnseenLatchValue:
 sta RupturePhase ; dead after Position; reference PF1 latch high bit
 lda contactTimer
 ora deathTimer
 ora won
 bne UnseenProtected
 lda eventFlags
 and #2
 beq FryAlt
 cpy #7
 bcc UnseenDone
FryAlt:
 bit presencePhase
 bpl UnseenNormal
 cpx #12
 bcc UnseenNormal
 lda UnseenAltIndex-12,x
 beq UnseenNormal
 sta pfindex
UnseenNormal:
 clc
 byte $24 ; BIT-zp skips the SEC byte; preserves C, no write, same 3 cycles
UnseenProtected:
 sec
UnseenMasks:
 lda TopLByEvent,x
 sta TopLMask
 lda TopRByEvent,x
 sta TopRMask
 lda BottomLByEvent,x
 sta BottomLMask
 lda BottomRByEvent,x
 sta BottomRMask
 bcc UnseenDone
 lda UnseenProtectedRestoreBits,x
 ldy #$ff
 ldx #3
UnseenRestore:
 lsr
 bcc UnseenSkip
 sty TopLMask,x
UnseenSkip:
 dex
 bpl UnseenRestore
UnseenDone:
 rts
BottomLatchTail:
 iny
 cpy #7
 bcc BottomLatchEarly ; Y=1..6: previous bit7 zero, Z clear
 cpy #10
 beq BottomLatchEarly ; final line: Z set, old exit
 lda BottomPF1-1,y
 and RupturePhase
 bit RupturePhase
 sta PF1 ; after last right PF1 color clock
 sta WSYNC
 jmp BottomBorder ; same 3 cycles as original taken BNE
BottomLatchEarly:
 jmp BottomEndSync ; Z preserved; original WSYNC and BNE
; Only maps with old PFRight1Lo+index page crossing select this path.
; ENAM0/1 write one CPU cycle later; extra JMP before WSYNC is invisible.
Rupture0StartLate:
 lda #$72
 sta.w ENAM0
 sta ENAM1
 jmp Rupture0StartSync
WaitTimer:
 lda INTIM
 bne WaitTimer
 sta WSYNC
 jmp FrameStart
DataEnd:
 if * > $ff90
 err
 endif
 org $3f90
 rorg $ff90
 bit $fff8
 org $3f93
 rorg $ff93
UCRows147:
 byte $10,$5a,$03,$00,$0b,$01
 org $3f99
 rorg $ff99
 jmp VBlankContinue
 org $3f9c
 rorg $ff9c
UCRows156:
 byte $2f,$33,$0e,$00,$2f,$0e,$5b,$33,$13,$00,$0b,$04,$5c,$5c,$0b,$00
 byte $2f,$5d
 org $3fb0
 rorg $ffb0
 bit $fff7
 jmp $f000
 org $3fb6
 rorg $ffb6
UCRows182:
 byte $0c,$04,$5c,$00,$0b,$04,$5e,$12,$04,$00,$0a,$33
 org $3fc3
 rorg $ffc3
 jmp $f003
 org $3fc6
 rorg $ffc6
 bit $fff6
 org $3fcc
 rorg $ffcc
 jmp FrameStart
 org $3fd3
 rorg $ffd3
 jmp WaitTimer
 org $3fd6
 rorg $ffd6
UCPFOffsets: byte $93,$9c,$a2,$a8,$b6,$bc,$e6,$ec
 org $3fe0
 rorg $ffe0
 bit $fff9
 jmp $f000
 org $3fe6
 rorg $ffe6
UCRows230:
 byte $04,$5f,$0a,$00,$2f,$2f,$0e,$78,$03,$00,$13,$79
 org $3ffc
 rorg $fffc
 word $ffe0,$ffe0
