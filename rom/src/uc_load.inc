UC_LoadBank2:
 ldx ucMode
 cpx #8
 bcs UC_ReloadBank2
 lda frame
 sta ucRNGL
 eor #$ff
 sta ucRNGH
 lda frame
 and #1
 ora #8
 sta ucMode
 tax
UC_ReloadBank2:
 lda UCOwl-8,x
 sta owl
 sta renderOwl
 lda UCShade-8,x
 sta shade
 sta renderShade
 lda UCHeading-8,x
 sta heading
 sta renderHeading
 lda #27
 sta stone
 lda UCOcc-8,x
 sta occIndex
 jmp $ffd3
UCOwl: byte $03,$0f,$0e,$00,$2f,$04,$07,$00
UCShade: byte $13,$00,$1e,$06,$27,$03,$29,$2a
UCHeading: byte $00,$00,$01,$02,$02,$01,$03,$03
UCOcc: byte $5a,$60,$66,$6c,$72,$78,$7e,$84
