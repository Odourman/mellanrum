
Fri_Control:
 lda #$80
 sta Fri_inputRoute
 lda SWCHB
 and #2
 bne Fri_SelectUp
 lda Fri_prevSelect
 bne Fri_CheckFire
 inc Fri_prevSelect
 lda Fri_room
 sec
 sbc #10
 tax
 jsr Fri_Load
 lda INPT4
 asl
 lda #0
 bcs Fri_SelectSave
 lda #1
Fri_SelectSave:
 sta Fri_prevFire
 rts
Fri_SelectUp:
 lda #0
 sta Fri_prevSelect
Fri_CheckFire:
 lda INPT4
 bmi Fri_FireReleased
 lda Fri_prevFire
 bne Fri_Cursor
 jmp Fri_FireNew
Fri_FireReleased:
 lda #0
 sta Fri_prevFire
Fri_Cursor:
 lsr Fri_inputRoute
 rts
