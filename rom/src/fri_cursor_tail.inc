Fri_DoCursorMove:
        ldx Fri_moveDir
        lda Fri_cursorX
        clc
        adc Fri_CursorDeltaX,x
        cmp #10
        bcs Fri_MoveY
        sta Fri_cursorX
Fri_MoveY:
        lda Fri_cursorY
        clc
        adc Fri_CursorDeltaY,x
        cmp #8
        bcs Fri_MoveDone
        sta Fri_cursorY
Fri_MoveDone:
        rts
