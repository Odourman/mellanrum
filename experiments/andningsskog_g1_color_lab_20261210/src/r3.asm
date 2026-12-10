 processor 6502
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
seed=$86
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
oldOwl=$94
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
spent=$ab
limit=$ac
totalLo=$ad
totalHi=$ae
recordLo=$af
recordHi=$b0
recordCode=$b1
codeSelect=$b2
selected=$b3
codaLo=$b4
codaHi=$b5
roomLo=$b6
roomHi=$b7
musicPage=$b8
musicParity=$b9
musicRem=$ba
sfxID=$bb
phaseMax=$bc
winView=$a7 ; attemptMask dead when won, reused only during win display
codaStage=$a8 ; renderer-only, 0..3
; text-mode scratch aliases renderer-only RAM, numbers use $c0-$fb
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
ColorPtr=$d8
; G1 game-only raster scratch; text mode overlays these addresses.
Green=$da
Gray=$db
StoneRow=$dc
StoneK=$dd
RowKernel=$df
; $e1-$fd game-only guard area


; audio clock/sfx live across bank switches; renderer scratch is mode-dependent

; bank 0 reserved, all banks share reset gateway
 org $0000
 rorg $f000
 jmp MusicFrame
 include "music_b.inc"
MusicEnd:
 org $0fb0
 rorg $ffb0
 jmp $f000
 org $0fc9
 rorg $ffc9
 jmp $f000
 org $0fd0
 rorg $ffd0
 bit $fff9
 jmp $f003
 org $0fe0
 rorg $ffe0
 bit $fff9
 jmp $f000
 org $0ffc
 rorg $fffc
 word $ffe0,$ffe0
; bank 1 logic
 org $1000
 rorg $f000
Logic:
 inc frame
 lda SWCHB
 and #1
 bne NoReset
 lda #1
 sta title
 lda #0
 sta slot
 sta busy
 sta won
 sta fireprev
 sta selected
 sta totalLo
 sta totalHi
 sta spent
 sta roomLo
 sta roomHi
 lda SWCHA
 and #$f0
 sta joyprev
 lda INPT4
 bmi ResetReleased
 lda #1
 bne ResetFireLatch
ResetReleased:
 lda #0
ResetFireLatch:
 sta fireprev
 jsr LoadRoom
 jmp ReturnRender
NoReset:
 lda title
 cmp #2
 bne ReadInput
 ; 720 frame coda; latch controls through the coda
 lda INPT4
 bmi CodaRelease
 lda #1
 bne CodaLatch
CodaRelease:
 lda #0
CodaLatch:
 sta fireprev
 lda SWCHA
 and #$f0
 sta joyprev
 lda codaLo
 bne CodaDec
 dec codaHi
CodaDec:
 dec codaLo
 lda codaLo
 ora codaHi
 bne CodaDone
 inc title
CodaDone:
 jmp ReturnRender
ReadInput:
 lda SWCHA
 and #$f0
 sta injoy
 lda INPT4
 bpl FirePoll
 jmp NoFire
FirePoll:
 lda fireprev
 beq FreshFire
 lda injoy
 sta joyprev
 jmp Tick
FreshFire:
 inc fireprev
 lda injoy
 sta joyprev
 lda title
 cmp #3
 bne NotResult
 lda #1
 sta title
 lda seed
 sta codeSelect
 lda #1
 sta selected
 jmp ReturnRender
NotResult:
 lda title
 beq NotTitle
 lda #0
 sta title
 sta slot
 sta totalLo
 sta totalHi
 sta spent
 sta roomLo
 sta roomHi
 lda selected
 bne ExplicitCode
 lda frame
 sec
 sbc #1 ; select code displayed on immediately preceding title frame
 sta codeSelect
ExplicitCode:
 lda codeSelect
 sta seed
 jsr LoadRoom
 jmp AdvanceCue
NotTitle:
 lda busy
 bne Restart
 lda won
 beq Restart
 lda slot
 cmp #14
 bne NextSlot
 lda #2
 sta title
 lda #<$02d0
 sta codaLo
 lda #>$02d0
 sta codaHi
 jmp ReturnRender
NextSlot:
 inc slot
 lda #0
 sta spent
 sta roomLo
 sta roomHi
 jsr LoadRoom
AdvanceCue:
 lda #7
 sta sfxID
 lda #4
 sta sound
 jmp ReturnRender
Restart:
 jsr LoadRoom
 lda #6
 sta sfxID
 lda #4
 sta sound
 jmp ReturnRender
NoFire:
 lda #0
 sta fireprev
 lda title
 cmp #1
 bne PollDirection
 lda SWCHB
 and #2
 bne PollDirection
 lda #0
 sta selected
PollDirection:
 lda injoy
 ora joyprev
 cmp #$f0
 bne NoFreshDirection
 lda injoy
 sta joyprev
 cmp #$f0
 bne JoyChanged
 jmp Tick
NoFreshDirection:
 lda injoy
 sta joyprev
 jmp Tick
JoyChanged:
 lda title
 cmp #1
 bne NotSelect
 ; laboratory title control: left=0 right=255 up/down +/-1
 lda injoy
 cmp #$b0
 bne SelectRight
 lda #0
 beq SetCode
SelectRight:
 cmp #$70
 bne SelectUp
 lda #255
 bne SetCode
SelectUp:
 cmp #$e0
 bne SelectDown
 inc codeSelect
 jmp SetSelected
SelectDown:
 cmp #$d0
 bne SelectDone
 dec codeSelect
 jmp SetSelected
SetCode:
 sta codeSelect
SetSelected:
 lda #1
 sta selected
SelectDone:
 jmp ReturnRender
NotSelect:
 lda title
 ora busy
 ora won
 bne TickJump
 ldx #3
FindDir:
 lda injoy
 cmp JoyTable,x
 beq Command
 dex
 bpl FindDir
TickJump:
 jmp Tick
Command:
 stx moveDir
 lda owl
 sta oldOwl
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
 jmp SlideLoop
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
 lda spent
 cmp limit
 bcs AtLimit
 inc spent
AtLimit:
 lda owl
 sta blocker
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
 jmp StartAnim
HuntMoved:
 sta shade
 lda animDir
 sta heading
StartAnim:
 lda #1
 sta busy
 jsr SetOwlPhase
 lda #0
 sta sfxID
 lda #6
 sta sound
 jmp ReturnRender
Tick:
 lda busy
 bne ActiveTick
 lda won
 beq ReturnRender
 lda winView
 beq ReturnRender
 dec winView
 jmp ReturnRender
ActiveTick:
 dec phase
 bne ReturnRender
 cmp #0 ; A stale, phase explicitly zero
 lda busy
 cmp #1
 bne ShadeDone
 lda renderOwl
 cmp owl
 beq OwlDone
 ldx moveDir
 clc
 adc Delta,x
 sta renderOwl
 jsr SetOwlPhase
 jmp ReturnRender
OwlDone:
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
ShadeDone:
 lda #0
 sta busy
 lda #4
 sta sfxID
 sta sound
 lda owl
 cmp stone
 bne ReturnRender
 inc won
 lda #90
 sta winView
 lda #5
 sta sfxID
 lda #14
 sta sound
 jsr Award
ReturnRender:
 jmp $ffc0
SetOwlPhase:
 ; 4 color clocks or scanlines/frame; double duration vertical and centre gap.
 lda renderOwl
 cmp owl
 beq ShortPhase
 lda moveDir
 and #1
 bne LongPhase
 lda renderOwl
 and #7
 ldx moveDir
 beq EastPhase
 cmp #4
 beq LongPhase
 bne ShortPhase
EastPhase:
 cmp #3
 bne ShortPhase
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
 lda origin
 cpx #0
 bne StepS
 and #7
 cmp #7
 beq Blocked
 bne StepCalc
StepS:
 cpx #1
 bne StepW
 cmp #40
 bcs Blocked
 bcc StepCalc
StepW:
 cpx #2
 bne StepN
 and #7
 beq Blocked
 bne StepCalc
StepN:
 cmp #8
 bcc Blocked
StepCalc:
 lda origin
 clc
 adc Delta,x
 cmp blocker
 beq Blocked
 sta candidate
 and #7
 tax
 lda Bit,x
 sta attemptMask
 lda candidate
 lsr
 lsr
 lsr
 clc
 adc occIndex
 tax
 lda Occ,x
 and attemptMask
 bne Blocked
 lda candidate
 rts
Blocked:
 lda origin
 rts
attemptMask=$a7
owlFrame=$a8
fieldColor=$a9
rowsLeft=$aa
Award:
 ldx map
 lda spent
 sec
 sbc MapL,x
 bcs HasExcess
 lda #0
HasExcess:
 tax
 lda ScoreLo,x
 sta roomLo
 clc
 adc totalLo
 sta totalLo
 lda ScoreHi,x
 sta roomHi
 adc totalHi
 sta totalHi
 lda slot
 cmp #14
 bne AwardDone
 lda totalHi
 cmp recordHi
 bcc AwardDone
 bne NewRecord
 lda totalLo
 cmp recordLo
 bcc AwardDone
 beq AwardDone
NewRecord:
 lda totalHi
 sta recordHi
 lda totalLo
 sta recordLo
 lda seed
 sta recordCode
AwardDone:
 rts
LoadRoom:
 ldx slot
 lda VariantBit,x
 and seed
 beq RoomIndex
 lda VariantMap,x
 tax
RoomIndex:
 stx map
 lda MapL,x
 clc
 adc #20
 sta limit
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
 lda #0
 sta won
 sta busy
 sta phase
 sta sound
 rts
JoyTable: byte $70,$d0,$b0,$e0
 include "logic.inc"
LogicEnd:
 org $1fb3
 rorg $ffb3
 jmp $f000
 org $1fc0
 rorg $ffc0
 bit $fff9
 jmp $f003
 org $1fe0
 rorg $ffe0
 bit $fff9
 jmp $f000
 org $1ffc
 rorg $fffc
 word $ffe0,$ffe0
; bank 2: prep, text and BCD tables
 org $2000
 rorg $f000
 jmp PrepFrame
 include "prep.inc"
PrepEnd:
 org $2f93
 rorg $ff93
 jmp $f000
 org $2f96
 rorg $ff96
 bit $fff9
 org $2fb0
 rorg $ffb0
 bit $fff7
 org $2fe0
 rorg $ffe0
 bit $fff9
 jmp $f000
 org $2ffc
 rorg $fffc
 word $ffe0,$ffe0
; bank 3: reconstructed Visual G renderer
 include "bank3.inc"
