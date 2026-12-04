; MELLANRUM: SKOGEN SOM LYSSNAR - MEL-057 V6.2 FIELD2 candidate
; Atari 2600 / 6507 / DASM 2.20+, F6 16 KiB NTSC bank 3 (runtime kernel).
; Issue26: bank0/1/2 are ACT I/II/III score engines + 5x768 live soundtrack bytes each.
; FIELD2 campaign; legacy FRI engine and 3 original score banks. Hardware unverified.
        processor 6502
VSYNC   = $00
VBLANK  = $01
WSYNC   = $02
NUSIZ0  = $04
NUSIZ1  = $05
COLUP0  = $06
COLUP1  = $07
COLUPF  = $08
COLUBK  = $09
CTRLPF  = $0A
REFP0   = $0B
PF0     = $0D
PF1     = $0E
PF2     = $0F
RESP0   = $10
RESBL   = $14
ENAM1   = $1E
AUDC0   = $15
AUDC1   = $16
AUDF0   = $17
AUDF1   = $18
AUDV0   = $19
AUDV1   = $1A
GRP0    = $1B
GRP1    = $1C
ENAM0   = $1D
ENABL   = $1F
HMP0    = $20
HMOVE   = $2A
HMCLR   = $2B
SWCHA   = $0280
SWCHB   = $0282
INTIM   = $0284
TIM64T  = $0296
INPT4   = $0C

        SEG.U variables
        ORG $80
pfbuf       ds 32       ; 8 rows x upper/lower x PF1/PF2
owlRenderScratch ds 16   ; render-only split U3 buffer; initialized by bank1 before split reads
mapRows     ds 8        ; current collision bits, 5 left-hand columns each
mode        ds 1        ; 0 title, 1 campaign, 2 room done, 3 coda, 4 free forest
room        ds 1        ; 0..14, original I-01..III-05
act         ds 1
renderDir   ds 1        ; last successful owl movement, initialized on LoadRoom
owlX        ds 1
owlY        ds 1
owlDir      ds 1
stoneX      ds 1
stoneY      ds 1
exitX       ds 1
exitY       ds 1
polarity    ds 1
phase       ds 1
phaseAge    ds 1
beat        ds 1
beatFrames  ds 1
introFrames ds 1
waitFrames  ds 1
musicPage   ds 1        ; independent high music page mod 25, low phase is soundStep
codaLo      = waitFrames ; mode 3 exclusively: countdown aliases dead win timer
codaHi      ds 1
cursorX     ds 1
cursorY     ds 1
moveDir     ds 1
moveWait    ds 1
prevFire    ds 1
prevSelect  ds 1
pending     ds 1        ; campaign 0 none 1 tree 2 stone 3 WAIT
pendingKey  ds 1        ; reflected group index, 0..39
usedFire    ds 1        ; one accepted FIRE/beat
ackFrames   ds 1        ; cursor feedback timer
ackType     ds 1        ; 0 normal, 1 accepted, 2 denied, 3 intercepted
slot0Key    ds 1        ; FF = empty
slot0Due    ds 1
slot1Key    ds 1
slot1Due    ds 1
presence    ds 1        ; 0 normal,1 warning,2 active,3 release
presenceEnd ds 1        ; campaign n=0 dormant / 1 warning / 2 complete
intercepted ds 1        ; campaign field-active visual pulse, FRI unused
candidateX  ds 1
candidateY  ds 1
candidateD  ds 1
attempt     ds 1
workKey     ds 1
workX       ds 1
workY       ds 1
pfIndex     ds 1
rowIndex    ds 1
sprite0Ptr  ds 2
sprite1Ptr  ds 2
mapPtr      ds 2
pfPtr       ds 2
moveTemp    ds 1
soundStep   ds 1
shadowOn    ds 1        ; render-only: 0 normal / 1 warning / 2 active
fireX       ds 1        ; visible cursor column captured on FIRE edge
fireY       ds 1        ; visible cursor row captured on FIRE edge
markerPtr   ds 2        ; active playfield M0+BL two-stroke glyph pointer

        SEG code
        ORG $F000
Reset:
        sei
        cld
        ldx #$FF
        txs
        lda #0
        ldx #$7F
ClearRAM:
        sta $80,x
        dex
        bpl ClearRAM
        lda #$FF
        sta moveDir
        sta slot0Key
        sta slot1Key
        lda #0
        sta mode
        sta prevFire
        sta prevSelect
        lda #1
        sta CTRLPF           ; reflect 20 PF left bits
        lda #0
        sta NUSIZ0
        sta REFP0
        lda #$04
        sta NUSIZ1       ; two far-separated S3 symbols, x=71 and x=135
        lda #0
        sta ENAM1        ; M1 must remain OFF (NUSIZ1 would ghost M1)
        sta GRP0
        sta GRP1
        sta ENAM0
        sta ENABL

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
        jsr ReadInput
        jsr GameFrame
        jsr SetColorsSound
        jsr SetShadowVisibility
        jsr PrepareOwlFrame
        jsr PlaceObjects
        jsr MirrorPrepare
        bcs RenderFRI
        nop
        nop
WaitVBlank:
        lda INTIM
        bne WaitVBlank
        sta WSYNC
        lda #0
        sta VBLANK
        lda mode
        beq RenderTitle
        lda beat
        pha
        jsr RenderPlay
        pla
        sta beat
        jmp EndVisible
RenderFRI:
        jsr FRIEntry
        jmp WaitOverscan
RenderTitle:
        jsr TitleTimingPad
EndVisible:
        lda #2
        sta VBLANK
        lda #35
        sta TIM64T
        jsr FRIEntry         ; restore map and prefetch next ACT II controls in bank1
        nop
        nop
        nop
        nop
WaitOverscan:
        lda INTIM
        bne WaitOverscan
        sta WSYNC
        sta WSYNC         ; NTSC raster correction: verified native Gopher 262, see #12
        jmp Frame

; Console RESET returns title. SELECT restarts active room, never selects a mode.
; LEFT physical Difficulty A/B is latched exclusively when FIRE starts title.
ReadInput:
        lda SWCHB
        and #1
        bne NotReset
        lda #0
        sta mode
        sta pending
        lda INPT4
        bmi ResetReleased
        lda #1
        bne ResetLatch
ResetReleased:
        lda #0
ResetLatch:
        sta prevFire
        rts
NotReset:
        lda SWCHB
        and #2
        bne SelectReleased
        lda prevSelect
        bne AfterSelect
        lda #1
        sta prevSelect
        lda mode
        beq SelectPollLatch ; SELECT priority also on title/coda
        cmp #3
        beq SelectPollLatch
        jsr SelectReload
SelectPollLatch:
        lda INPT4
        bmi SelectFireUp
        lda #1
        bne SelectLatch
SelectFireUp:
        lda #0
SelectLatch:
        sta prevFire
        rts
SelectReleased:
        lda #0
        sta prevSelect
AfterSelect:
        lda INPT4
        bmi FireReleased
        lda prevFire
        bne ReadMovement
        lda #1
        sta prevFire
        lda mode
        beq StartMode
        cmp #2
        beq InputDone
        cmp #3
        beq InputDone
        cmp #4
        beq FreeForestFire
        jmp LatchFire
        ; FIRE selects the cursor that was on-screen BEFORE this input poll.
InputDone:
        rts
FreeForestFire:
        ; Distinct free installation: FIRE modulates shadow and TIA score,
        ; but MUST NEVER queue the campaign's stone or tree edit.
        lda cursorX
        sta fireX
        lda cursorY
        sta fireY
        lda #3
        sta ackType
        lda #18
        sta ackFrames
        rts
FireReleased:
        lda #0
        sta prevFire
        jmp ReadMovement
StartMode:
        lda SWCHB
        and #$40           ; LEFT Difficulty B (0) = campaign, A (1) = free forest
        beq StartCampaign  ; read ONCE at FIRE; game mode is latched
        lda #4
        sta mode
        lda soundStep
        and #3              ; deterministic title-frame seed: four original Act III forests
        clc
        adc #10
        sta room
        jsr LoadRoom
        rts                 ; display spawn marker before any movement
StartCampaign:
        lda #0
        sta room
        lda #1
        sta mode
        jsr LoadRoom
        rts                 ; title FIRE is not also a move command
AdvanceRoom:
        lda room
        cmp #14
        beq StartCoda
        inc room
        lda #1
        sta mode
        jmp LoadRoom
StartCoda:
        lda #$FF
        sta slot0Key
        lda #0
        sta presenceEnd
        lda #3
        sta mode
        lda #$D0         ; 720 frames = $02D0
        sta codaLo
        lda #2
        sta codaHi
        rts

; Joystick input: UP > LEFT > DOWN > RIGHT, no diagonal.
ReadMovement:
        lda mode
        cmp #1
        bne CheckFreeMovement
        beq ReadStick
CheckFreeMovement:
        cmp #4
        beq ReadStick
        rts
ReadStick:
        lda #$FF
        sta moveTemp
        lda SWCHA
        and #$10
        bne TryLeft
        lda #3
        sta moveTemp
        jmp StickChosen
TryLeft:
        lda SWCHA
        and #$40
        bne TryDown
        lda #2
        sta moveTemp
        jmp StickChosen
TryDown:
        lda SWCHA
        and #$20
        bne TryRight
        lda #1
        sta moveTemp
        jmp StickChosen
TryRight:
        lda SWCHA
        and #$80
        bne StickChosen
        lda #0
        sta moveTemp
StickChosen:
        lda moveTemp
        cmp #$FF
        bne StickActive
        sta moveDir
        lda #0
        sta moveWait
        rts
StickActive:
        cmp moveDir
        beq StickHeld
        sta moveDir
        lda #11            ; campaign first repeat after 12 frames, held repeat 4
        ldx mode
        cpx #4
        bne SaveRepeat
        lda #12
SaveRepeat:
        sta moveWait
        jmp DoCursorMove
StickHeld:
        lda moveWait
        beq StickRepeat
        dec moveWait
        rts
StickRepeat:
        lda #3
        ldx mode
        cpx #4
        bne SaveHeldRepeat
        lda #6
SaveHeldRepeat:
        sta moveWait
DoCursorMove:
        ldx moveDir
        lda cursorX
        clc
        adc DeltaX,x
        cmp #10
        bcs MoveY
        sta cursorX
MoveY:
        lda cursorY
        clc
        adc DeltaY,x
        cmp #8
        bcs MoveDone
        sta cursorY
MoveDone:
        rts

; Input edge is latched with the cursor location from the actual video frame.
; One latch maximum per owl step; processing is BEFORE echoes/phase/motion.
LatchFire:
        lda cursorX
        sta fireX
        beq FireDenied
        cmp #9
        beq FireDenied
        lda cursorY
        sta fireY
        beq FireDenied
        cmp #7
        beq FireDenied
        cmp stoneY
        bne V6NotStone
        lda cursorX
        cmp stoneX
        beq V6Stone
V6NotStone:
        lda cursorX
        cmp exitX
        bne V6NotExit
        lda cursorY
        cmp exitY
        beq FireDenied
V6NotExit:
        lda cursorX
        cmp owlX
        bne V6Classify
        lda cursorY
        cmp owlY
        beq FireDenied
V6Classify:
        lda cursorY
        asl
        asl
        asl
        asl
        ora cursorX
        cmp slot0Key
        beq FireDenied
        ldx cursorX
        lda MirrorX,x
        tax
        ldy cursorY
        lda mapRows,y
        and BitMask,x
        beq FireDenied
        lda #9
        sec
        sbc cursorX
        sta pendingKey
        lda cursorY
        asl
        asl
        asl
        asl
        ora pendingKey
        sta pendingKey
AutoTree:
        lda #1
        bne V6Pending
V6Stone:
        lda #2
        bne V6Pending
V6Pending:
        sta pending
        rts
FireDenied:
        lda #2
        sta ackType
        lda #18
        sta ackFrames
        rts

GameFrame:
        lda ackFrames
        beq NoAckDecay
        dec ackFrames
NoAckDecay:
        lda mode
        cmp #3
        bne NotCoda
        lda codaLo
        bne CodaLow
        dec codaHi
CodaLow:
        dec codaLo
        lda codaHi
        bne CodaNoFlip
        lda codaLo
        cmp #$F0
        bne CodaNoFlip
        lda presenceEnd
        bne CodaNoFlip
        inc presenceEnd
        lda polarity
        eor #1
        sta polarity
CodaNoFlip:
        lda codaLo
        ora codaHi
        bne GameFrameDone
        lda #0
        sta mode
        rts
NotCoda:
        cmp #2
        bne NotSolved
        lda introFrames
        beq WinNoInterp
        dec introFrames
WinNoInterp:
        dec waitFrames
        bne GameFrameDone
        jmp AdvanceRoom
NotSolved:
        cmp #1
        bne CheckLegacyMode
        lda introFrames
        beq AutoNoInterp
        dec introFrames
AutoNoInterp:
        lda pending
        beq AutoClock
        jsr CampaignEdit
AutoClock:
        dec beatFrames
        bne GameFrameDone
        lda #48
        sta beatFrames
        jmp CampaignTick
CheckLegacyMode:
        cmp #4
        bne GameFrameDone
        lda introFrames
        beq CountBeat
        dec introFrames
        bne GameFrameDone
        jsr BeatTick
        lda #72
        sta beatFrames
        rts
CountBeat:
        dec beatFrames
        bne GameFrameDone
        jsr BeatTick
        lda #72
        sta beatFrames
GameFrameDone:
        rts

LoadRoom:
        lda #0
        sta phase
        sta phaseAge
        sta beat
        sta pending
        sta usedFire
        sta ackFrames
        sta waitFrames
        sta ackType
        sta presence
        sta presenceEnd
        sta intercepted
        sta moveWait
        sta slot0Due
        sta introFrames
        lda #$FF
        sta slot0Key
        sta slot1Key
        sta moveDir
        ldx room
        lda mode
        cmp #4
        beq LoadLegacy
        lda #72
        sta beatFrames
        bne LoadMeta
LoadLegacy:
        lda #108
        sta introFrames
        lda #72
        sta beatFrames
        txa
        clc
        adc #5
        tax
LoadMeta:
        lda #1
        sta owlX
        sta cursorX
        lda #4
        sta stoneX
        lda #8
        sta exitX
        lda RoomMetaA,x
        pha
        and #7
        sta owlY
        sta cursorY
        pla
        lsr
        lsr
        lsr
        pha
        and #7
        sta stoneY
        pla
        lsr
        lsr
        lsr
        sta polarity
        lda RoomMetaB,x
        pha
        and #7
        sta exitY
        pla
        lsr
        lsr
        lsr
        pha
        and #3
        sta owlDir
        sta renderDir
        pla
        and #$1C
        sta workY
        lda #1
        cpx #5
        bcc AutoAct
        lda #2
        cpx #10
        bcc AutoAct
        lda #3
AutoAct:
        sta act
        cmp #3
        bne NoAutoPresence
        lda mode
        cmp #4
        bne AutoPresenceLoaded
NoAutoPresence:
        lda #2
        sta presenceEnd
AutoPresenceLoaded:
        txa
        stx workX
        asl
        adc workX
        adc #<RoomData0
        sta mapPtr
        lda #>RoomData0
        adc #0
        sta mapPtr+1
        lda workY
        sta workX           ; room's four exact crown masks
        lda #$1F
        sta mapRows
        sta mapRows+7
        lda #4
        sta pfIndex
        ldy #1
CopyMap:
        sty rowIndex
        tya
        lsr
        tay
        lda (mapPtr),y
        bcs PackedLow
        dey
        lda (mapPtr),y
        lsr
        lsr
        lsr
        lsr
PackedLow:
        and #15
        sta slot1Due
        asl
        ora #1
        ldy rowIndex
        sta mapRows,y
        lsr
        and #3
        tay
        ldx pfIndex
        jsr GameFrameDone ; 12-cycle padding, no RAM access other than call stack
        lda LowerPair1,y
        sta pfbuf+2,x
        lda slot1Due
        lsr
        lsr
        tay
        lda LowerPair2,y
        sta pfbuf+3,x
        ldx workX
        lda #0
        lsr slot1Due
        bcc CopyNo1
        ora RoomCrownMasks,x
CopyNo1:
        lsr slot1Due
        bcc CopyNo2
        ora RoomCrownMasks+1,x
CopyNo2:
        ldy pfIndex
        sta pfbuf,y
        lda #0
        lsr slot1Due
        bcc CopyNo3
        ora RoomCrownMasks+2,x
CopyNo3:
        lsr slot1Due
        bcc CopyNo4
        ora RoomCrownMasks+3,x
CopyNo4:
        sta pfbuf+1,y
        tya
        clc
        adc #4
        sta pfIndex
        ldy rowIndex
        iny
        cpy #7
        bne CopyMap
        ldy #3
CopyPFTop:
        lda CommonTopPF,y
        sta pfbuf,y
        sta pfbuf+28,y
        dey
        bpl CopyPFTop
        jmp PFLoadPad

; x/y -> original mirrored key. Call depth <=4. A=key.
OwlKey:
        lda owlY
        asl
        asl
        asl
        asl
        ora owlX
        rts
CampaignEdit:
        lda pending
        cmp #1
        bne V6OtherAction
        jsr OwlKey
        cmp slot0Key
        beq AutoEditDenied
        lda introFrames
        beq V6Restore
        lda intercepted
        cmp slot0Key
        bne V6Restore
AutoEditDenied:
        lda #0
        sta pending
        jmp FireDenied
V6Restore:
        lda pendingKey
        cmp slot0Key
        bne V6Open
        lda #$FF
        sta slot0Key
        lda #0
        sta slot0Due
        beq V6ActionDone
V6Open:
        sta slot0Key
        lda act
        cmp #1
        beq V6ActionDone
        lda #5
        sta slot0Due
        bne V6ActionDone
V6OtherAction:
        lda polarity
        eor #1
        sta polarity
V6ActionDone:
        lda pending
        sta usedFire
        lda #0
        sta pending
        lda #1
        sta ackType
        lda #18
        sta ackFrames
        rts
CampaignTick:
        lda #0
        sta presence
        lda #3
        sta usedFire
        lda presenceEnd
        cmp #1
        bne V6TryMove
        inc presenceEnd
        lda #2
        sta presence
        lda #3
        sta ackType
        lda #18
        sta ackFrames
        lda polarity
        eor #1
        sta polarity
        lda #7
        sta usedFire
V6TryMove:
        jsr OwlKey
        sta intercepted
        jsr FieldMove
        lda owlX
        cmp exitX
        bne V6NotWon
        lda owlY
        cmp exitY
        bne V6NotWon
        lda #2
        sta mode
        lda #72
        sta waitFrames
        rts
V6NotWon:
        lda presenceEnd
        bne V6Echo
        lda owlX
        cmp stoneX
        bne V6Echo
        lda owlY
        cmp stoneY
        bne V6Echo
        inc presenceEnd
        lda #1
        sta presence
V6Echo:
        lda act
        cmp #1
        beq V6TurnDone
        lda slot0Key
        cmp #$FF
        beq V6TurnDone
        lda slot0Due
        beq V6Regrow
        dec slot0Due
        bne V6TurnDone
V6Regrow:
        jsr OwlKey
        cmp slot0Key
        beq V6TurnDone
        lda introFrames
        beq AutoRegrowSafe
        lda intercepted
        cmp slot0Key
        beq V6TurnDone
AutoRegrowSafe:
        jmp RegrowEvent
V6TurnDone:
        jmp CampaignHUD

; pre-move Manhattan sign mask. slot1Due is campaign scratch only.
FieldMove:
        ; Red seeks the stone; blue release seeks the visible exit.
        ; Same four-way collision and detour priority, no teleportation.
        lda polarity
        asl
        tax
        lda #0
        sta attempt
        sta slot1Due
        lda owlX
        cmp stoneX,x       ; contiguous stoneX/Y, exitX/Y
        beq FieldY
        lda #1
        bcc FieldXDone
        lda #4
FieldXDone:
        sta slot1Due
FieldY:
        lda owlY
        cmp stoneY,x
        beq FieldDistance
        lda #2
        bcc FieldYDone
        lda #8
FieldYDone:
        ora slot1Due
        sta slot1Due
FieldDistance:
        lda slot1Due
        bne FieldLoop
        jmp MagneticHold
FieldLoop:
        lda attempt
        and #3
        tax
        lda owlDir
        clc
        adc TurnOffset,x
        and #3
        sta candidateD
        tax
        lda BitMask,x
        and slot1Due
        beq FieldNext
        lda owlX
        clc
        adc DeltaX,x
        sta candidateX
        lda owlY
        clc
        adc DeltaY,x
        sta candidateY
        ; physical opening checked before mirrored base mask.
        lda candidateY
        asl
        asl
        asl
        asl
        ora candidateX
        cmp slot0Key
        beq FieldAllowed
        ldx candidateX
        lda MirrorX,x
        tax
        ldy candidateY
        lda mapRows,y
        and BitMask,x
        bne FieldNext
FieldAllowed:
        lda candidateX
        sta owlX
        lda candidateY
        sta owlY
        lda candidateD
        sta owlDir
        sta renderDir
        jmp MoveEvent
FieldNext:
        inc attempt
        lda attempt
        cmp #4
        bne FieldCheckEnd
        lda slot1Due
        eor #15
        sta slot1Due
FieldCheckEnd:
        lda attempt
        cmp #8
        bcc FieldLoop
FieldDone:
        jmp BlockEvent

BeatTick:
        jsr V6CosmeticPhase
        ; FRI only. Banked phase helper costs 11 cycles more than PFRT.
        ; MoveOwl/PassableCandidate do not read usedFire or beat.
        ; Tail-call saves 9 cycles, skip redundant LDA #0 saves 2.
        lda #0
        sta usedFire
        inc beat
        jmp MoveOwlZero
        nop                 ; preserve all following PCs

PassableCandidate:
        lda candidateX
        cmp stoneX
        bne TryExitOverride
        lda candidateY
        cmp stoneY
        beq PassYes
TryExitOverride:
        lda candidateX
        cmp exitX
        bne CheckTreeCell
        lda candidateY
        cmp exitY
        beq PassYes
CheckTreeCell:
        lda candidateX
        cmp #5
        bcc CandidateLeft
        eor #$FF
        clc
        adc #10
CandidateLeft:
        tax
        ldy candidateY
        lda mapRows,y
        and BitMask,x
        beq IsBaseClear
        lda phase
        bne PassYes
        jmp PassNo
IsBaseClear:
        lda phase
        beq PassYes
        ; Issue #21: no invisible marker hover collision override.
        ; Only a deliberate FIRE edit can open a mutable tree.
PassNo:
        clc
        rts
PassYes:
        sec
        rts

MoveOwl:
        lda #0
MoveOwlZero:
        sta attempt
TryOwlDirection:
        ldx attempt
        lda owlDir
        clc
        adc TurnOffset,x
        and #3
        sta candidateD
        tax
        lda owlX
        clc
        adc DeltaX,x
        cmp #10
        bcs OwlTryNext
        sta candidateX
        lda owlY
        clc
        adc DeltaY,x
        cmp #8
        bcs OwlTryNext
        sta candidateY
        jsr PassableCandidate
        bcc OwlTryNext
        ; On stone entry rotate future facing by +/- 90 degrees.
        lda owlX
        cmp stoneX
        bne UpdateOwlCell
        lda owlY
        cmp stoneY
        beq AlreadyOnStone
UpdateOwlCell:
        lda candidateX
        sta owlX
        lda candidateY
        sta owlY
        lda candidateD
        sta owlDir
        sta renderDir
        lda owlX
        cmp stoneX
        bne OwlNoExit
        lda owlY
        cmp stoneY
        bne OwlNoExit
        lda #1
        sta waitFrames      ; real owl has encountered the stone
        lda polarity
        beq RotateClockwise
        lda owlDir
        clc
        adc #3
        and #3
        sta owlDir
        jmp OwlNoExit
RotateClockwise:
        inc owlDir
        lda owlDir
        and #3
        sta owlDir
        jmp OwlNoExit
AlreadyOnStone:
        lda candidateX
        sta owlX
        lda candidateY
        sta owlY
        lda candidateD
        sta owlDir
        sta renderDir
        jmp OwlNoExit
OwlTryNext:
        inc attempt
        lda attempt
        cmp #4
        beq OwlNoExit
        jmp TryOwlDirection
OwlNoExit:
        rts
; Coarse/fine horizontal TIA positioning in VBLANK, four genuine TIA objects.
; X is TIA index: 0=P0 U3 owl, 1=P1 both S3 sigils, 2=M0 cursor; BL spare.
PlaceObjects:
        lda mode
        bne PlaceActive
        rts
PlaceActive:
        lda #$04
        sta NUSIZ1       ; two wide-separated P1 sprite copies
        lda owlX
        asl
        asl
        asl
        asl
        clc
        adc #4
        ldx mode
        cpx #3
        bcs AutoPositionDone
        ldx introFrames
        beq AutoPositionDone
        sta candidateX
        lda renderDir
        and #1
        beq AutoHorizontal
        lda candidateX
        bne AutoPositionDone
AutoHorizontal:
        txa
        lsr
        nop
        ldx renderDir
        cpx #2
        beq AutoWest
        eor #$FF
        sec
        bcs AutoAddOffset
AutoWest:
        clc
AutoAddOffset:
        adc candidateX
AutoPositionDone:
        ldx #0           ; P0 is original full 9-byte OWL bitmap
        jsr PositionOne
        lda stoneX
        asl
        asl
        asl
        asl
        clc
        adc #2           ; P1 S3 pixel footprint centered inside 16px cell
        ldx #1           ; P1 first symbol; second copy automatically x+64
        jsr PositionOne
        ; M0 at cell+0 and BL at cell+12 frame the full 16px cell.
        ; P1 S3 content is centered INSIDE the two rails, no pixel overshoot.
        lda cursorX
        asl
        asl
        asl
        asl
        clc
        adc #0
        ldx #2           ; M0 left rail, four physical pixels
        jsr PositionOne
        ; BOTH TIA rails belong to the LIVE pointer, never a pending target.
        ; A previously selected cell is indicated separately in the lower HUD.
        lda cursorX
        asl
        asl
        asl
        asl
        clc
        adc #12
        ldx #4           ; RESBL/HMBL: right rail or locked FIRE location
        jsr PositionOne
        lda #$20        ; NUSIZ0 missile width=4, owl P0 size unchanged
        sta NUSIZ0
        ; Current pointer and previous FIRE target are distinct concepts.
        ; A rejected new FIRE is displayed at the current pointer.
        ; A queued/committed action is only drawn on the in-scene pointer
        ; while the pointer still occupies the ORIGINAL fireX/fireY.
        ; Otherwise the old choice is shown by a separate HUD glyph.
        ldx #0
        lda ackFrames
        beq MarkerStyleChosen
MarkerAckActive:
        ldx ackType
        cpx #2           ; denial concerns the NEW attempted cursor cell
        beq MarkerStyleChosen
MarkerCheckFireXY:
        lda cursorX
        cmp fireX
        bne MarkerAtNewCell
        lda cursorY
        cmp fireY
        beq MarkerStyleChosen
MarkerAtNewCell:
        ldx #0           ; active pointer is neutral at a different cell
MarkerStyleChosen:
        lda CursorPlayLo,x
        sta candidateX       ; reuses non-kernel scratch, no new RIOT bytes
        sta WSYNC
        sta HMOVE
NoObjects:
        rts
NumDelayHelper:
        ldy #5
NumDelay:
        dey
        bne NumDelay
        lda #0
        sta PF1
        dec pfIndex
        lda pfIndex
        jmp NumberTail


; Issue32: eight evolving 256-frame pages = 34.1-second aural envelope.
; codaHi is free until actual mode 3 and reused for the coda countdown.
SetColorsSound:
        inc soundStep
        bne NoSlowCarry
        lda mode
        cmp #3
        beq NoSlowCarry
        inc codaHi
NoSlowCarry:
        lda mode
        cmp #3
        beq CodaColorsSound
        cmp #0
        beq TitleColors
        lda act
        clc
        adc phase
        tax
        lda PaletteBG,x
        sta COLUBK
        lda room
        and #$06
        eor PalettePF,x
        sta COLUPF
        lda PaletteOwl,x
        sta COLUP0
        lda PaletteGlyph,x
        sta COLUP1           ; approved exit amber on the same scanline
        jmp StonePaletteTail  ; shift source PC, retain original PF2 beam cycles
TitleColors:
        lda #$A0
        sta COLUBK
        lda #$B6
        sta COLUPF
        lda #$0E
        sta COLUP0
        lda #$26
        sta COLUP1
PlayScore:
        lda mode
        cmp #2
        beq Silence
        tax
        beq ChooseBank
        ldx act
        dex
ChooseBank:
        jsr $FF90
        ; Every eight 256f periods new silence/partial dissonance pattern.
        lda codaHi
        eor polarity       ; player stone decisions alter the long-form score
        eor phase          ; act III dissonance changes on phase inversion
        and #7
        cmp #5
        bne LongPhaseThree
        lda soundStep
        and #$80
        beq SoundDone
        lda #0
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        beq SoundDone
LongPhaseThree:
        cmp #3
        bne SoundDone
        lda #$1F
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
SoundDone:
        jmp EventSound
CodaColorsSound:
        jsr CodaPalette    ; genuine three-stage TIA palette transformation
        lda #$0E
        sta COLUP0
        lda #$26
        sta COLUP1
        sta workKey          ; original coda color retained for both P1 copies
        sta attempt
        jmp CodaSoundTail
Silence:
        lda #0
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        rts

 ; Render-only silhouette gate, 24 frames on / 40 frames off (~0.4 s glimpses).
 ; Active intrusion and early warning have different PF behavior; no collision writes.
SetShadowVisibility:
        lda #0
        sta shadowOn
        sta moveTemp       ; render-only mask frame offset 0/8/16; safe scratch
        lda mode
        cmp #3
        bne ShadowOnlyGame
        lda codaHi
        bne ShadowGateDone
        lda #2
        sta shadowOn
        lda codaLo
        and #$18
        sta moveTemp
        rts
ShadowOnlyGame:
        cmp #4
        bne ShadowCampaign
        ; Free-forest FIRE evokes negative space for 18 frames, no map edit.
        lda ackFrames
        beq ShadowGateDone
        lda #2
        sta shadowOn
        rts
ShadowCampaign:
        cmp #1
        bne ShadowGateDone
        lda presence
        cmp #1
        beq ShadowGateTime
        cmp #2
        bne ShadowGateDone
ShadowGateTime:
        sta shadowOn      ; 1 warning, 2 active: unchanged original roles
        lda soundStep
        and #$3F
        cmp #24
        bcs ShadowGateOff
        and #$18          ; 0/8/16 -> GRAPHICS Presence B0/B1/B2
        sta moveTemp
        rts
ShadowGateOff:
        lda #0
        sta shadowOn
ShadowGateDone:
        rts

; NTSC display: 16 top status lines, 8*20 gameplay rows, 16 bottom lines.
; Conifer crowns 10 lines, stems 10; P0/P1 use safe lower-band raster slots.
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
        lda #>BlankSprite
        sta sprite1Ptr+1
        sta pfPtr+1
        sta markerPtr+1
        lda #$60
        sta PF0
NextRow:
        sta WSYNC
        lda slot0Key
        bmi CommonMask
        lda mapRows+5
        cmp rowIndex
        bne CommonMask
        lda #0
        sta PF1
        sta PF2
        lda mapRows
        sta mapPtr
        lda mapRows+1
        sta mapPtr+1
        lda mapRows+2
        sta pendingKey
        lda mapRows+3
        sta beat
        lda mapRows+4
        sta moveTemp
        lda mapRows+6
        sta candidateD
        jmp MaskReady
CommonMask:
        ldy pfIndex
        lda pfbuf+2,y
        sta PF1
        sta pendingKey
        sta beat
        lda pfbuf+3,y
        sta PF2
        lda pfbuf,y
        sta mapPtr
        sta mapPtr+1
        lda #0
        sta moveTemp
        lda pfbuf+1,y
        ldx shadowOn
        beq CommonShadowDone
        ; workY is initial multiple of eight plus rowIndex.
        ; A already holds pfbuf+1,y, unchanged by LDX/BEQ.
        ldx candidateY
        and PresenceMask,x
CommonShadowDone:
        sta candidateD
MaskReady:
        sta WSYNC
        lda #$F0
        sta PF0
        lda moveTemp
        eor #1
        tax
        lda candidateD
        and NarrowMask,x
        sta workY
        lda rowIndex
        ora #8
        jsr SelectOwlBand
        ldy #7
        sta WSYNC
        lda workY
        sta PF1,x
        ldx moveTemp
        lda mapPtr
        and NarrowMask,x
        sta PF1,x
        lda (sprite0Ptr),y
        sta GRP0
        bit pfbuf
        bit pfbuf
        bit pfbuf
        lda mapPtr+1
        and NarrowMask,x
        sta PF1,x
        lda rowIndex
        cmp stoneY
        bne GateStoneBlank
        lda #<GlyphA
        bne GateStoneLow
GateStoneBlank:
        lda #<BlankSprite
GateStoneLow:
        sta sprite1Ptr
        ldy #6
        sta WSYNC
        ldx moveTemp
        lda mapPtr
        and NarrowMask,x
        sta PF1,x
        lda (sprite0Ptr),y
        sta GRP0
        lda rowIndex
        cmp exitY
        bne GateExitBlank
        lda #<GlyphB
        bne GateExitLow
GateExitBlank:
        lda #<BlankSprite
        nop
GateExitLow:
        sta pfPtr
        lda mapPtr+1
        and NarrowMask,x
        sta PF1,x
        ldy #5
        sta WSYNC
        ldx moveTemp
        lda mapPtr
        and NarrowMask,x
        sta PF1,x
        lda (sprite0Ptr),y
        sta GRP0
        lda rowIndex
        cmp cursorY
        bne GateMarkerBlank
        lda candidateX
        bne GateMarkerLow
GateMarkerBlank:
        lda #<BlankSprite
        bit pfbuf
GateMarkerLow:
        sta markerPtr
        lda mapPtr+1
        and NarrowMask,x
        sta PF1,x
        ldy #4
        sta WSYNC
        ldx moveTemp
        lda mapPtr
        and NarrowMask,x
        sta PF1,x
        lda (sprite0Ptr),y
        sta GRP0
        ldx #2
NarrowDelay:
        dex
        bne NarrowDelay
        ldx moveTemp
        nop
        lda mapPtr+1
        and NarrowMask,x
        sta PF1,x
        txa
        eor #1
        tax
        ldy #3
CrownLine:
        sta WSYNC
        lda candidateD
        sta PF1,x
        ldx moveTemp
        lda mapPtr
        sta PF1,x
        lda (sprite0Ptr),y
        sta GRP0
        ldx #2
WideDelay:
        dex
        bne WideDelay
        ldx moveTemp
        bit pfbuf
        lda mapPtr+1
        sta PF1,x
        dey
        bmi CrownDone
        txa
        eor #1
        tax
        bpl CrownLine
CrownDone:
        txa
        eor #1
        ora pfIndex
        tay
        lda pfbuf+2,y
        sta candidateD
        sta WSYNC
        lda #$60
        sta PF0
        ldx moveTemp
        lda #0
        sta GRP0
        sta PF1,x
        txa
        eor #1
        tax
        lda candidateD
        sta PF1,x
        lda slot1Due
        bmi CompactStemSplit
        cmp rowIndex
        bne CompactStemBlank
        lda workX
        bne CompactStemPtr
CompactStemBlank:
        lda #<BlankSprite
CompactStemPtr:
        sta sprite0Ptr
        lda #>BlankSprite
        sta sprite0Ptr+1
        bne CompactStemReady
CompactStemSplit:
        and #7
        cmp rowIndex
        bne CompactStemBlank
        lda #<owlRenderScratch+6
        sta sprite0Ptr
        lda #0
        sta sprite0Ptr+1
        lda owlRenderScratch+15
        sta GRP0
CompactStemReady:
        ldx moveTemp
        ldy #7
Stem13:
        sta WSYNC
        lda pendingKey
        sta PF1,x
        lda attempt
        sta COLUP1
        lda (sprite0Ptr),y
        sta GRP0
        lda (sprite1Ptr),y
        sta GRP1
        lda (markerPtr),y
        sta ENAM0
        lsr
        sta ENABL
        lda beat
        sta PF1,x
        lda workKey
        sta COLUP1
        lda (pfPtr),y
        sta GRP1
        dey
        bpl Stem13
StemLastFast:
        sta WSYNC
        lda #0
        sta GRP0
        sta GRP1
        sta ENAM0
        sta ENABL
        lda pendingKey
        sta PF1,x
        lda pfIndex
        clc
        adc #4
        sta pfIndex
        inc rowIndex
        lda rowIndex
        cmp #8
        beq AllRowsFinished
        lda beat
        sta PF1,x
        inc candidateY       ; after final PF write: do not delay the beam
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
DrawTitle:
        lda #0
        sta REFP0
        sta CTRLPF           ; no mirroring, distinct L/R PF halves
        sta GRP0
        sta GRP1
        sta ENABL
        sta ENAM0
        sta PF0
        sta PF1
        sta PF2
        ldx #32
TitleTop:
        sta WSYNC
        dex
        bne TitleTop
        ldy #0
        ldx #8
TitleGlyphLine:
        sta WSYNC
        lda TitleLeftPF0,y
        sta PF0
        lda TitleLeftPF1,y
        sta PF1
        lda TitleLeftPF2,y
        sta PF2
        nop
        nop
        nop
        nop
        lda TitleRightPF0,y
        sta PF0
        lda TitleRightPF1,y
        sta PF1
        lda TitleRightPF2,y
        sta PF2
        dex
        bne TitleGlyphLine
        iny
        cpy #7
        beq TitleGlyphDone
        ldx #8
        jmp TitleGlyphLine
TitleGlyphDone:
        lda #0
        sta PF0
        sta PF1
        sta PF2
        ; Three prior identical loops = exactly 103 blank scanlines.
        ; Fold them into one to pay for the new FRI visual response.
        ldx #103
TitleGap:
TitleBlankSelectionBand:
TitleBottom:
        sta WSYNC
        dex
        bne TitleBottom
        rts

; Two JMP tails, no additional JSR or RIOT RAM. This source placement
; restores original cross-page NoStemShadow timing during PF2 first line.
StonePaletteTail:
        jmp PoCStoneColor
CodaSoundTail:
        lda #$0C
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda #$1E
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda codaHi
        asl
        clc
        adc #1
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        lda #0
        sta $E0 ; displaced legacy audio write, cycle-matched scratch
        rts

; RenderPlay depth is one; this call adds at most one (2 total).
PrepareOwlFrame:
        lda owlY
        sta slot1Due
        lda mode
        cmp #3
        bcs OldWings
        lda renderDir
        and #1
        beq AutoWing
        jsr VerticalPrepBank
AutoWing:
        lda soundStep
        and #$18
        cmp #$18
        bne AutoWingIndex
        lda #8
AutoWingIndex:
        lsr
        tax
        jmp OwlFrameReady
OldWings:
        ; Hide the owl late in the coda before entering the raster kernel.
        ; Nonnegative sentinel never matches a crown or stem row.
        lda mode
        cmp #3
        bne LegacyWingIndex
        lda codaHi
        bne LegacyWingIndex
        lda codaLo
        bmi LegacyWingIndex
        lda #$10
        sta slot1Due
LegacyWingIndex:
        lda beatFrames
        ldx #0
        cmp #55
        bcc OwlFrameReady
        ldx #4
        cmp #61
        bcc OwlFrameReady
        cmp #67
        bcs OwlFrameReady
        ldx #8
OwlFrameReady:
        txa
        ora renderDir
        tax
        lda OwlFrameLo,x
        sta workX        ; preselected low byte, stable until next frame
        lda slot1Due
        bpl PrepDone
        lda workX
        sta sprite0Ptr
        lda #>OwlB0
        sta sprite0Ptr+1
        ldy #7
PrepSplitCopy:
        ldx SplitIndex,y
        lda (sprite0Ptr),y
        sta owlRenderScratch,x
        dey
        bpl PrepSplitCopy
PrepDone:
        rts
SplitIndex:
        dc.b 11,12,13,15,0,1,2,3

; EXPERIMENT: physical key and per-half mask for one exceptional row.
; mapRows borrowed only between MirrorPrepare and MirrorRestoreMap.
; mapPtr: crown left/right; pendingKey/beat: stem left/right; moveTemp: affected PF register.
MirrorPrepare:
        lda moveTemp
        sta candidateY
        lda mode
        cmp #3
        bcs MirrorPrepareDone
        cmp #1
        bcc MirrorPrepareDone
        clc                 ; mode 1/2 with empty slot must not enter FRI
        lda slot0Key
        bmi MirrorPrepareDone
        and #15
        tax
        lda MirrorX,x
        tax
        lda UpperPFOffset,x
        sta mapRows+4
        lda slot0Key
        lsr
        lsr
        lsr
        lsr
        sta mapRows+5
        asl
        asl
        clc
        adc mapRows+4
        tay
        lda pfbuf,y
        sta mapRows
        sta mapRows+1
        and MirrorClear,x
        pha
        lda pfbuf+2,y
        sta mapRows+2
        sta mapRows+3
        and MirrorClear,x
        tax
        lda slot0Key
        and #15
        cmp #5
        bcs MirrorRight
        stx mapRows+2
        pla
        sta mapRows
        jmp MirrorOther
MirrorRight:
        stx mapRows+3
        pla
        sta mapRows+1
MirrorOther:
        tya
        eor #1
        tay
        lda pfbuf,y
        sta mapRows+6
        clc
MirrorPrepareDone:
        rts
; restore immutable base map in overscan. No gameplay runs while borrowed.
TitleTimingPad:
        jsr DrawTitle
        rts
        ds $FBFE-*, $EA       ; preserve immutable data addresses
        include "rom/src/data.inc"

; Issue48: SELECT must not leave mode=2 (room won) after resetting the room.
; A is still mode from ReadInput's CMP #3. Tail jump retains old JSR depth.
; Placed in existing padding so every existing renderer/score PC stays fixed.
SelectReload:
        cmp #2
        bne SelectReloadRoom
        dec mode
SelectReloadRoom:
        jmp LoadRoom
SelectReloadEnd:

; Same RESP0 write cycle for columns 0..8; column 9 is 3 pixels earlier.
; C is preserved by DEX/BPL/LDY/JSR. Branch-to-next gives 3/2 cycles.
HUDCoarseDelay:
        dex
        bpl HUDCoarseDelay
        ldy #7
        bcc HUDCoarseEnd
HUDCoarseEnd:
        rts
HUDCoarseDelayEnd:

; V6.2 exact room crown-mask toggle, preserves the original crown families.
CampaignHUD:
        lda #$FF
        ldx slot0Due
        cpx #1
        bne CampaignHUDStore
        lda #0
CampaignHUDStore:
        sta slot1Key
        jmp V6CosmeticPhase
RoomCrownMasks:
        dc.b $E0,$0E,$07,$70,$E0,$06,$03,$30,$E0,$06,$03,$70,$E0,$0E,$07,$30,$E0,$06,$03,$60,$60,$06,$03,$30,$60,$0E,$07,$30,$C0,$0E,$03,$60
MagneticHold:
        lda #5
        bne SetMoveEvent
BlockEvent:
        lda #4
SetMoveEvent:
        ldx usedFire
        cpx #7
        bcs MoveEventDone
        sta usedFire
        rts
MoveEvent:
        lda #32
        sta introFrames
AutoVertical:
        lda attempt
        cmp #4
        bcc MoveEventDone
        lda #6
        bne SetMoveEvent
MoveEventDone:
        rts
SelectOwlBand:
        bit slot1Due
        bmi SelectSplitBand
        cmp slot1Due
        bne NoOwlOnRow
        lda workX
        bne SetOwlPtr
NoOwlOnRow:
        lda #<BlankSprite
SetOwlPtr:
        sta sprite0Ptr
        lda #>BlankSprite
        sta sprite0Ptr+1
        rts
SplitPtr:
        sta sprite0Ptr
        lda #0
        sta sprite0Ptr+1
        rts
; Restore the eight-cycle legacy FRI score-dispatch phase without the obsolete local field pulse.
FieldPulse:
        ldx mode
        cpx #1
        bne FieldPulseStore
        jmp CampaignStonePulse
FieldPulseStore:
        sta attempt
        jmp PlayScore
        ORG $FF70
CampaignEventEntry:
        lda $FFF7
        nop
        nop
        nop
        ORG $FF78
        ; Every bank has the 6507 trampoline at the exact SAME address.
        ; $FFF6+X selects F6 bank 0..2, then execution falls into the selected
        ; bank's $FF93: JSR score interpreter; $FFF9 returns bank3 and RTS.
; Keep subtract loop and branch in the same page (no extra color clocks).
PositionOne:
        sta WSYNC
        sec
Position15:
        sbc #15
        bcs Position15
        eor #7
        asl
        asl
        asl
        asl
        sta HMP0,x
        sta RESP0,x
        rts

        ORG $FF8A
FRIEntry:
        lda $FFF7
        nop
        nop
        nop
        ORG $FF90
F6ScoreTrampoline:
        lda $FFF6,x
        nop
        nop
        nop
        lda $FFF9
F6ScoreReturn:
        rts

        ; Common reset recovery when SELECT/RESET occurs with bank0..2 selected.
        ORG $FF9A
F6BankReset:
        lda $FFF9
        jmp Reset

        ; Bank3-only routines in the free pre-vector area.
        ; F6 reset/trampoline code remains byte-for-byte at $FF90/$FF9A.
        ORG $FFA0
; Preserve stone hue and exit amber; a brief luminance pulse marks field/contact use.
; The HUD polarity slash is independent of color and remains visible on overlap.
SelectSplitBand:
        eor slot1Due
        and #7
        bne NoOwlOnRow
        lda #<owlRenderScratch
        bne SplitPtr
MirrorClear:
        dc.b $FF,$0F,$F0,$F0,$0F
        ORG $FFB0
V6CosmeticPhase:
        lda $FFF6
VerticalPrepBank:
        lda $FFF7
NarrowMask:
        dc.b $7D,$3E
CompactShadow:
        dc.b $FF,$FF,$3F,$1F,$3F,$FF,$FF,$FF
        ORG $FFC3
; A three-stage coda: the forest darkens and finally disappears.
; U3 vanishes late while the glowing S3 stone is still readable.
RegrowEvent:
        lda #$FF
        sta slot0Key
        ldx usedFire
        cpx #3
        bne RegrowReturn
        lda #1
        sta usedFire
RegrowReturn:
        jmp V6TurnDone
CursorSpriteLo:
        dc.b <CursorIdle,<CursorAck,<CursorDenied,<CursorIntercept
        ORG $FFDA
CodaPalette:
        ; Compact: never execute from F6 bank-switch hotspots $FFF6-$FFF9.
        ldx #$86
        lda #$82
        ldy codaHi
        bne CodaApply
        ldx #$84
        lda #$80
        ldy codaLo
        bmi CodaApply
        ldx #$02
        lda #$00
CodaApply:
        sta COLUBK
        stx COLUPF
        rts
CodaPaletteEnd:

        ORG $FFFC
        dc.w Reset
        dc.w Reset
