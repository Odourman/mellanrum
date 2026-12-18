Fri_MarkerPosition:
        lda #$20        
        sta Fri_NUSIZ0
        
        
        
        
        
        ldx #0
        lda Fri_ackFrames
        beq Fri_MarkerStyleChosen
Fri_MarkerAckActive:
        ldx Fri_ackType
        cpx #2           
        beq Fri_MarkerStyleChosen
Fri_MarkerCheckFireXY:
        lda Fri_cursorX
        cmp Fri_fireX
        bne Fri_MarkerAtNewCell
        lda Fri_cursorY
        cmp Fri_fireY
        beq Fri_MarkerStyleChosen
Fri_MarkerAtNewCell:
        ldx #0           
Fri_MarkerStyleChosen:
        lda Fri_CursorPlayLo,x
        sta Fri_candidateX       
        sta Fri_WSYNC
        sta Fri_HMOVE
Fri_NoObjects:
        rts

Fri_PositionOne:
        sta Fri_WSYNC
        sec
Fri_Position15:
        sbc #15
        bcs Fri_Position15
        eor #7
        asl
        asl
        asl
        asl
        sta Fri_HMP0,x
        sta Fri_RESP0,x
        rts
Fri_CursorPlayLo:
        dc.b <Fri_CursorPlayNeutral,<Fri_CursorPlayAccepted,<Fri_CursorPlayDenied,<Fri_CursorPlayIntercept
