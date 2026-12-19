; Bank 0 title-only input gate. SEI already set; no stack or clock changes.
UC_TitleFrame:
 lda title
 beq UC_ScoreBump
 lda SWCHB
 and #2
 beq UC_SelectDown
 lda #0
 bit ucLatch
 bmi UC_TitleArm
 sta ucLatch
 lda fireprev
 beq UC_TitleIdle
 lda prevFire
 bne UC_TitleIdle
 jmp $ffd9
UC_TitleArm:
 ldx fireprev
 bne UC_TitleIdle
 sta ucLatch
 jmp MusicFrame
UC_SelectDown:
 lda ucLatch
 bne UC_TitleIdle
 lda #1
 sta ucLatch
 lda ucMode
 eor #1
 sta ucMode
UC_TitleIdle:
 jmp MusicFrame
UC_ScoreBump:
 lda #32
 sta winView
 lda #UC_SCORE
 sta title
 ldx #0
 sed
UC_ScoreCarry:
 lda ucScore0,x
 sec
 adc #0
 sta ucScore0,x
 bcc UC_ScoreReady
 inx
 cpx #3
 bcc UC_ScoreCarry
 lda #$99
 sta ucScore0
 sta ucScore1
 sta ucScore2
UC_ScoreReady:
 cld
 jsr UC_Next
 jmp MusicFrame
