; Exact PR70 donor code with local namespace. Not routed.
Fri_PlanHelpersStart:
Fri_NumberEntry:
        lda Fri_mode
        cmp #3
        bcs Fri_PlainTop
Fri_PlainTop:
        ldx #14
Fri_Top16:
        sta Fri_WSYNC
        dex
        bne Fri_Top16
        jmp Fri_NumberContinue
Fri_HUDCoarseDelay:
        dex
        bpl Fri_HUDCoarseDelay
        ldy #7
        bcc Fri_HUDCoarseEnd
Fri_HUDCoarseEnd:
        rts
Fri_SelectOwlBand:
        ldx Fri_slot1Due
        bmi Fri_NoOwlOnRow
        cmp Fri_slot1Due
        bne Fri_NoOwlOnRow
        lda Fri_mode
        cmp #3
        bne Fri_OwlPresent
        lda Fri_codaHi
        bne Fri_OwlPresent
        lda Fri_codaLo
        cmp #128
        bcc Fri_NoOwlOnRow
Fri_OwlPresent:
        lda Fri_workX
        bne Fri_SetOwlPtr
Fri_NoOwlOnRow:
        lda #<Fri_BlankSprite
Fri_SetOwlPtr:
        sta Fri_sprite0Ptr
        lda #>Fri_BlankSprite
        sta Fri_sprite0Ptr+1
        lda #0
        rts

