; Generated from art_g.json and locked_maps.json; do not hand-edit.
MapPF: byte 0,6,12,18,24,30,36,42,48,54,60,66,72,78,84,90,96,102,108,114,120,126,132,138
PrepXPosG: byte 24,40,56,72,104,120,136,152
 align 256
TerrainNormalBlank:
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainNormalTreeFirst:
 byte $60,$60,$60,$60,$60,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$e0
 byte $e0,$e0,$e0,$e0,$60,$60,$60,$60,$20,$20,$20,$20,$00,$00
 ds 2,0
TerrainNormalTreeSecond:
 byte $06,$06,$06,$06,$06,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0e
 byte $0e,$0e,$0e,$0e,$06,$06,$06,$06,$02,$02,$02,$02,$00,$00
 ds 2,0
TerrainNormalTwoTrees:
 byte $66,$66,$66,$66,$66,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ee
 byte $ee,$ee,$ee,$ee,$66,$66,$66,$66,$22,$22,$22,$22,$00,$00
 ds 2,0
TerrainNormalStoneFirst:
 byte $00,$e0,$e0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$e0,$60,$20,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainNormalStoneFirstTreeSecond:
 byte $06,$e6,$e6,$f6,$f6,$ff,$ff,$ff,$ff,$ff,$ff,$ef,$6f,$2f,$0f,$0e
 byte $0e,$0e,$0e,$0e,$06,$06,$06,$06,$02,$02,$02,$02,$00,$00
 ds 2,0
TerrainNormalStoneSecond:
 byte $00,$0e,$0e,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0e,$06,$02,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainNormalTreeSecondEdgeGap:
 byte $06,$06,$06,$06,$06,$0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
 byte $0e,$0e,$0e,$0e,$06,$06,$06,$06,$02,$02,$02,$02,$00,$00
 ds 2,0
TerrainReverseBlank:
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainReverseTreeFirst:
 byte $06,$06,$06,$06,$06,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$07
 byte $07,$07,$07,$07,$06,$06,$06,$06,$04,$04,$04,$04,$00,$00
 ds 2,0
TerrainReverseTreeSecond:
 byte $60,$60,$60,$60,$60,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$70
 byte $70,$70,$70,$70,$60,$60,$60,$60,$40,$40,$40,$40,$00,$00
 ds 2,0
TerrainReverseTwoTrees:
 byte $66,$66,$66,$66,$66,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$77
 byte $77,$77,$77,$77,$66,$66,$66,$66,$44,$44,$44,$44,$00,$00
 ds 2,0
TerrainReverseStoneFirst:
 byte $00,$07,$07,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$07,$06,$04,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainReverseStoneFirstTreeSecond:
 byte $60,$67,$67,$6f,$6f,$ff,$ff,$ff,$ff,$ff,$ff,$f7,$f6,$f4,$f0,$70
 byte $70,$70,$70,$70,$60,$60,$60,$60,$40,$40,$40,$40,$00,$00
 ds 2,0
TerrainReverseStoneSecond:
 byte $00,$70,$70,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$f0,$70,$60,$40,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainReverseTreeFirstStoneSecond:
 byte $06,$76,$76,$f6,$f6,$ff,$ff,$ff,$ff,$ff,$ff,$7f,$6f,$4f,$0f,$07
 byte $07,$07,$07,$07,$06,$06,$06,$06,$04,$04,$04,$04,$00,$00
 ds 2,0
PFLeft1Lo:
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalTreeFirst,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalTreeSecond,<TerrainNormalBlank
 byte <TerrainNormalTreeSecond,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalBlank
 byte <TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalTwoTrees,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond
 byte <TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalTwoTrees,<TerrainNormalTreeFirst
 byte <TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank
 byte <TerrainNormalStoneSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalTwoTrees
 byte <TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalBlank
 byte <TerrainNormalTreeSecond,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalTreeFirst,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalTwoTrees,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
PFLeft2Lo:
 byte <TerrainReverseStoneSecond,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirstStoneSecond,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseStoneFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeSecond,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst
 byte <TerrainReverseTreeSecond,<TerrainReverseTwoTrees,<TerrainReverseTreeSecond,<TerrainReverseTreeFirst,<TerrainReverseStoneFirstTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseStoneSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseTreeSecond
 byte <TerrainReverseTreeSecond,<TerrainReverseStoneSecond,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseTreeSecond,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseStoneFirst,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseStoneSecond,<TerrainReverseBlank,<TerrainReverseStoneSecond,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst
 byte <TerrainReverseTreeSecond,<TerrainReverseTreeSecond,<TerrainReverseTreeFirst,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseStoneSecond,<TerrainReverseTreeFirst,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseStoneSecond
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
PFRight1Lo:
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalStoneFirst
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalTwoTrees,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalStoneFirst,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond
 byte <TerrainNormalStoneFirstTreeSecond,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalTreeFirst
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecondEdgeGap,<TerrainNormalTreeSecond,<TerrainNormalBlank
 byte <TerrainNormalTwoTrees,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalStoneFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalStoneFirst,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst
 byte <TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalTreeFirst
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTwoTrees,<TerrainNormalTreeSecond,<TerrainNormalTwoTrees,<TerrainNormalTreeFirst
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecondEdgeGap,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond
 byte <TerrainNormalStoneFirst,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
PFRight2Lo:
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseStoneFirst
 byte <TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseTwoTrees,<TerrainReverseStoneFirst,<TerrainReverseTreeFirst
 byte <TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst
 byte <TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseTwoTrees,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseStoneFirst,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseStoneFirst,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst
 byte <TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseStoneFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTwoTrees,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTwoTrees,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTwoTrees,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 align 256
ColorAct1:
 byte $b4,$b4,$b4,$b4,$b4,$b4,$b4,$b4,$b6,$b6,$b6,$b6,$b6,$b6,$b6,$b6
 byte $b6,$b6,$b6,$b6,$b6,$b6,$b8,$b8,$b8,$b8,$b8,$b8,$b8,$b8
 ds 2,0
ColorAct2:
 byte $34,$34,$34,$34,$34,$34,$34,$34,$36,$36,$36,$36,$36,$36,$36,$36
 byte $36,$36,$36,$36,$36,$36,$38,$38,$38,$38,$38,$38,$38,$38
 ds 2,0
ColorAct3:
 byte $a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6
 byte $a6,$a6,$a6,$a6,$a6,$a6,$a8,$a8,$a8,$a8,$a8,$a8,$a8,$a8
 ds 2,0
ColorWin1:
 byte $b8,$b8,$b8,$b8,$b8,$b8,$b8,$b8,$ba,$ba,$ba,$ba,$ba,$ba,$ba,$ba
 byte $ba,$ba,$ba,$ba,$ba,$ba,$bc,$bc,$bc,$bc,$bc,$bc,$bc,$bc
 ds 2,0
ColorWin2:
 byte $38,$38,$38,$38,$38,$38,$38,$38,$3a,$3a,$3a,$3a,$3a,$3a,$3a,$3a
 byte $3a,$3a,$3a,$3a,$3a,$3a,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c
 ds 2,0
ColorWin3:
 byte $a8,$a8,$a8,$a8,$a8,$a8,$a8,$a8,$aa,$aa,$aa,$aa,$aa,$aa,$aa,$aa
 byte $aa,$aa,$aa,$aa,$aa,$aa,$ac,$ac,$ac,$ac,$ac,$ac,$ac,$ac
 ds 2,0
ColorCoda0:
 byte $a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6
 byte $a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6,$a6
 ds 2,0
ColorCoda1:
 byte $a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4
 byte $a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4,$a4
 ds 2,0
ColorCoda2:
 byte $02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
 byte $02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
 ds 2,0
ColorCoda3:
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
ColorProfileLo:
 byte <ColorAct1,<ColorAct2,<ColorAct3,<ColorWin1,<ColorWin2,<ColorWin3,<ColorCoda0,<ColorCoda1
 byte <ColorCoda2,<ColorCoda3
ColorProfileHi:
 byte >ColorAct1,>ColorAct2,>ColorAct3,>ColorWin1,>ColorWin2,>ColorWin3,>ColorCoda0,>ColorCoda1
 byte >ColorCoda2,>ColorCoda3
