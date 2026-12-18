
Fri_Prep:
 lda Fri_inputRoute
 bmi Fri_DontCursor
 jsr Fri_ReadStick
Fri_DontCursor:
 lda #>Fri_BlankSprite
 sta Fri_candidateY
 jmp Fri_PrepWing
