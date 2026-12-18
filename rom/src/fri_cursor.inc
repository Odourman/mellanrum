
Fri_ReadStick:
        lda #$FF
        sta Fri_moveTemp
        lda Fri_SWCHA
        and #$10
        bne Fri_TryLeft
        lda #3
        sta Fri_moveTemp
        jmp Fri_StickChosen
Fri_TryLeft:
        lda Fri_SWCHA
        and #$40
        bne Fri_TryDown
        lda #2
        sta Fri_moveTemp
        jmp Fri_StickChosen
Fri_TryDown:
        lda Fri_SWCHA
        and #$20
        bne Fri_TryRight
        lda #1
        sta Fri_moveTemp
        jmp Fri_StickChosen
Fri_TryRight:
        lda Fri_SWCHA
        and #$80
        bne Fri_StickChosen
        lda #0
        sta Fri_moveTemp
Fri_StickChosen:
        lda Fri_moveTemp
        cmp #$FF
        bne Fri_StickActive
        sta Fri_moveDir
        lda #0
        sta Fri_moveWait
        rts
Fri_StickActive:
        cmp Fri_moveDir
        beq Fri_StickHeld
        sta Fri_moveDir
        lda #12
Fri_SaveRepeat:
        sta Fri_moveWait
        jmp Fri_DoCursorMove
Fri_StickHeld:
        lda Fri_moveWait
        beq Fri_StickRepeat
        dec Fri_moveWait
        rts
Fri_StickRepeat:
        lda #6
Fri_SaveHeldRepeat:
        sta Fri_moveWait
 jmp Fri_DoCursorMove
