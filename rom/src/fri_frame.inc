
Fri_Enter:
 ldx frame
 dex ; Legacy FRI seeds from pre-FIRE visual clock.
 lda musicPage
 pha
 lda musicRem
 pha
 txa
 pha
 lda #0
 ldx #$75
Fri_Clear:
 sta $80,x
 dex
 bpl Fri_Clear
 pla
 sta Fri_soundStep
 and #3
 tax
 jsr Fri_Load
 pla
 sta Fri_ScoreRemain
 pla
 sta Fri_ScoreBeat
 jsr Fri_AdvanceEntryAudio
 lda #1
 sta Fri_prevFire
 jmp Fri_InitialWait
Fri_Frame:
 lda #2
 sta VSYNC
 sta WSYNC
 sta WSYNC
 sta WSYNC
 lda #0
 sta VSYNC
 lda #43
 sta TIM64T
 jsr Fri_Control
 lda Fri_ackFrames
 beq Fri_NoAck
 dec Fri_ackFrames
Fri_NoAck:
 lda Fri_introFrames
 beq Fri_BeatWait
 dec Fri_introFrames
 bne Fri_Clock
 beq Fri_Beat
Fri_BeatWait:
 dec Fri_beatFrames
 bne Fri_Clock
Fri_Beat:
 lda #4
 ldx Fri_polarity
 beq Fri_Four
 lda #6
Fri_Four:
 inc Fri_phaseAge
 cmp Fri_phaseAge
 bne Fri_KeepPhase
 lda #0
 sta Fri_phaseAge
 lda Fri_phase
 eor #1
 sta Fri_phase
Fri_KeepPhase:
 inc Fri_beat
 jsr Fri_MoveOwl
 lda #72
 sta Fri_beatFrames
Fri_Clock:
 inc Fri_soundStep
 jmp $ffd6
Fri_InitialWait:
 lda INTIM
 bne Fri_InitialWait
 sta WSYNC
 jmp Fri_Frame
Fri_Wait:
 lda INTIM
 bne Fri_Wait
 sta WSYNC
 sta WSYNC
 jmp Fri_Frame
