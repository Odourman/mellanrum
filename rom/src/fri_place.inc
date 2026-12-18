
Fri_PlaceObjects:
Fri_PlaceActive:
        lda #$04
        sta Fri_NUSIZ1       
        lda Fri_owlX
        asl
        asl
        asl
        asl
        clc
        adc #4
Fri_AutoPositionDone:
        ldx #0           
        jsr Fri_PositionOne
        lda Fri_stoneX
        asl
        asl
        asl
        asl
        clc
        adc #2           
        ldx #1           
        jsr Fri_PositionOne
        
        
        lda Fri_cursorX
        asl
        asl
        asl
        asl
        nop
        nop
        ldx #2           
        jsr Fri_PositionOne
        
        
        lda Fri_cursorX
        asl
        asl
        asl
        asl
        clc
        adc #12
        ldx #4           
        jsr Fri_PositionOne
 jmp Fri_MarkerPosition
