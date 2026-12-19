UC_LoadBank2:
 ldx ucMode
 cpx #8
 bcs UC_ReloadBank2
 lda frame
 sta ucRNGL
 eor #$ff
 sta ucRNGH
 lda frame
 and #7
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
UCOwl: byte $2e,$2c,$06,$07,$0e,$08,$28,$2a
UCShade: byte $02,$0c,$22,$04,$2b,$0e,$26,$0a
UCHeading: byte $01,$03,$03,$00,$01,$02,$03,$03
UCOcc: byte $5a,$60,$66,$6c,$72,$78,$7e,$84
