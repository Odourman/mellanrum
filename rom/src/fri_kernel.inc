; Exact PR70 donor code with local namespace. Not routed.
Fri_PlanKernelStart:
Fri_RenderPlay:
        lda #$11       
        sta Fri_CTRLPF
        lda #0
        sta Fri_GRP0
        sta Fri_GRP1
        sta Fri_ENABL
        sta Fri_ENAM0
        lda Fri_phase
        beq Fri_NormalPhaseHUD
        lda #$F0
        bne Fri_HavePhaseHUD
Fri_NormalPhaseHUD:
        lda #$A0
Fri_HavePhaseHUD:
        sta Fri_PF0
        lda #0
        sta Fri_PF1
        lda Fri_slot0Key
        cmp #$FF
        beq Fri_NoHUDSlot0
        lda #$80
        sta Fri_PF1
Fri_NoHUDSlot0:
        lda Fri_slot1Key
        cmp #$FF
        beq Fri_NoHUDSlot1
        lda Fri_PF1
        ora #$20
        sta Fri_PF1
Fri_NoHUDSlot1:
        ldx Fri_presence
        lda Fri_PresenceHUD,x
        sta Fri_PF2
        sta Fri_WSYNC        
        ldx Fri_renderDir
        lda Fri_OwlReflect,x
        sta Fri_REFP0
        jmp Fri_NumberEntry
Fri_NumberContinue:
        lda #0
        sta Fri_rowIndex
        sta Fri_pfIndex
        lda Fri_moveTemp
        sta Fri_workY          
Fri_NextRow:
        
        
        sta Fri_WSYNC
        ldy Fri_pfIndex
        iny
        iny
        nop
        lda #$60
        nop
        sta Fri_PF0
        nop
        lda Fri_pfbuf,y
        sta Fri_PF1
        iny
        lda Fri_pfbuf,y
        sta Fri_PF2
        lda #0
        sta Fri_GRP0
        sta Fri_GRP1
        sta Fri_ENABL
        sta Fri_ENAM0
        
        sta Fri_WSYNC
        lda Fri_rowIndex
        ora #8
        jsr Fri_SelectOwlBand
Fri_OwlRowChosen:
        
        ldy #7
        lda (Fri_sprite0Ptr),y
        ldy Fri_pfIndex
        sta Fri_WSYNC
        sta Fri_GRP0
        lda #$F0
        nop
        sta Fri_PF0
        nop
        lda Fri_pfbuf,y
        and #$7D          
        sta Fri_PF1
        iny
        lda Fri_pfbuf,y
        and #$3E          
        ldx Fri_shadowOn
        beq Fri_NoCrownShadow
        ldx Fri_workY
        ora Fri_ShadowCrownOr,x
        and Fri_ShadowCrownAnd,x
Fri_NoCrownShadow:
        sta Fri_PF2
        
        ldy #6
        lda (Fri_sprite0Ptr),y
        sta Fri_WSYNC
        sta Fri_GRP0
        lda Fri_rowIndex
        cmp Fri_exitY
        bne Fri_NoSymbolBOnRow
        lda Fri_mode
        cmp #4           
        beq Fri_NoSymbolBOnRow
        lda #<Fri_GlyphB
        sta Fri_pfPtr
        lda #>Fri_GlyphB
        sta Fri_pfPtr+1
        jmp Fri_SymbolBReady
Fri_NoSymbolBOnRow:
        lda #<Fri_BlankSprite
        sta Fri_pfPtr
        lda #>Fri_BlankSprite
        sta Fri_pfPtr+1
Fri_SymbolBReady:
        
        ldy #5
        lda (Fri_sprite0Ptr),y
        sta Fri_WSYNC
        sta Fri_GRP0
        
        
        
        lda Fri_rowIndex
        cmp Fri_cursorY
        beq Fri_MarkerCurrentRow
        lda #<Fri_BlankSprite
        sta Fri_markerPtr
        lda #>Fri_BlankSprite
        sta Fri_markerPtr+1
        jmp Fri_MarkerGateDone
Fri_MarkerCurrentRow:
        lda Fri_candidateX
        sta Fri_markerPtr
        lda Fri_candidateY
        sta Fri_markerPtr+1
Fri_MarkerGateDone:
        lda Fri_workY
        sta Fri_candidateD    
        inc Fri_workY         
        
        
        
        ldy #4
        lda (Fri_sprite0Ptr),y
        sta Fri_WSYNC
        sta Fri_GRP0
        lda Fri_rowIndex
        cmp Fri_stoneY
        bne Fri_NoSymbolAOnRow
        lda #<Fri_GlyphA
        sta Fri_sprite1Ptr
        lda #>Fri_GlyphA
        sta Fri_sprite1Ptr+1
        jmp Fri_SymbolAReady
Fri_NoSymbolAOnRow:
        lda #<Fri_BlankSprite
        sta Fri_sprite1Ptr
        lda #>Fri_BlankSprite
        sta Fri_sprite1Ptr+1
Fri_SymbolAReady:
        ldy #3
        lda (Fri_sprite0Ptr),y
        ldy Fri_pfIndex
        sta Fri_WSYNC
        sta Fri_GRP0
        lda #$F0
        nop
        sta Fri_PF0
        nop
        lda Fri_pfbuf,y
        sta Fri_PF1
        iny
        lda Fri_pfbuf,y
        ldx Fri_shadowOn
        beq Fri_NoWideCrownShadow
        ldx Fri_workY
        ora Fri_ShadowCrownOr,x
        and Fri_ShadowCrownAnd,x
Fri_NoWideCrownShadow:
        sta Fri_PF2
        ldy #2
        lda (Fri_sprite0Ptr),y
        sta Fri_WSYNC
        sta Fri_GRP0
        ldy #1
        lda (Fri_sprite0Ptr),y
        sta Fri_WSYNC
        sta Fri_GRP0
        ldy #0
        lda (Fri_sprite0Ptr),y
        sta Fri_WSYNC
        sta Fri_GRP0
        lda Fri_rowIndex
        jsr Fri_SelectOwlBand
        
        ldy Fri_pfIndex
        sta Fri_WSYNC
        sta Fri_GRP0
        iny
        iny
        nop
        lda #$60
        nop
        sta Fri_PF0
        nop
        lda Fri_pfbuf,y
        sta Fri_PF1
        iny
        lda Fri_pfbuf,y
        ldx Fri_shadowOn
        cpx #2              
        bne Fri_NoStemShadow
        ldx Fri_candidateD
        ora Fri_ShadowStemOr,x
        and Fri_ShadowStemAnd,x
Fri_NoStemShadow:
        sta Fri_PF2
        lda #0
        sta Fri_ENABL
        sta Fri_ENAM0
        lda Fri_attempt          
        ldx #9
Fri_Stem13:
        sta Fri_WSYNC
        sta Fri_COLUP1          
        ldy Fri_SpriteRowIndex,x
        lda (Fri_sprite0Ptr),y
        sta Fri_GRP0
        lda (Fri_sprite1Ptr),y
        sta Fri_GRP1          
        
        
        nop
        nop
        
        
        
        lda (Fri_markerPtr),y
        sta Fri_ENAM0
        nop
        nop
        nop
        nop
        lsr
        sta Fri_ENABL
        lda Fri_workKey        
        sta Fri_COLUP1          
        lda (Fri_pfPtr),y
        sta Fri_GRP1          
        lda Fri_attempt        
        dex
        cpx #1
        bne Fri_Stem13           
        
        
        
Fri_StemLastBlank:
        sta Fri_WSYNC
        ldy Fri_SpriteRowIndex,x
        lda (Fri_sprite0Ptr),y
        sta Fri_GRP0
        lda (Fri_sprite1Ptr),y
        sta Fri_GRP1
        nop                  
        jmp Fri_StemLastFast
Fri_StemLastFast:
        lda Fri_pfIndex
        clc
        adc #4
        sta Fri_pfIndex
        inc Fri_rowIndex
        lda Fri_rowIndex
        cmp #8
        beq Fri_AllRowsFinished
        jmp Fri_NextRow
Fri_AllRowsFinished:
        
        lda #0
        sta Fri_GRP0
        sta Fri_GRP1
        sta Fri_ENABL
        sta Fri_ENAM0
        sta Fri_PF0
        lda Fri_polarity
        beq Fri_PolarityLeft
        lda #$02
        bne Fri_PolarityReady
Fri_PolarityLeft:
        lda #$01
Fri_PolarityReady:
        sta Fri_PF2
        lda #$44
        sta Fri_PF1
        
        
        
        
        
        
        sta Fri_WSYNC
        ldx #0
        stx Fri_REFP0        
Fri_HUDCheckAck:
        lda Fri_ackFrames
        beq Fri_HUDChoose
        ldx Fri_ackType
Fri_HUDChoose:
        lda Fri_CursorSpriteLo,x
        sta Fri_sprite0Ptr
        lda #>Fri_CursorIdle
        sta Fri_sprite0Ptr+1
        
        
        
        
        ldx Fri_fireX
        cpx #7
        bcc Fri_HUDCoarseReady
        inx
Fri_HUDCoarseReady:
        cpx #10
        sta Fri_WSYNC
        jsr Fri_HUDCoarseDelay
        sta Fri_RESP0
Fri_HUDIcon8:
        sta Fri_WSYNC
        
        
        
        
Fri_HUDNoQueuedRow:
        lda (Fri_sprite0Ptr),y
Fri_HUDGlyphReady:
        sta Fri_GRP0
        dey
        bpl Fri_HUDIcon8
        lda #0
        sta Fri_GRP0
        ldx #5             
Fri_HUDBottom7:
        sta Fri_WSYNC
        dex
        bne Fri_HUDBottom7
        rts







