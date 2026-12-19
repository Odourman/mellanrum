 processor 6502
 IFNCONST DAMAGE
DAMAGE=0
 ENDIF
; TIA/RIOT addresses
VSYNC=$00
VBLANK=$01
WSYNC=$02
NUSIZ0=$04
NUSIZ1=$05
COLUP0=$06
COLUP1=$07
COLUPF=$08
COLUBK=$09
CTRLPF=$0a
PF0=$0d
PF1=$0e
PF2=$0f
RESP0=$10
RESP1=$11
AUDC0=$15
AUDC1=$16
AUDF0=$17
AUDF1=$18
AUDV0=$19
AUDV1=$1a
GRP0=$1b
GRP1=$1c
HMP0=$20
HMM0=$22
HMM1=$23
ENAM0=$1d
ENAM1=$1e
HMOVE=$2a
HMCLR=$2b
SWCHA=$280
SWCHB=$282
INTIM=$284
TIM64T=$296
INPT4=$0c
; RAM $80-$9f; stack at $ff down
owl=$80
shade=$81
heading=$82
stone=$83
map=$84
slot=$85
won=$87
busy=$88
phase=$89
fireprev=$8a
joyprev=$8b
moveDir=$8c
animDir=$8d
frame=$8e
candidate=$8f
blocker=$90
origin=$91
attempt=$92
occIndex=$93
harmonicBeat=$94 ; overscan audio-only scratch
oldShade=$95
oldHeading=$96
renderOwl=$97
renderShade=$98
renderHeading=$99
row=$9a
optr=$9b
hptr=$9d
pfindex=$9f
owly=$a0
shadey=$a1
ox=$a2
hx=$a3
injoy=$a4
sound=$a5
title=$a6
editDigits=$ab ; AB-AE four decimal digits
; Damage only: editor digits dead in PLAY and cleared at entry.
warnFlag=$ab
hurtPending=$ac
hurtDelay=$ad
contactFlag=$ae
cursor=$af
errorFlag=$b0
deathTimer=$ab
contactTimer=$ac
effectTimer=$ad
eventFlags=$ae ; bit0 latch, bit1 lock, bit2 tail
eventCount=$af
deflect=$b0
rayTime=$b2
armed=$b1
menuChoice=$b2
codeHigh=$b3
codaLo=$b4
codaHi=$b5
codeLow=$b6
; PLAY-only aliases; lookup and CODA occur in disjoint modes.
budgetLo=$b3
budgetHi=$b6
cueState=$b4
cueInfo=$b5 ; low identity, bit7 previous actually published diagnostic cue
prevFire=$b7
musicPage=$b8
musicParity=$b9 ; room age in 8f ticks
presencePhase=$91 ; origin dead after bank1 logic, read by bank0 audio
audioBass=$90 ; blocker dead after bank1 logic, audio scratch only
musicRem=$ba
sfxID=$bb
phaseMax=$bc
winView=$a7 ; attemptMask dead when won, reused only during win display
codaStage=$a8 ; renderer-only, 0..3
; text scratch overlays renderer RAM; four five-byte arrays at C0,CF,DE,ED
numLo=$bd
numHi=$be
numDigit=$bf
digits=$9b ; 5 bytes $9b-$9f, renderer pointers dead on text screens
textIndex=$a0
textPhase=$a1
textMode=$a2
textRow=$a3
textFmt=$a4
TextL1=$c0
TextL2=$cf
TextR1=$de
TextR2=$ed

posCell=$bd
posDir=$be
posElapsed=$bf
posX=$c0
posY=$c1
maskBase=$c2
maskBlank=$c3
OwlRows=$c4 ; c4-c9
ShadeRows=$ca ; ca-cf
; Visual G: bank 3 four terrain pointers and one color pointer, game mode only.
PFLeft1Ptr=$d0
PFLeft2Ptr=$d2
PFRight1Ptr=$d4
PFRight2Ptr=$d6
StoneK=$d8
; G1 game-only raster scratch; text mode overlays these addresses.
Green=$86
Gray=$a9
StoneRow=$dc
RowKernel=$da
StoneXMode=$dd
RowXColor=$de
; Experiment scratch, dead outside game kernel; text arrays overlay $df-$fb.
RowKLo=$df ; 6 bytes
RowKHi=$e5 ; 6 bytes
RowColors=$eb ; 6 bytes
RuptureRow=$f1
RuptureK=$f2
RuptureX=$f4
RupturePhase=$f5
MotionPtr=$bd ; prep position scratch dead after bank2 -> bank3
TopLMask=$bf
TopRMask=$c0
BottomLMask=$c1
BottomRMask=$c2
; $f6-$fb guard area, stack uses at least FC-FF (unqualified)


; audio clock/sfx live across bank switches; renderer scratch is mode-dependent

ucScore0=$f6
ucScore1=$f7
ucScore2=$f8
ucLatch=$f9
ucMode=$fa
ucRNGL=ucLatch ; title latch is dead from launch until RESET
ucRNGH=$fb   ; above text writes, below the measured four-byte stack
UC_MAP=15
UC_SCORE=8
; bank 0 reserved, all banks share reset gateway
 org $0000
 rorg $f000
 jmp MusicFrame
 include "music_original.inc"
MusicEnd:
 include "uc_title.inc"
 if * > $ffb0
  err
 endif
 org $0ed0
 rorg $fed0
 include "uc_rng.inc"
 org $0fb0
 rorg $ffb0
 jmp $f000
 org $0fb9
 rorg $ffb9
 jmp UC_TitleFrame
 org $0fc5
 rorg $ffc5
 jmp MusicFrame
 org $0fc9
 rorg $ffc9
 jmp $f000
 org $0fd0
 rorg $ffd0
 bit $fff9
 jmp $f003
 org $0fd6
 rorg $ffd6
 nop
 nop
 nop
 bit $fff7
 org $0fe0
 rorg $ffe0
 bit $fff9
 jmp $f000
 org $0fe6
 rorg $ffe6
Fri_TiaF: byte 23,26,18,17,15,6,23,19,8,14
Fri_Root: byte 5,0,3,4
 org $0ffc
 rorg $fffc
 word $ffe0,$ffe0
; bank 1 logic
 org $1000
 rorg $f000
; mode title: 0 PLAY, 1 TITLE, 2 CODA, 3 MENU, 4 ENTRY, 5 REVEAL, 6 SHOW, 7 FINAL
Logic:
 inc frame
 lda title
 bne PresenceTickDone
 lda cueState
 cmp #$40
 bcs PresenceTickDone
 lda frame
 and #7
 bne PresenceTickDone
 ldx map
 lda musicParity
 cmp PresenceEnd,x
 bcc PresenceTickInc
 cpx #12
 bcc PresenceTickDone
 lda #31
 sta musicParity
PresenceTickInc:
 inc musicParity
PresenceTickDone:
 lda SWCHB
 and #1
 bne SampleInput
 lda #1
 sta title
 lda #0
 sta ucMode
 ldx #$80
 stx ucLatch
 sta slot
 sta cursor
 sta errorFlag
 sta menuChoice
 sta editDigits
 sta editDigits+1
 sta editDigits+2
 sta editDigits+3
 jsr LoadRoom
 jsr FreshBudget
 jmp Disarm
SampleInput:
 lda fireprev
 sta prevFire
 lda SWCHA
 and #$f0
 sta injoy
 lda INPT4
 bmi Released
 lda #1
 bne SaveFire
Released:
 lda #0
SaveFire:
 sta fireprev
 lda title
 cmp #2
 bne CheckReveal
 lda codaLo
 bne CodaDec
 dec codaHi
CodaDec:
 dec codaLo
 lda codaLo
 ora codaHi
 beq CodaFinished
 jmp IgnoreInput
CodaFinished:
 lda #1
 sta title
 jmp Disarm
CheckReveal:
 lda title
 bne CheckRevealOther
 jmp GamePriority
CheckRevealOther:
 IF DAMAGE
 ; During feedback only physical RESET is accepted. No idle damage, no repeats.
 lda title
 bne CheckRevealMode
 lda hurtDelay
 beq CheckRevealMode
 dec hurtDelay
 bne HurtWait
 jsr LoadRoom
 jmp Disarm
HurtWait:
 jmp IgnoreInput
CheckRevealMode:
 lda title
 ENDIF
 jmp ModalNonGame
 nop
RevealCountdown:
 dec winView
 bne IgnoreInput
 lda slot
 cmp #14
 beq RevealFinal
 lda #6
 bne RevealNext
RevealFinal:
 lda #7
RevealNext:
 sta title
 lda #0
 sta sound
 jmp Disarm
CheckArmed:
 lda armed
 bne CheckFire
 lda fireprev
 bne IgnoreInput
 lda injoy
 cmp #$f0
 bne IgnoreInput
 lda #1
 sta armed
 jmp IgnoreInput
CheckFire:
 lda fireprev
 beq CheckDir
 lda prevFire
 bne IgnoreInput
 lda injoy
 sta joyprev
 jmp FreshFire
CheckDir:
 lda prevFire
 bne IgnoreInput
 lda joyprev
 cmp #$f0
 bne IgnoreInput
 lda injoy
 sta joyprev
 ldx #3
FindDir:
 cmp JoyTable,x
 beq Direction
 dex
 bpl FindDir
 jmp Tick
IgnoreInput:
 lda injoy
 sta joyprev
 jmp Tick
Direction:
 lda title
 beq GameDirection
 cmp #3
 beq MenuDirection
 cmp #4
 beq EditorDirection
 jmp ReturnRender
GameDirection:
 lda busy
 bne IgnoreInput
 lda budgetLo
 ora budgetHi
 beq BudgetNoDirection
 jmp Command
BudgetNoDirection:
 jmp ReturnRender
MenuDirection:
 cpx #2
 bne MenuToggle
 lda #1
 sta title
 jmp Disarm
MenuToggle:
 txa
 and #1
 beq MenuNoop
 lda menuChoice
 eor #1
 sta menuChoice
MenuNoop:
 jmp ReturnRender
EditorDirection:
 lda #0
 sta errorFlag
 cpx #2
 beq CursorLeft
 cpx #0
 beq CursorRight
 ldy cursor
 cpx #3
 beq DigitUp
 lda editDigits,y
 bne DigitDown
 lda #10
DigitDown:
 sec
 sbc #1
 sta editDigits,y
 jmp ReturnRender
DigitUp:
 lda editDigits,y
 clc
 adc #1
 cmp #10
 bcc DigitStore
 lda #0
DigitStore:
 sta editDigits,y
 jmp ReturnRender
CursorLeft:
 lda cursor
 bne CursorDec
 lda #3
 sta title
 lda #1
 sta menuChoice
 jmp Disarm
CursorDec:
 dec cursor
 jmp ReturnRender
CursorRight:
 lda cursor
 cmp #3
 beq CursorDone
 inc cursor
CursorDone:
 jmp ReturnRender
FreshFire:
 lda title
 bne FreshNonGame
 jmp ModalEnter
FreshNonGame:
 cmp #1
 beq OpenMenu
 cmp #3
 beq MenuFire
 cmp #4
 beq EnterCode
 cmp #6
 beq NextSlot
 cmp #7
 beq FinalFire
 jmp ReturnRender
OpenMenu:
 jmp UC_Enter
UCBudget: byte $30,$30,$30,$30,$30,$39,$3c,$3f
MenuFire:
 lda menuChoice
 beq NewGame
 lda #4
 sta title
 lda #0
 sta cursor
 sta errorFlag
 sta editDigits
 sta editDigits+1
 sta editDigits+2
 sta editDigits+3
 jmp Disarm
NewGame:
 lda #0
 sta slot
 beq StartRoom
EnterCode:
 lda editDigits
 asl
 asl
 asl
 asl
 ora editDigits+1
 sta codeHigh
 lda editDigits+2
 asl
 asl
 asl
 asl
 ora editDigits+3
 sta codeLow
 jsr LookupCode
 cpx #$ff
 beq BadCode
 stx slot
 jmp StartRoom
BadCode:
 lda #1
 sta errorFlag
 jmp ReturnRender
; packed BCD lookup: X=1..14 or FF, no mutation on invalid
LookupCode:
 ldx #13
LookupLoop:
 lda CodeHi,x
 cmp codeHigh
 bne LookupNext
 lda CodeLo,x
 cmp codeLow
 beq LookupHit
LookupNext:
 dex
 bpl LookupLoop
 rts
LookupHit:
 inx
 rts
FinalFire:
 lda #2
 sta title
 lda #<$02d0
 sta codaLo
 lda #>$02d0
 sta codaHi
 jmp Disarm
NextSlot:
 inc slot
StartRoom:
 lda #0
 sta eventFlags
 sta title
 jsr LoadRoom
 jsr FreshBudget
 lda #7
 sta sfxID
 lda #4
 sta sound
 jmp DisarmKeepCue
Restart:
 lda eventFlags
 and #1
 sta eventFlags
 jsr LoadRoom
 lda #6
 sta sfxID
 lda #4
 sta sound
 jmp DisarmKeepCue
Disarm:
 lda #0
 sta sound
DisarmKeepCue:
 lda #0
 sta armed
 lda #$f0
 sta joyprev
 lda #1
 sta fireprev
 jmp ReturnRender
GamePriority:
 jmp BudgetPriority
BudgetGamePriority:
 lda deathTimer
 beq CheckContact
 dec deathTimer
 bne PriorityIgnore
 jmp Restart
CheckContact:
 lda contactTimer
 beq CheckEffect
 dec contactTimer
 bne CheckEffect
 dec phase
 lda #36
 sta deathTimer
 lda eventFlags
 and #1
 sta eventFlags
 lda #0
 sta effectTimer
 sta armed
 lda #10
 sta sfxID
 lda #11
 sta sound
 jmp PriorityIgnore
CheckEffect:
 lda eventFlags
 and #2
 bne LockTick
 lda effectTimer
 beq NormalInput
 dec effectTimer
 bne NormalInput
 lda eventFlags
 and #1
 sta eventFlags
NormalInput:
 jmp CheckArmed
LockTick:
 lda armed
 beq LockCount
 lda fireprev
 beq LockCount
 lda prevFire
 bne LockCount
 jmp LockCount
LockCount:
 dec effectTimer
 bne LockStill
 lda eventFlags
 and #1
 sta eventFlags
 lda #0
 sta armed
 jmp PriorityIgnore
LockStill:
 lda fireprev
 bne PriorityIgnore
 lda injoy
 cmp #$f0
 bne PriorityIgnore
 lda #1
 sta armed
PriorityIgnore:
 lda injoy
 sta joyprev
 jmp ReturnRender
Command:
 stx moveDir
 lda #0
 sta rayTime
 sta contactTimer
 lda owl
 sta origin
 lda shade
 sta oldShade
 sta blocker
 lda heading
 sta oldHeading
SlideLoop:
 ldx moveDir
 jsr Step
 cmp origin
 beq SlideDone
 sta origin
 ldx map
 cmp HazardCell,x
 beq FatalLaunch
 ldx moveDir
 lda rayTime
 clc
 adc TravelSpan,x
 sta rayTime
 jmp SlideLoop
FatalLaunch:
 sta owl
 ldx moveDir
 lda rayTime
 clc
 adc TravelHalf,x
 sta contactTimer
 jmp StartAnim
SlideDone:
 cmp owl
 bne Valid
 lda #1
 sta sfxID
 lda #6
 sta sound
 jmp ReturnRender
Valid:
 sta owl
StartAnim:
 jsr ChargeBudget
 lda effectTimer
 beq NoTail
 lda eventFlags
 and #6
 bne NoTail
 ldx map
 lda EventTail,x
 sta effectTimer
 lda eventFlags
 ora #4
 sta eventFlags
NoTail:
 lda #1
 sta busy
 jsr SetOwlPhase
 lda #0
 sta sfxID
 lda #6
 sta sound
 jmp ReturnRender
Tick:
 lda title
 bne TickReturn
 lda busy
 beq TickReturn
 dec phase
 bne TickReturn
 lda busy
 cmp #1
 beq *+5
 jmp ShadeDone
 lda renderOwl
 cmp owl
 beq OwlDone
 ldx moveDir
 clc
 adc Delta,x
 sta renderOwl
 jsr SetOwlPhase
TickReturn:
 jmp ReturnRender
; patrol with and without owl. Only actual constructive deflection triggers.
OwlDone:
 lda #$ff
 sta blocker
 jsr Patrol
 sta rayTime
 stx deflect
 lda owl
 sta blocker
 jsr Patrol
 sta shade
 stx heading
 cmp rayTime
 bne Deflected
 cpx deflect
 bne Deflected
 lda #0
 beq DeflectReady
Deflected:
 lda #1
DeflectReady:
 sta deflect
 inc busy
 lda shade
 sta renderShade
 lda heading
 sta renderHeading
 lda #11
 sta phase
 lda heading
 cmp oldHeading
 beq StraightCue
 lda #3
 sta sfxID
 lda #5
 bne ShadeCue
StraightCue:
 lda #2
 sta sfxID
 lda #6
ShadeCue:
 sta sound
 jmp ReturnRender
Patrol:
 lda shade
 sta origin
 lda heading
 sta animDir
 lda #4
 sta attempt
Hunt:
 ldx animDir
 jsr Step
 cmp shade
 bne HuntMoved
 inc animDir
 lda animDir
 and #3
 sta animDir
 dec attempt
 bne Hunt
 lda shade
 ldx heading
 rts
HuntMoved:
 ldx animDir
 rts
ShadeDone:
 lda #0
 sta busy
 lda #4
 sta sfxID
 sta sound
 lda owl
 cmp stone
 beq WinSettled
 ldx map
 lda EventKind,x
 bne *+5
 jmp ReturnRender
 cmp #2
 bne CheckDeflect
 lda eventCount
 cmp EventThreshold,x
 bcs TriggerCheck
 inc eventCount
 lda eventCount
 cmp EventThreshold,x
 bcs *+5
 jmp ReturnRender
 bcs TriggerCheck
CheckDeflect:
 lda deflect
 bne *+5
 jmp ReturnRender
TriggerCheck:
 lda eventFlags
 and #1
 beq *+5
 jmp ReturnRender
 lda EventFlags,x
 sta eventFlags
 lda EventFrames,x
 sta effectTimer
 lda #11
 sta sfxID
 lda #11
 sta sound
 lda eventFlags
 and #2
 bne *+5
 jmp ReturnRender
 lda #0
 sta armed
 jmp ReturnRender
WinSettled:
 inc won
 lda #0
 sta cueState
 sta cueInfo
 sta effectTimer
 sta armed
 lda eventFlags
 and #1
 sta eventFlags
 lda #5
 sta sfxID
 lda #14
 sta sound
 jmp UC_WinDispatch
UC_ClassicWin:
 lda #30
 sta winView
 lda #5
 sta title
 jmp ReturnRender
BeginCoda:
 lda #2
 sta title
 lda #<1200
 sta codaLo
 lda #>1200
 sta codaHi
ReturnRender:
 jmp BudgetReturn
TravelSpan: byte 4,8,4,8
TravelHalf: byte 2,4,2,4
SetOwlPhase:
 ; 4 color clocks or scanlines/frame; double duration vertical and centre gap.
 lda renderOwl
 cmp owl
 beq ShortPhase
 lda moveDir
 and #1
 beq ShortPhase
LongPhase:
 lda #8
 bne SetPhase
ShortPhase:
 lda #4
SetPhase:
 sta phaseMax
 sta phase
 rts
; Step(origin,x direction,blocker) -> A candidate or origin. X clobbered
Step:
 ldy origin
 txa
 ora Cell4,y
 tay
 lda CellNeighbors,y
 cmp #$ff
 beq Blocked
 cmp blocker
 IF DAMAGE
 beq ContactBlocked
 ELSE
 beq Blocked
 ENDIF
 tay
 lda CellRow,y
 clc
 adc occIndex
 tax
 lda Occ,x
 and CellMask,y
 bne Blocked
 tya
 rts
 IF DAMAGE
ContactBlocked:
 lda #1
 sta contactFlag
 ENDIF
Blocked:
 lda origin
 rts
attemptMask=$a7
owlFrame=$a8
fieldColor=$a9
rowsLeft=$aa
LoadRoom:
 ldx slot
 stx map
 cpx #UC_MAP
 bne UC_LoadClassic
 jmp $ffb9
UC_LoadClassic:
 lda MapOwl,x
 sta owl
 sta renderOwl
 lda MapShade,x
 sta shade
 sta renderShade
 lda MapDir,x
 sta heading
 sta renderHeading
 lda MapStone,x
 sta stone
 lda MapOcc,x
 sta occIndex
UC_LoadDone:
 lda #0
 sta won
 sta busy
 sta phase
 sta sound
 sta deathTimer
 sta contactTimer
 sta effectTimer
 sta eventCount
 sta deflect
 sta musicParity
 IF DAMAGE
 sta warnFlag
 sta hurtPending
 sta hurtDelay
 sta contactFlag
 ENDIF
 rts
HazardCell: byte 16,$20,$1a,$06,19,46,12,11,33,34,10,32,26,6,25,11
EventKind: byte 0,0,0,0,0,1,0,2,0,1,1,2,1,1,1,1
EventThreshold: byte 0,0,0,0,0,1,0,3,0,1,1,4,1,1,1,1
EventFrames: byte 0,0,0,0,0,18,0,24,0,30,36,24,42,48,36,36
EventFlags: byte 1,1,1,1,1,1,1,1,1,1,3,3,3,3,3,1
EventTail: byte 0,0,0,0,0,12,0,14,0,16,0,0,0,0,0,12
JoyTable: byte $70,$d0,$b0,$e0
 include "logic.inc"
PresencePublish:
 ldx map
 lda effectTimer
 sta candidate
 lda title
 ora deathTimer
 ora contactTimer
 ora won
 bne PresenceProtected
 lda PresenceLo,x
 sta numLo
 lda PresenceHi,x
 sta numHi
 ldy musicParity
 lda (numLo),y
 tax
 cmp #$40
 bcs FryPublishActive
 lda #$ff
 sta attempt
 lda #0
 sta presencePhase
 beq PresenceColor
FryPublishActive:
 sta attempt
 sta presencePhase
 lda candidate
 bne PresenceColor
 inc candidate
PresenceColor:
 lda PresenceBG,x
 sta harmonicBeat
 jmp BudgetPublish
PresenceProtected:
 lda #$ff
 sta attempt
 lda #0
 sta presencePhase
 lda PresenceNormal,x
 tax
 jmp PresenceColor
ChargeBudget:
 lda budgetLo
 bne ChargeLow
 dec budgetHi
ChargeLow:
 dec budgetLo

 lda budgetHi
 bne ChargeDone
 lda budgetLo
 ldx #3
BudgetThresholdLoop:
 cmp BudgetThresholds,x
 beq BudgetThresholdHit
 dex
 bpl BudgetThresholdLoop
ChargeDone:
 rts
BudgetThresholdHit:
 txa
 adc #32
 sta cueState
 lda #0
 sta cueInfo
 rts

BudgetLoTable: byte $28,$36,$36,$39,$36,$32,$2c,$28,$41,$32,$36,$45,$39,$3e,$52,48
BudgetCueXor: byte $02,$04,$08,$0c

 align 256
PresenceRoom11:
 byte $02,$02,$47,$a3,$e3,$61,$4c,$02,$02,$4c,$47,$a3,$e3,$61,$4c,$02
 byte $02,$4c,$47,$a3,$e3,$61,$4c,$02,$02,$4c,$47,$a3,$e3,$61,$4c,$02
 byte $02,$4c,$47,$a3,$e3,$61,$4c,$02,$02,$4c,$47,$a3,$e3,$61,$4c,$02
 byte $02,$4c,$47,$a3,$e3,$61,$4c,$02,$02,$4c,$47,$a3,$e3,$61,$4c,$02
 byte $02,$4c,$47,$a3,$e3,$61,$4c,$02,$02,$4c,$47,$a3,$e3,$61,$4c,$02
 byte $02,$4c,$47,$a3,$e3,$61,$4c,$02,$02,$4c,$47,$a3,$e3,$61,$4c,$02
 byte $02,$4c,$47,$a3,$e3,$61,$4c,$02,$02,$4c,$47,$a3,$e3,$61,$4c,$02
 byte $02,$4c,$47,$a3,$e3,$61,$4c,$02,$02,$4c,$47,$a3,$e3,$61,$4c,$02
 byte $02,$4c,$47,$a3,$e3,$61,$4c,$02,$02,$4c,$47,$a3,$e3,$61,$4c,$02
 byte $02,$4c,$02
PresenceRoom8:
 byte $01,$01,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$cb,$49,$49,$01
 byte $01,$01,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$cb,$49,$49,$01
 byte $01,$45,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$cb,$49,$49,$01
 byte $01,$01,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$cb,$49,$49,$01
 byte $01,$45,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$cb,$49,$49,$01
 byte $01,$01,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$cb,$49,$49,$01
 byte $01,$45,$42,$87,$cb,$49,$49,$01,$01,$45,$01
PresenceRoom0:
 byte $00
PresenceRoom1:
 byte $00
 align 256
PresenceRoom10:
 byte $02,$02,$50,$95,$d9,$61,$4c,$02,$02,$4c,$50,$95,$d9,$61,$4c,$02
 byte $02,$4c,$50,$95,$d9,$61,$4c,$02,$02,$4c,$50,$95,$d9,$61,$4c,$02
 byte $02,$4c,$50,$95,$d9,$61,$4c,$02,$02,$4c,$50,$95,$d9,$61,$4c,$02
 byte $02,$4c,$50,$95,$d9,$61,$4c,$02,$02,$4c,$50,$95,$d9,$61,$4c,$02
 byte $02,$4c,$50,$95,$d9,$61,$4c,$02,$02,$4c,$50,$95,$d9,$61,$4c,$02
 byte $02,$4c,$50,$95,$d9,$61,$4c,$02,$02,$4c,$50,$95,$d9,$61,$4c,$02
 byte $02,$4c,$50,$95,$d9,$61,$4c,$02,$02,$4c,$50,$95,$d9,$61,$4c,$02
 byte $02,$4c,$50,$95,$d9,$61,$4c,$02,$02,$4c,$50,$95,$d9,$61,$4c,$02
 byte $02,$4c,$50,$95,$d9,$61,$02
PresenceRoom9:
 byte $01,$01,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$01,$01,$49,$01
 byte $01,$45,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$cb,$49,$49,$01
 byte $01,$45,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$01,$01,$49,$01
 byte $01,$45,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$cb,$49,$49,$01
 byte $01,$45,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$01,$01,$49,$01
 byte $01,$45,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$cb,$49,$49,$01
 byte $01,$45,$42,$87,$cb,$49,$49,$01,$01,$45,$42,$87,$01,$01,$49,$01
 byte $01,$45,$42,$87,$cb,$49,$01
 align 256
PresenceRoom7:
 byte $01,$01,$54,$b5,$f9,$49,$49,$01,$01,$45,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$54,$b5,$01,$01,$49,$01,$01,$45,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$54,$b5,$f9,$49,$49,$01,$01,$45,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$54,$b5,$01,$01,$49,$01,$01,$45,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$54,$b5,$f9,$49,$49,$01,$01,$45,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$54,$b5,$01,$01,$49,$01,$01,$45,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$01
PresenceRoom6:
 byte $01,$01,$54,$b5,$f9,$49,$49,$01,$01,$45,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$54,$b5,$f9,$49,$49,$01,$01,$01,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$54,$b5,$f9,$49,$49,$01,$01,$45,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$54,$b5,$f9,$49,$49,$01,$01,$01,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$54,$b5,$f9,$49,$49,$01,$01,$45,$54,$b5,$f9,$49,$49,$01
 byte $01,$45,$54,$b5,$f9,$49,$49,$01,$01,$45,$01
PresenceRoom12:
 byte $02,$02,$57,$a5,$d3,$61,$02,$02,$02,$64,$57,$a5,$d3,$61,$02,$02
 byte $02,$64,$57,$a5,$d3,$61,$02,$02,$02,$64,$57,$a5,$d3,$61,$02,$02
 byte $02,$64,$57,$a5,$d3,$61,$02,$02,$02,$64,$57,$a5,$d3,$61,$02,$02
 byte $02,$64,$57,$a5,$d3,$61,$02,$02,$02,$64,$57,$a5,$d3,$61,$02,$02
 align 256
PresenceRoom5:
 byte $01,$01,$56,$97,$db,$49,$49,$01,$01,$45,$56,$97,$db,$49,$49,$01
 byte $01,$45,$56,$97,$db,$49,$49,$01,$01,$45,$56,$97,$01,$01,$49,$01
 byte $01,$45,$56,$97,$db,$49,$49,$01,$01,$45,$56,$97,$db,$49,$49,$01
 byte $01,$45,$56,$97,$db,$49,$49,$01,$01,$45,$56,$97,$01,$01,$49,$01
 byte $01,$45,$56,$97,$db,$49,$49,$01,$01,$45,$56,$97,$db,$49,$49,$01
 byte $01,$45,$01
PresenceRoom4:
 byte $00,$00,$52,$b3,$fb,$69,$48,$00,$00,$00,$52,$b3,$fb,$69,$48,$00
 byte $00,$00,$52,$b3,$fb,$69,$48,$00,$00,$00,$00,$b3,$fb,$69,$48,$00
 byte $00,$00,$52,$b3,$fb,$69,$48,$00,$00,$00,$52,$b3,$fb,$69,$48,$00
 byte $00,$00,$52,$b3,$fb,$69,$48,$00,$00,$00,$00,$b3,$fb,$69,$48,$00
 byte $00,$00,$52,$b3,$fb,$69,$48,$00,$00,$00,$00
PresenceRoom13:
 byte $02,$02,$5e,$a4,$da,$68,$4c,$02,$02,$4c,$5e,$a4,$da,$68,$4c,$02
 byte $02,$4c,$5e,$a4,$da,$68,$4c,$02,$02,$4c,$5e,$a4,$da,$68,$4c,$02
 byte $02,$4c,$5e,$a4,$da,$68,$4c,$02,$02,$4c,$5e,$a4,$da,$68,$4c,$02
 byte $02,$4c,$5e,$a4,$da,$68,$4c,$02,$02,$4c,$5e,$a4,$da,$68,$4c,$02
FreshBudget:
 ldx slot
 cpx #UC_MAP
 bne UC_ClassicBudget
 ldx ucMode
 lda UCBudget-8,x
 bne UC_SetBudget
UC_ClassicBudget:
 lda BudgetLoTable,x
UC_SetBudget:
 sta budgetLo
 lda #0
 sta budgetHi
 sta cueState
 sta cueInfo
 rts
 align 256
; Byte-identical 64-byte phase table, shared with room 13 (map index 12).
PresenceRoom14 = PresenceRoom12
; Move existing cold/modal routine into released bank-1 table span.
ModalRelocated:
ModalNonGame:
 cmp #5
 bne ModalOther
 jmp RevealCountdown
ModalOther:
 cmp #6
 bne ModalNormal
 lda won
 bne UC_ModalClassic
 dec frame
 lda fireprev
 bne ModalSilentReturn
 lda #0
 sta title
 sta armed
 lda injoy
 sta joyprev
 jmp ReturnRender
ModalNormal:
 cmp #1
 bne UC_ModalScore
 jmp Fri_TitleBridge
UC_ModalScore:
 cmp #UC_SCORE
 bne UC_ModalClassic
 jmp UC_ScoreTick
UC_ModalClassic:
 jmp CheckArmed
ModalSilentReturn:
 lda #0
 sta AUDV0
 sta AUDV1
 sta presencePhase
 sta candidate
 jmp $ffd0
ModalRelocatedEnd:
 if * > ModalRelocated+64
 err
 endif
 ds 64-(*-ModalRelocated),0
PresenceRoom3:
 byte $00,$00,$46,$a7,$eb,$69,$48,$00,$00,$44,$46,$a7,$eb,$69,$48,$00
 byte $00,$44,$46,$a7,$eb,$69,$48,$00,$00,$44,$46,$a7,$00,$00,$00,$00
 byte $00,$44,$46,$a7,$eb,$69,$48,$00,$00,$44,$46,$a7,$eb,$69,$48,$00
 byte $00,$44,$46,$a7,$eb,$69,$48,$00,$00,$44,$00
PresenceRoom2:
 byte $00,$00,$52,$b3,$fb,$69,$48,$00,$00,$00,$52,$b3,$fb,$69,$48,$00
 byte $00,$00,$52,$b3,$fb,$69,$48,$00,$00,$00,$52,$b3,$fb,$69,$48,$00
 byte $00,$00,$52,$b3,$fb,$69,$48,$00,$00,$00,$52,$b3,$fb,$69,$48,$00
 byte $00,$00,$00
PresenceLo: byte <PresenceRoom0,<PresenceRoom1,<PresenceRoom2,<PresenceRoom3,<PresenceRoom4,<PresenceRoom5,<PresenceRoom6,<PresenceRoom7,<PresenceRoom8,<PresenceRoom9,<PresenceRoom10,<PresenceRoom11,<PresenceRoom12,<PresenceRoom13,<PresenceRoom14,<PresenceRoom12
PresenceHi: byte >PresenceRoom0,>PresenceRoom1,>PresenceRoom2,>PresenceRoom3,>PresenceRoom4,>PresenceRoom5,>PresenceRoom6,>PresenceRoom7,>PresenceRoom8,>PresenceRoom9,>PresenceRoom10,>PresenceRoom11,>PresenceRoom12,>PresenceRoom13,>PresenceRoom14,>PresenceRoom12
PresenceEnd:
 byte $00,$00,$32,$3a,$4a,$52,$5a,$62,$6a,$76,$86,$92,$3f,$3f,$3f,$3f
PresenceNormal:
 byte $00,$00,$00,$00,$00,$01,$01,$01,$01,$01,$02,$02,$02,$02,$02,$02
BudgetThresholds: byte 32,16,8,2
BudgetReload:
 lda slot
 beq BudgetReloadSame
 bit slot ; keep the current campaign slot, same instruction length
BudgetReloadSame:
 jmp StartRoom
BudgetCuePalette: byte $36,$56,$96,$d6
 align 256
PresenceBG:
 byte $b2,$72,$a2,$00,$00,$00,$00,$00,$b2,$72,$a2,$00,$00,$00,$00,$00
 byte $b2,$72,$a2,$00,$00,$00,$00,$00,$b2,$72,$a2,$00,$00,$00,$00,$00
 byte $b2,$72,$a2,$00,$00,$00,$00,$00,$b2,$72,$a2,$00,$00,$00,$00,$00
 byte $b2,$72,$a2,$00,$00,$00,$00,$00,$b2,$72,$a2,$00,$00,$00,$00,$00
 byte $a2,$82,$72,$00,$b2,$72,$b2,$a2,$b2,$72,$92,$00,$a2,$00,$00,$00
 byte $a2,$82,$b2,$00,$72,$00,$72,$a2,$a2,$82,$92,$00,$00,$00,$a2,$00
 byte $a2,$a2,$92,$00,$a2,$00,$00,$00,$a2,$b2,$92,$00,$00,$00,$00,$00
 byte $a2,$82,$92,$00,$00,$00,$00,$00,$a2,$82,$92,$00,$00,$00,$00,$00
 byte $94,$92,$94,$00,$00,$00,$00,$72,$94,$92,$94,$00,$00,$00,$00,$00
 byte $94,$92,$94,$00,$00,$a2,$00,$72,$94,$92,$94,$00,$00,$00,$00,$00
 byte $94,$92,$94,$a2,$a2,$a2,$00,$b2,$94,$92,$94,$00,$00,$00,$00,$00
 byte $94,$92,$94,$b2,$00,$72,$00,$00,$94,$92,$94,$00,$00,$00,$00,$00
 byte $84,$64,$84,$00,$00,$00,$00,$00,$84,$64,$84,$72,$00,$00,$00,$00
 byte $84,$64,$84,$a2,$00,$00,$00,$00,$84,$a2,$a2,$72,$00,$00,$00,$00
 byte $84,$64,$84,$a2,$00,$00,$00,$00,$84,$64,$84,$b2,$00,$00,$00,$00
 byte $84,$64,$84,$00,$00,$00,$00,$00,$84,$72,$84,$b2,$00,$00,$00,$00
 align 256
CellNeighbors:
 byte $01,$08,$ff,$ff,$02,$09,$00,$ff,$03,$0a,$01,$ff,$04,$0b,$02,$ff
 byte $05,$0c,$03,$ff,$06,$0d,$04,$ff,$07,$0e,$05,$ff,$ff,$0f,$06,$ff
 byte $09,$10,$ff,$00,$0a,$11,$08,$01,$0b,$12,$09,$02,$0c,$13,$0a,$03
 byte $0d,$14,$0b,$04,$0e,$15,$0c,$05,$0f,$16,$0d,$06,$ff,$17,$0e,$07
 byte $11,$18,$ff,$08,$12,$19,$10,$09,$13,$1a,$11,$0a,$14,$1b,$12,$0b
 byte $15,$1c,$13,$0c,$16,$1d,$14,$0d,$17,$1e,$15,$0e,$ff,$1f,$16,$0f
 byte $19,$20,$ff,$10,$1a,$21,$18,$11,$1b,$22,$19,$12,$1c,$23,$1a,$13
 byte $1d,$24,$1b,$14,$1e,$25,$1c,$15,$1f,$26,$1d,$16,$ff,$27,$1e,$17
 byte $21,$28,$ff,$18,$22,$29,$20,$19,$23,$2a,$21,$1a,$24,$2b,$22,$1b
 byte $25,$2c,$23,$1c,$26,$2d,$24,$1d,$27,$2e,$25,$1e,$ff,$2f,$26,$1f
 byte $29,$ff,$ff,$20,$2a,$ff,$28,$21,$2b,$ff,$29,$22,$2c,$ff,$2a,$23
 byte $2d,$ff,$2b,$24,$2e,$ff,$2c,$25,$2f,$ff,$2d,$26,$ff,$ff,$2e,$27
Cell4:
 byte $00,$04,$08,$0c,$10,$14,$18,$1c,$20,$24,$28,$2c,$30,$34,$38,$3c
 byte $40,$44,$48,$4c,$50,$54,$58,$5c,$60,$64,$68,$6c,$70,$74,$78,$7c
 byte $80,$84,$88,$8c,$90,$94,$98,$9c,$a0,$a4,$a8,$ac,$b0,$b4,$b8,$bc
BudgetCollapsePalette:
 and #4
 beq BudgetCollapseDark
 lda #$46
 bne BudgetCollapseColor
BudgetCollapseDark:
 lda #$02
BudgetCollapseColor:
 sta harmonicBeat
 jmp BudgetCollapseFry
 align 256
CellMask:
 byte $01,$02,$04,$08,$10,$20,$40,$80,$01,$02,$04,$08,$10,$20,$40,$80
 byte $01,$02,$04,$08,$10,$20,$40,$80,$01,$02,$04,$08,$10,$20,$40,$80
 byte $01,$02,$04,$08,$10,$20,$40,$80,$01,$02,$04,$08,$10,$20,$40,$80
CellRow:
 byte $00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$01,$01,$01,$01,$01,$01
 byte $02,$02,$02,$02,$02,$02,$02,$02,$03,$03,$03,$03,$03,$03,$03,$03
 byte $04,$04,$04,$04,$04,$04,$04,$04,$05,$05,$05,$05,$05,$05,$05,$05

; Combined feasibility: existing FRY phase reuse, diagnostic cue/collapse palettes. No new artistic acceptance.
BudgetExpelling:
 cmp #112
 bcc BudgetExpelValid
 jmp BudgetInvalid
BudgetExpelValid:
 cmp #64
 bne BudgetExpelTick
 jmp BudgetReload
BudgetExpelTick:
 dec cueState
 jmp PresencePublish
BudgetReturn:
 lda title
 bne BudgetPublishNormal
 lda busy
 ora deathTimer
 ora contactTimer
 bne BudgetPublishNormal
 lda eventFlags
 and #2
 bne BudgetPublishNormal
 lda budgetLo
 ora budgetHi
 beq BudgetExpire

 lda effectTimer
 bne BudgetPublishNormal
 lda cueState
 cmp #33
 bcc BudgetPublishNormal
 cmp #37
 bcs BudgetPublishNormal
 ; Carry clear from CMP on the legal pending path. A-32-1.
 sbc #32
 sta cueInfo
 lda #32
 sta cueState
 bne BudgetPublishNormal
BudgetExpire:
 lda #111
 sta cueState
 lda #0
 sta cueInfo
 sta effectTimer
 sta armed
 lda eventFlags
 and #1
 sta eventFlags
BudgetPublishNormal:
 jmp PresencePublish
BudgetPublish:
 lda title
 bne BudgetRenderDone
 lda cueState
 beq BudgetRenderDone
 cmp #64
 bcc BudgetNotCollapse
 jmp BudgetCollapsePalette
BudgetNotCollapse:
 cmp #33
 bcs BudgetRenderDone
 lda deathTimer
 ora contactTimer
 ora effectTimer
 bne BudgetRenderDone
 lda cueInfo
 and #3
 tax
 lda presencePhase
 cmp #$40
 bcs BudgetShared
 ; Experimental reuse of exact B3ELF map-2 four-phase FRY sequence.
 ; Existing ambient phase remains untouched during shared overlap.
 lda #32
 sec
 sbc cueState
 bpl BudgetFry
BudgetCollapseFry:
 lda #111
 sec
 sbc cueState
 ldx #$ff
BudgetFry:
 and #31
 lsr
 lsr
 lsr
 tay
 lda PresenceRoom2+2,y
 sta presencePhase
 sta attempt
 lda #1
 sta candidate
 txa
 bmi BudgetRenderDone
 lda BudgetCuePalette,x
 bne BudgetSetColor
BudgetShared:
 lda harmonicBeat
 eor BudgetCueXor,x
BudgetSetColor:
 sta harmonicBeat
 lda cueInfo
 ora #$80
 sta cueInfo
BudgetRenderDone:
 jmp $ffc0
LogicEnd:
ModalEnter:
 lda busy
 bne ModalBusy
 lda deathTimer
 ora contactTimer
 ora effectTimer
 ora won
 ora cueState
 bne ModalStay
 lda eventFlags
 and #6
 bne ModalStay
 lda injoy
 cmp #$f0
 bne ModalStay
 lda slot
 beq ModalStay
 ; VST-01: use the same current-age phase lookup as PresencePublish.
 ; PresenceTick has already advanced musicParity; the old published phase is stale.
 ; Existing busy/death/contact/lock/won/neutral/slot eligibility remains unchanged.
 ldx map
 lda PresenceLo,x
 sta numLo
 lda PresenceHi,x
 sta numHi
 ldy musicParity
 lda (numLo),y
 cmp #$40
 bcs ModalStay
 lda #6
 sta title
 lda #0
 sta armed
 jmp ModalSilentReturn
ModalStay:
 jmp ReturnRender
ModalBusy:
 jmp Tick
ModalEnd:
Fri_SelectGame:
 sta menuChoice
 lda #3
 sta title
 jmp Disarm
UC_Enter:
 lda ucMode
 beq Fri_SelectGame
 lda #0
 sta ucScore0
 sta ucScore1
 sta ucScore2
 lda #UC_MAP
 sta slot
 jmp StartRoom
UC_WinDispatch:
 lda slot
 cmp #14
 bcc UC_WinClassic
 bne UC_ScoreWin
 jmp BeginCoda
UC_WinClassic:
 jmp UC_ClassicWin
UC_ScoreWin:
 jmp Fri_TitleBridge
BudgetPriority:
 lda cueState
 cmp #$40
 bcc BudgetNotExpelling
 jmp BudgetExpelling
BudgetNotExpelling:

 cmp #37
 bcs BudgetInvalid
 bit cueInfo
 bpl BudgetPriorityDone
 ; previous publication has actually shown cue. Clear its one-use flag.
 cmp #0
 beq BudgetClearFlag
 cmp #33
 bcs BudgetClearFlag
 dec cueState
BudgetClearFlag:
 lda cueInfo
 and #$7f
 sta cueInfo
BudgetPriorityDone:
 jmp BudgetGamePriority
BudgetInvalid:
 lda #0
 sta cueState
 sta cueInfo
 beq BudgetPriorityDone
 if * > $ffb3
  err
 endif
 org $1fb3
 rorg $ffb3
 jmp $f000
 org $1fb6
 rorg $ffb6
Fri_TitleBridge:
 bit $fff6
 org $1fb9
 rorg $ffb9
 bit $fff8
 org $1fc0
 rorg $ffc0
 bit $fff9
 jmp $f003
 org $1fc9
 rorg $ffc9
 bit $fff9
 org $1fd0
 rorg $ffd0
 bit $fff9
 org $1fd6
 rorg $ffd6
 jmp UC_LoadDone
 org $1fdc
 rorg $ffdc
 jmp UC_Enter
 org $1fe0
 rorg $ffe0
 bit $fff9
 jmp $f000
 org $1fe6
 rorg $ffe6
UC_ScoreTick:
 dec winView
 bne UC_TickReturn
 jmp StartRoom
UC_TickReturn:
 jmp ReturnRender
 org $1ffc
 rorg $fffc
 word $ffe0,$ffe0
; bank 2: prep, text and BCD tables
 org $2000
 rorg $f000
 jmp PrepFrame
 include "prep.inc"
OriginalPrepEnd:
; No new RAM, stack use or bank crossing. Old Coda kernel and old prep addresses unchanged.
OwlDeathFragmentSelect:
 cpx #17
 bcs DeathVisibleXI
 jmp OwlDeathHidden
DeathVisibleXI:
 lda #3
 cpx #24
 bcs DeathSelectedXI
 lda #4
 cpx #20
 bcs DeathSelectedXI
 lda #5
DeathSelectedXI:
 jmp OwlDeathReady
OwlMaskLoXI: byte <OwlMask,<OwlMask1,<OwlMask2,<DeathFragment,<DeathFragmentThin,<DeathFragmentVanish,<FryOwl
OwlMaskHiXI: byte >OwlMask,>OwlMask1,>OwlMask2,>DeathFragment,>DeathFragmentThin,>DeathFragmentVanish,>FryOwl
OwlBlankXI: byte 0,0,0,0,<DeathFragmentThin-32,<DeathFragmentVanish-32,0
ShadeMaskLo: byte <ShadeE,<ShadeS,<ShadeW,<ShadeN,<ShadeE1,<ShadeS1,<ShadeW1,<ShadeN1,<FryShade
ShadeMaskHi: byte >ShadeE,>ShadeS,>ShadeW,>ShadeN,>ShadeE1,>ShadeS1,>ShadeW1,>ShadeN1,>FryShade
WinClip:
 cpx #5
 beq WinSelect
 jmp OwlDeathReady
WinSelect:
 ldy winView
 lda WinHi,y
 sta optr+1
 lda #0
 sta OwlRows+0
 sta OwlRows+1
 sta OwlRows+2
 sta OwlRows+3
 sta OwlRows+4
 sta OwlRows+5
 lda renderOwl
 lsr
 lsr
 lsr
 tax
 lda WinLo,y
 sta OwlRows,x
 jmp ShadePrep
WinHi: byte >TerrainNormalBlank,>TerrainNormalBlank,>TerrainNormalBlank,>TerrainNormalBlank,>TerrainNormalBlank,>TerrainNormalBlank,>TerrainNormalBlank,>ClipBody,>ClipBody,>ClipBody,>ClipBody,>ClipBody,>ClipBody,>ClipBody,>ClipBody,>ClipHead,>ClipHead,>ClipHead,>ClipHead,>ClipHead,>ClipHead,>ClipHead,>ClipHead,>OwlMask,>OwlMask,>OwlMask,>OwlMask,>OwlMask,>OwlMask,>OwlMask,>OwlMask
WinLo: byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<ClipBody,<ClipBody,<ClipBody,<ClipBody,<ClipBody,<ClipBody,<ClipBody,<ClipBody,<ClipHead,<ClipHead,<ClipHead,<ClipHead,<ClipHead,<ClipHead,<ClipHead,<ClipHead,<OwlMask,<OwlMask,<OwlMask,<OwlMask,<OwlMask,<OwlMask,<OwlMask,<OwlMask
ModalCodeIndex:
 lda #24
 sta textMode
 ldx slot
 lda won
 bne ModalCodeDirect
 dex
ModalCodeDirect:
 jmp CodeIndexReady
PrepEnd:

 if * > $fd41
  err
 endif
 org $2d41
 rorg $fd41
 include "uc_load.inc"
 if * > $ff93
  err
 endif
 org $2f93
 rorg $ff93
 jmp $f000
 org $2f96
 rorg $ff96
 bit $fff9
 org $2fb0
 rorg $ffb0
 bit $fff7
 org $2fb3
 rorg $ffb3
 org $2fbc
 rorg $ffbc
 jmp UC_LoadBank2
 org $2fd3
 rorg $ffd3
 bit $fff7
 org $2fd9
 rorg $ffd9
 jmp PrepFrame
 org $2fe0
 rorg $ffe0
 bit $fff9
 jmp $f000
 org $2fe6
 rorg $ffe6
Fri_CursorDeltaX: byte 1,0,$ff,0
Fri_CursorDeltaY: byte 0,1,0,$ff
 org $2ffc
 rorg $fffc
 word $ffe0,$ffe0
; bank 3: reconstructed Visual G renderer
 include "bank3.inc"
