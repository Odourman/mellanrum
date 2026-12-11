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
armed=$b1
menuChoice=$b2
codeHigh=$b3
codaLo=$b4
codaHi=$b5
codeLow=$b6
prevFire=$b7
musicPage=$b8
musicParity=$b9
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
; $df-$fd game-only guard area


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
; mode title: 0 PLAY, 1 TITLE, 2 CODA, 3 MENU, 4 ENTRY, 5 REVEAL, 6 SHOW, 7 FINAL
Logic:
 inc frame
 lda SWCHB
 and #1
 bne SampleInput
 lda #1
 sta title
 lda #0
 sta slot
 sta cursor
 sta errorFlag
 sta menuChoice
 sta editDigits
 sta editDigits+1
 sta editDigits+2
 sta editDigits+3
 jsr LoadRoom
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
 bne IgnoreInput
 lda #1
 sta title
 jmp Disarm
CheckReveal:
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
 cmp #5
 bne CheckArmed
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
 jmp Command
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
 jmp Restart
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
 lda #3
 sta title
 lda #0
 sta menuChoice
 jmp Disarm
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
 sta title
 jsr LoadRoom
 lda #7
 sta sfxID
 lda #4
 sta sound
 jmp DisarmKeepCue
Restart:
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
Command:
 stx moveDir
 IF DAMAGE
 lda #0
 sta contactFlag
 ENDIF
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
 IF DAMAGE
 ; Last failed Step identifies the actual blocker after a legal glide.
 lda contactFlag
 beq SafeGlide
 lda warnFlag
 clc
 adc #1
 bne SavePending
SafeGlide:
 lda #0
SavePending:
 sta hurtPending
 ENDIF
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
 lda title
 bne ReturnRender
 lda busy
 beq ReturnRender
ActiveTick:
 dec phase
 bne ReturnRender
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
 IF DAMAGE
 beq WinSettled
 jmp DamageSettle
WinSettled:
 ; Settled stone win takes precedence over harm. Keep warning state internal.
 lda hurtPending
 beq WinNoContact
 lda #1
WinNoContact:
 sta warnFlag
 lda #0
 sta hurtPending
 ELSE
 bne ReturnRender
 ENDIF
 inc won
 lda #30
 sta winView
 lda #5
 sta title
 lda #0
 sta armed
 lda #5
 sta sfxID
 lda #14
 sta sound
ReturnRender:
 jmp $ffc0
 IF DAMAGE
DamageSettle:
 lda hurtPending
 cmp #2
 beq DamageFeedback
 sta warnFlag
 lda #0
 sta hurtPending
 lda warnFlag
 beq DamageDone
 lda #8
 sta sfxID
 lda #9
 sta sound
DamageDone:
 jmp ReturnRender
DamageFeedback:
 lda #1
 sta warnFlag
 lda #0
 sta hurtPending
 sta armed
 lda #30
 sta hurtDelay
 lda #9
 sta sfxID
 lda #20
 sta sound
 jmp ReturnRender
 ENDIF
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
 IF DAMAGE
 beq ContactBlocked
 ELSE
 beq Blocked
 ENDIF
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
 IF DAMAGE
 sta warnFlag
 sta hurtPending
 sta hurtDelay
 sta contactFlag
 ENDIF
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
