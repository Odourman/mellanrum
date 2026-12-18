; Exact PR70 donor code with local namespace. Not routed.
Fri_PlanAtlasStart:
Fri_BlankSprite:
        dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00
Fri_OwlB0:
        dc.b $24,$7E,$7E,$F7,$F7,$DB,$7E,$18,$00
Fri_OwlB1:
        dc.b $24,$BD,$FF,$F7,$F7,$DB,$7E,$18,$00
Fri_OwlB2:
        dc.b $24,$FF,$FF,$F7,$F7,$DB,$7E,$18,$00
Fri_OwlDown0:
        dc.b $1C,$7E,$FA,$67,$7F,$FA,$7E,$1C,$00
Fri_OwlDown1:
        dc.b $7C,$3E,$FA,$67,$7F,$FA,$3E,$7C,$00
Fri_OwlDown2:
        dc.b $7C,$7E,$FA,$67,$7F,$FA,$7E,$7C,$00
Fri_OwlUp0:
        dc.b $38,$7E,$5F,$FE,$E6,$5F,$7E,$38,$00
Fri_OwlUp1:
        dc.b $3E,$7C,$5F,$FE,$E6,$5F,$7C,$3E,$00
Fri_OwlUp2:
        dc.b $3E,$7E,$5F,$FE,$E6,$5F,$7E,$3E,$00
Fri_GlyphA:
        dc.b $24,$5A,$24,$18,$24,$42,$24,$18,$00
Fri_GlyphB:
        dc.b $08,$0C,$0E,$FF,$FF,$0E,$0C,$08,$00
Fri_CursorPlayNeutral:
        dc.b $00,$06,$06,$06,$06,$06,$06,$00
Fri_CursorPlayAccepted:
        dc.b $00,$04,$04,$04,$02,$02,$02,$00
Fri_CursorPlayDenied:
        dc.b $06,$00,$00,$06,$06,$00,$00,$06
Fri_CursorPlayIntercept:
        dc.b $02,$00,$04,$00,$04,$00,$02,$00
Fri_CursorIdle:
        dc.b $00,$3C,$42,$81,$81,$42,$3C,$00
Fri_CursorAck:
        dc.b $00,$04,$0C,$1C,$38,$70,$E0,$40
Fri_CursorDenied:
        dc.b $00,$81,$42,$24,$18,$24,$42,$81
Fri_CursorIntercept:
        dc.b $00,$99,$24,$42,$81,$18,$42,$99
Fri_CursorSpriteLo:
        dc.b <Fri_CursorIdle,<Fri_CursorAck,<Fri_CursorDenied,<Fri_CursorIntercept

