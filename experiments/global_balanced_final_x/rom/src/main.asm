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
        lda mode
        cmp #3
        bcs RenderFRI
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
        beq LFNewPress
        jmp ReadMovement
LFNewPress:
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
        ldx phaseAge
        inx
        cpx #15
        beq StartCoda
        txa
        nop
        nop
        sta room
        lda #1
        sta mode
        jmp LoadRoom
StartCoda:
        lda #3
        sta mode
        jsr LoadRoom ; reconstruct legacy coda geometry, not new bitmask
        lda exitX
        sta owlX
        lda exitY
        sta owlY
        lda #1
        sta polarity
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
        lda cursorY
        sta fireY
        cmp stoneY
        bne LFCheckTree
        lda cursorX
        cmp stoneX
        bne LFCheckTree
        lda polarity
        eor #1
        sta polarity
        jsr LFRecall
        lda #2
        sta usedFire
        jmp LFAck
LFCheckTree:
        lda polarity
        bne FireDenied
        jmp LFEdit
LFAck:
        lda #1
        sta ackType
        lda #18
        sta ackFrames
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
        lda polarity
        beq GameFrameDone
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
        cmp #1
        bne LFNotLoad
        jmp LFLoad
LFNotLoad:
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
; PURE: plan masks D8/D9 left/right, flags DC; mapRows live occupancy.
; phaseAge tracks direct campaign index 0..14. D7 remains only last edit cue.
LFLoad:
        ldx room
        stx phaseAge
        lda LFMeta,x
        and #3
        sta act
        lda #4
        sta stoneX
        sta cursorX
        lda #8
        sta exitX
        lda #0
        sta polarity
        sta slot0Due
        sta slot1Key
        ; Replace G's immutable base/heading/stone/exit initialization.
        ; The A-format direct decoder writes mapRows and metadata only.
        jsr MapDecodeGate
        lda stoneY
        sta cursorY
LFFootInit:
        lda #0
        ldx #3
LFFootClearEdges:
        sta pfbuf,x
        sta pfbuf+28,x
        dex
        bpl LFFootClearEdges
        jmp LFFootExpand
; X is padded left-pair index; FF remains FF. No extra permanent RAM.
LFRightKey:
        lda LFLeft,x
        bmi LFRightKeyDone
        eor #$0F
        sec
        sbc #6
LFRightKeyDone:
        rts
HeaderLo:
        dc.b $6F,$B2,$CF,$CF,$ED,$E7,$E7,$4F,$EF,$EF
        ds $F46B-*, $EA ; keep existing addresses and branch pages
LFRecall:
        jsr MapDecodeGate
LFResetFlight:
        lda #4
        sta owlX
        lda stoneY
        sta owlY
        lda #0
        sta presence
        sta presenceEnd
        sta introFrames
        sta beat
        lda #49
        sta beatFrames
        ; base rows now come exclusively from bank1; restore saved P.
        ldx #5
        jmp LFPlanLoop
; Called only when an original echo has become pending. Y=pair bit, X=key index.
; Tail-jump avoids a nested stack return.
LFEchoPair:
        ldx room
        lda LFMeta,x
        lsr
        lsr
        tax
        stx workX
        lda PairBit,x
        tay
        jmp LFPairIndex
        ds $F4A0-*, $EA
LFPlanLoop:
        stx workX
        lda PairBit,x
        and slot0Due
        beq LFPlanRight
        jsr LFPairIndex
        lda LFLeft,x
        jsr LFToggleCell
LFPlanRight:
        ldx workX
        lda PairBit,x
        and slot1Key
        beq LFPlanNext
        jsr LFPairIndex
        jsr LFRightKey
        jsr LFToggleCell
LFPlanNext:
        ldx workX
        dex
        bpl LFPlanLoop
        rts
LFPairIndex:
        ; room 0..14; both ASLs clear carry, index <=89. workX 0..5.
        lda room
        asl
        adc room
        asl
        adc workX
        tax
        rts
LFToggleCell:
        pha
        and #15
        tax
        pla
        lsr
        lsr
        lsr
        lsr
        tay
        lda mapRows,y
        eor CellBit,x
        sta mapRows,y
        rts
LFEdit:
        ; key = y*16+x. table lookup only mutable standing tree.
        lda cursorY
        asl
        asl
        asl
        asl
        ora cursorX
        sta workKey
        eor #$0F
        sec
        sbc #6
        sta workY
        ldx #5
LFEditSearch:
        stx workX
        jsr LFPairIndex
        lda workKey
        cmp LFLeft,x
        beq LFSelectedLeft
        lda workY
        cmp LFLeft,x
        beq LFSelectedRight
        ldx workX
        dex
        bpl LFEditSearch
        jmp FireDenied
LFSelectedLeft:
        ; search matched a valid cursor key (never FF).
        ldy workX
        lda PairBit,y
        and slot0Due
        bne LFDenied
        lda PairBit,y
        eor slot1Key
        sta slot1Key
        and PairBit,y
        sta usedFire
        jsr LFRightKey
        jmp LFApply
LFSelectedRight:
        ; search matched mirrored cursor key (never FF).
        ldy workX
        lda PairBit,y
        and slot1Key
        bne LFDenied
        lda PairBit,y
        eor slot0Due
        sta slot0Due
        and PairBit,y
        sta usedFire
        lda LFLeft,x
LFApply:
        sta slot0Key
        ldx usedFire
        bne LFOpenCue
        ldx #$FF
        stx slot0Key
LFOpenCue:
        jsr LFToggleCell
        lda #1
        sta usedFire
        jmp LFAck
LFDenied:
        jmp FireDenied
CompassFinalPF2:
        dc.b $04,$20
        ds $F564-*, $EA
CampaignTick:
        lda #0
        sta presence
        lda #4
        sta usedFire
        jsr OwlKey
        sta intercepted
        lda #0
        sta pending
LFTry:
        ldx pending
        lda presenceEnd
        and #1
        beq LFNormal
        lda LFReverse,x
        jmp LFOffsetReady
LFNormal:
        lda TurnOffset,x
LFOffsetReady:
        clc
        adc owlDir
        and #3
        sta candidateD
        tax
        lda owlX
        clc
        adc DeltaX,x
        beq LFNext
        cmp #9
        bcs LFNext
        sta candidateX
        lda owlY
        clc
        adc DeltaY,x
        beq LFNext
        cmp #7
        bcs LFNext
        sta candidateY
        tay
        ldx candidateX
        lda mapRows,y
        and CellBit,x
        bne LFNext
        stx owlX
        sty owlY
        lda candidateD
        sta owlDir
        sta renderDir
        lda #32
        sta introFrames
        lda #3
        sta usedFire
        jmp LFEvents
LFNext:
        inc pending
        lda pending
        cmp #4
        bcc LFTry
LFEvents:
        lda #0
        sta pending
        inc beat
        lda owlX
        cmp exitX
        bne LFThreshold
        lda owlY
        cmp exitY
        bne LFThreshold
        lda #2
        sta mode
        lda #72
        sta waitFrames
        rts
LFThreshold:
        lda intercepted
        lsr
        lsr
        lsr
        lsr
        cmp owlY
        beq LFEchoPending
        ldx room
        lda LFPresence,x
        cmp owlY
        bne LFEchoTrigger
        lda presenceEnd
        and #1
        bne LFEchoTrigger
        inc presenceEnd
        lda #2
        sta presence
        lda #3
        sta ackType
        lda #18
        sta ackFrames
LFEchoTrigger:
        lda LFEcho,x
        cmp owlY
        bne LFEchoPending
        lda presenceEnd
        and #2
        bne LFEchoPending
        lda presenceEnd
        ora #4
        sta presenceEnd
LFEchoPending:
        lda presenceEnd
        and #4
        beq LFTickDone
        ; Generic original echo metadata; saved P unchanged.
        jsr LFEchoPair
        tya
        and slot0Due
        beq LFEchoRight
        lda LFLeft,x
        bne LFEchoGuard
LFEchoRight:
        tya
        and slot1Key
        beq LFEchoClosed
        jsr LFRightKey
LFEchoGuard:
        cmp intercepted
        beq LFTickDone
        sta workKey
        jsr OwlKey
        cmp workKey
        beq LFTickDone
        lda workKey
        jsr LFToggleCell
LFEchoClosed:
        lda presenceEnd
        and #$FB
        ora #2
        sta presenceEnd
        lda #1
        sta usedFire
LFTickDone:
        rts
LFReverse:
        dc.b 0,3,1,2
PairBit:
        dc.b 1,2,4,8,16,32
CellBit:
        dc.b 0,1,2,4,8,16,32,64,128,0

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
NumDelayHelper = LFTop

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
        lda #$11
        sta CTRLPF
        lda #0
        sta GRP0
        sta GRP1
        sta ENAM0
        sta ENABL
        sta PF0
        sta PF1
        sta PF2
        jmp DrawRoomHeader
LFTop = *
HeaderContinue:
        lda #$11
        sta CTRLPF
        lda #$FF
        sta rowIndex
        lda #>BlankSprite
        sta sprite0Ptr+1
        sta sprite1Ptr+1
        sta pfPtr+1
        sta markerPtr+1
        ldx renderDir
        lda OwlReflect,x
        sta REFP0
LFRow:
        sta WSYNC
        inc rowIndex
        ldy rowIndex
        cpy #8
        bne LFRowActive
        jmp LFBottomSetup
LFRowActive:
        lda #0
        sta PF1
        sta PF2
        ldx room
        tya
        cmp LFPresence,x
        bne LFNotPresenceRow
        lda shadowOn
        beq LFPresenceRail
        lda #0
        beq LFRail
LFPresenceRail:
        lda #$90
        bne LFRail
LFNotPresenceRow:
        cmp LFEcho,x
        bne LFNotEchoRow
        lda #$F0
        bne LFRail
LFNotEchoRow:
        lda #$60
LFRail:
        sta PF0
        lda mapRows,y
        and #15
        tax
        lda LF1L,x
        sta mapPtr
        lda LF2L,x
        sta mapPtr+1
        sta WSYNC
        lda mapRows,y
        lsr
        lsr
        lsr
        lsr
        tax
        lda LF1R,x
        sta pendingKey
        lda LF2R,x
        sta beat
        lda #<BlankSprite
        sta sprite0Ptr      ; default crown blank before condition
        cpy slot1Due
        bne LFStemBlank
        lda workX
LFStemBlank:
        sta pending
        tya
        ora #8
        cmp slot1Due        ; branch directly, do not overwrite Z
        bne LFOwlBlank
        lda workX
        sta sprite0Ptr
LFOwlBlank:
        lda #<BlankSprite
        cpy stoneY
        bne LFStoneBlank
        lda #<GlyphA
LFStoneBlank:
        sta sprite1Ptr
        sta WSYNC
        lda #<BlankSprite
        cpy exitY
        bne LFExitBlank
        lda #<GlyphB
LFExitBlank:
        sta pfPtr
        lda #<BlankSprite
        cpy cursorY
        bne LFMarkerBlank
        lda candidateX
LFMarkerBlank:
        sta markerPtr
        lda mapPtr
        and #$22
        sta moveTemp
        lda pendingKey
        and #$22
        sta candidateD
        lda beat
        and #$22
        sta candidateY
        tya
        asl
        asl
        sta pfIndex
        ldx pendingKey      ; diagnostic wide right PF1
        ldy #7
LFCrownContinue:
        lda LFCrownMask,y
        sta workY
LFCrown:
        sta WSYNC
        lda (sprite0Ptr),y
        sta GRP0
        lda mapPtr
        and workY
        sta PF1
        lda mapPtr+1
        and workY
        sta PF2
        lda (markerPtr),y
        sta ENAM0
        lsr
        sta ENABL
        lda beat
        and workY
        sta PF2
        lda pendingKey
        and workY
        sta PF1
        dey
        bpl LFCrownContinue
        jmp WideSetup
        nop
        nop
        nop
LFStem:
        sta WSYNC
        lda moveTemp
        sta PF1
        lda mapPtr+1
        and #$22
        sta PF2
        lda attempt
        sta COLUP1
        lda (sprite1Ptr),y
        sta GRP1
        lda (sprite0Ptr),y
        sta GRP0
        lda candidateY
        nop
        ldx candidateD      ; same 3 cycles as BIT, restores narrow right PF1
        sta PF2
        stx PF1
        lda workKey
        sta COLUP1
        lda (pfPtr),y
        sta GRP1
        dey
        bpl LFStem
LFFoot:
        sta WSYNC
        ldy #0             ; Y is dead after final stem iteration
        sty GRP0
        sty ENAM0
        sty ENABL
        ldx pfIndex
        lda mapPtr
        and pfbuf,x
        sta PF1
        sty GRP1           ; P1 stone/exit positioned well to the right
        lda mapPtr+1
        and pfbuf+1,x
        sta PF2
        lda.w beat
        and pfbuf+3,x
        sta PF2
        lda pendingKey
        and pfbuf+2,x
        sta PF1
        jmp LFRow
LFCrownMask:
        dc.b $77,$77,$66,$66,$66,$22,$22,$22
LFBottomSetup:
        lda #0
        sta PF0
        sta PF1
        sta PF2
        sta GRP0
        sta GRP1
        sta ENAM0
        sta ENABL
        ; Only the existing bottom status raster enters the new leaf bank gate.
        jmp CompassGate
; Return on the penultimate visible line. X=0 from ordinal delay loop.
; Restore PR75 PF state before its original final WSYNC / 10-cycle return.
CompassFinish:
        stx PF0
        stx PF1
        lda #$11
        sta CTRLPF
        ldx polarity
        lda CompassFinalPF2,x
        sta PF2
        sta WSYNC
        nop
        nop
        rts
        ds $FA4E-*, $EA
NumberContinue = LFTop
LFMeta:
        dc.b $FD,$FD,$FD,$FD,$FD,$FE,$FE,$FE,$06,$FE,$FF,$FF,$03,$FF,$13
LFPresence:
        dc.b $FF,$FF,$FF,$FF,$FF,$FF,$FF,$FF,$FF,$FF,$01,$01,$03,$03,$05
LFEcho:
        dc.b $FF,$FF,$FF,$FF,$FF,$FF,$FF,$FF,$04,$FF,$FF,$FF,$02,$FF,$01
LFLeft:
        dc.b $33,$FF,$FF,$FF,$FF,$FF,$51,$FF,$FF,$FF,$FF,$FF,$13,$24,$FF
        dc.b $FF,$FF,$FF,$22,$52,$FF,$FF,$FF,$FF,$21,$22,$31,$FF,$FF,$FF
        dc.b $24,$32,$53,$FF,$FF,$FF,$13,$42,$52,$54,$FF,$FF,$24,$31,$34
        dc.b $53,$FF,$FF,$24,$32,$34,$44,$FF,$FF,$12,$14,$22,$31,$62,$FF
        dc.b $21,$31,$33,$61,$FF,$FF,$13,$23,$33,$34,$43,$FF,$12,$13,$43
        dc.b $44,$53,$FF,$11,$12,$31,$43,$52,$53,$12,$13,$32,$43,$51,$52
LF1L:
        dc.b $00,$70,$07,$77,$00,$70,$07,$77,$00,$70,$07,$77,$00,$70,$07,$77
LF2L:
        dc.b $00,$00,$00,$00,$07,$07,$06,$06,$70,$70,$70,$70,$77,$77,$76,$76
LF1R = LF2L
LF2R = LF1L
        ds $FAFA-*, $EA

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
        jsr PlanOwlBand
        nop
        beq AutoWing
        jsr VerticalPrepBank
        lda slot1Due
        and #$0F
        sta slot1Due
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
        rts

; EXPERIMENT: physical key and per-half mask for one exceptional row.
; mapRows borrowed only between MirrorPrepare and MirrorRestoreMap.
; mapPtr: crown left/right; pendingKey/beat: stem left/right; moveTemp: affected PF register.
MirrorPrepare:
        lda mode
        cmp #3
        rts

TitleTimingPad:
        jsr DrawTitle
        rts
        nop                   ; preserve prior RTS sequential dummy read at FBD3
; X: campaign-only background, after header raster. No audio or VBLANK cost.
ForestPalette:
        lda act
        cmp #3
        bne ForestPaletteDone
        lda #$70
        ldx shadowOn
        beq ForestPaletteColor
        lda #$00              ; actual negative-space glimpse, not cosmetic clock
ForestPaletteColor:
        sta COLUBK
ForestPaletteDone:
        jmp HeaderContinue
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
PlanOwlBand:
        lda polarity
        bne PlanBandDir
        lda slot1Due
        ora #8
        sta slot1Due
PlanBandDir:
        lda renderDir
        and #1
        rts
RoomCrownMasks:
        dc.b $E0,$0E,$07,$70,$E0,$06,$03,$30,$E0,$06,$03,$70,$E0,$0E,$07,$30,$E0,$06,$03,$60,$60,$06,$03,$30,$60,$0E,$07,$30,$C0,$0E,$03,$60
; RESEARCH ONLY: retired labels retained numerically, not a global deadness proof.
WideSetup:
        lda pending
        sta sprite0Ptr
        ldy #7
WideStem:
        sta WSYNC
        lda mapPtr
        sta PF1
        lda mapPtr+1
        and #$77
        sta PF2
        lda attempt
        sta COLUP1
        lda (sprite1Ptr),y
        sta GRP1
        lda (sprite0Ptr),y
        sta GRP0
        lda beat
        cpy #5           ; C survives LDA/STA/DEY, tests pre-decrement Y>=5.
        bit pfbuf        ; preserve the original 47-cycle PF2R deadline
        sta PF2
        stx PF1
        lda workKey
        sta COLUP1
        lda (pfPtr),y
        sta GRP1
        dey
        bcs WideStem
        jmp LFStem
WideEnd:
        IF WideEnd > $FF62
        ERR
        ENDIF
        ds $FF62-*, $EA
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
        ; Retired unreachable split renderer; no branch into reused bank3 code.
        ds $FFAA-*, $EA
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
        jmp LFTickDone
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
