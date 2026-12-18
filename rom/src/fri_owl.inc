
Fri_PassableCandidate:
        lda Fri_candidateX
        cmp Fri_stoneX
        bne Fri_TryExitOverride
        lda Fri_candidateY
        cmp Fri_stoneY
        beq Fri_PassYes
Fri_TryExitOverride:
        lda Fri_candidateX
        cmp Fri_exitX
        bne Fri_CheckTreeCell
        lda Fri_candidateY
        cmp Fri_exitY
        beq Fri_PassYes
Fri_CheckTreeCell:
        lda Fri_candidateX
        cmp #5
        bcc Fri_CandidateLeft
        eor #$FF
        clc
        adc #10
Fri_CandidateLeft:
        tax
        ldy Fri_candidateY
        lda Fri_mapRows,y
        and Fri_BitMask,x
        beq Fri_IsBaseClear
        lda Fri_phase
        bne Fri_PassYes
        jmp Fri_PassNo
Fri_IsBaseClear:
        lda Fri_phase
        beq Fri_PassYes
        
        
Fri_PassNo:
        clc
        rts
Fri_PassYes:
        sec
        rts

Fri_MoveOwl:
        lda #0
Fri_MoveOwlZero:
        sta Fri_attempt
Fri_TryOwlDirection:
        ldx Fri_attempt
        lda Fri_owlDir
        clc
        adc Fri_TurnOffset,x
        and #3
        sta Fri_candidateD
        tax
        lda Fri_owlX
        clc
        adc Fri_DeltaX,x
        cmp #10
        bcs Fri_OwlTryNext
        sta Fri_candidateX
        lda Fri_owlY
        clc
        adc Fri_DeltaY,x
        cmp #8
        bcs Fri_OwlTryNext
        sta Fri_candidateY
        jsr Fri_PassableCandidate
        bcc Fri_OwlTryNext
        
        lda Fri_owlX
        cmp Fri_stoneX
        bne Fri_UpdateOwlCell
        lda Fri_owlY
        cmp Fri_stoneY
        beq Fri_AlreadyOnStone
Fri_UpdateOwlCell:
        lda Fri_candidateX
        sta Fri_owlX
        lda Fri_candidateY
        sta Fri_owlY
        lda Fri_candidateD
        sta Fri_owlDir
        sta Fri_renderDir
        lda Fri_owlX
        cmp Fri_stoneX
        bne Fri_OwlNoExit
        lda Fri_owlY
        cmp Fri_stoneY
        bne Fri_OwlNoExit
        lda #1
        sta Fri_waitFrames      
        lda Fri_polarity
        beq Fri_RotateClockwise
        lda Fri_owlDir
        clc
        adc #3
        and #3
        sta Fri_owlDir
        jmp Fri_OwlNoExit
Fri_RotateClockwise:
        inc Fri_owlDir
        lda Fri_owlDir
        and #3
        sta Fri_owlDir
        jmp Fri_OwlNoExit
Fri_AlreadyOnStone:
        lda Fri_candidateX
        sta Fri_owlX
        lda Fri_candidateY
        sta Fri_owlY
        lda Fri_candidateD
        sta Fri_owlDir
        sta Fri_renderDir
        jmp Fri_OwlNoExit
Fri_OwlTryNext:
        inc Fri_attempt
        lda Fri_attempt
        cmp #4
        beq Fri_OwlNoExit
        jmp Fri_TryOwlDirection
Fri_OwlNoExit:
        rts


Fri_DeltaX:
        dc.b $01,$00,$FF,$00
Fri_DeltaY:
        dc.b $00,$01,$00,$FF
Fri_TurnOffset:
        dc.b $00,$01,$03,$02
Fri_BitMask:
        dc.b $01,$02,$04,$08,$10
