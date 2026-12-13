; Generated from art_g.json and locked_maps.json; do not hand-edit.
MapPF: byte 0,6,12,18,24,30,36,42,48,54,60,66,72,78,84,90
; active phase tables relocated into pre-terrain page gap
MotionHi: byte >RuptureMotion0,>RuptureMotion1,>RuptureMotion2,>RuptureMotion3,>RuptureMotion0,>RuptureMotion1,>RuptureMotion2,>RuptureMotion3
RuptureKernelLo: byte <Rupture0Start,<RuptureStone0Start
RuptureKernelHi: byte >Rupture0Start,>RuptureStone0Start
WidthPaleX: byte 4,3,3,3,1,7,0,6
WidthVoidX: byte 4,3,3,3,3,5,2,4
PhaseOrderC: byte 4,5,5,6,4,7,6,7
 align 256
TerrainNormalBlank:
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainNormalTreeFirst:
 byte $00,$40,$40,$40,$40,$40,$e0,$e0,$e0,$e0,$e0,$e0,$60,$60,$60,$60
 byte $40,$40,$60,$60,$60,$60,$60,$40,$40,$40,$40,$40,$40,$00
 ds 2,0
TerrainNormalTreeSecond:
 byte $00,$04,$04,$04,$04,$04,$0e,$0e,$0e,$0e,$0e,$0e,$0c,$0c,$0c,$0c
 byte $04,$04,$0c,$0c,$0c,$0c,$0c,$04,$04,$04,$04,$04,$04,$00
 ds 2,0
TerrainNormalTwoTrees:
 byte $00,$44,$44,$44,$44,$44,$ee,$ee,$ee,$ee,$ee,$ee,$6c,$6c,$6c,$6c
 byte $44,$44,$6c,$6c,$6c,$6c,$6c,$44,$44,$44,$44,$44,$44,$00
 ds 2,0
TerrainNormalStoneFirst:
 byte $00,$40,$60,$60,$e0,$e0,$e0,$e0,$e0,$e0,$60,$60,$20,$20,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainNormalStoneFirstTreeSecond:
 byte $00,$44,$64,$64,$e4,$e4,$ee,$ee,$ee,$ee,$6e,$6e,$2c,$2c,$0c,$0c
 byte $04,$04,$0c,$0c,$0c,$0c,$0c,$04,$04,$04,$04,$04,$04,$00
 ds 2,0
TerrainNormalStoneSecond:
 byte $00,$04,$06,$06,$0e,$0e,$0e,$0e,$0e,$0e,$06,$06,$02,$02,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainNormalTreeSecondEdgeGap:
 byte $00,$04,$04,$04,$04,$04,$0e,$0e,$0e,$0e,$0e,$0e,$0c,$0c,$0c,$0c
 byte $04,$04,$0c,$0c,$0c,$0c,$0c,$04,$04,$04,$04,$04,$04,$00
 ds 2,0
TerrainReverseBlank:
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainReverseTreeFirst:
 byte $00,$02,$02,$02,$02,$02,$07,$07,$07,$07,$07,$07,$06,$06,$06,$06
 byte $02,$02,$06,$06,$06,$06,$06,$02,$02,$02,$02,$02,$02,$00
 ds 2,0
TerrainReverseTreeSecond:
 byte $00,$20,$20,$20,$20,$20,$70,$70,$70,$70,$70,$70,$30,$30,$30,$30
 byte $20,$20,$30,$30,$30,$30,$30,$20,$20,$20,$20,$20,$20,$00
 ds 2,0
TerrainReverseTwoTrees:
 byte $00,$22,$22,$22,$22,$22,$77,$77,$77,$77,$77,$77,$36,$36,$36,$36
 byte $22,$22,$36,$36,$36,$36,$36,$22,$22,$22,$22,$22,$22,$00
 ds 2,0
TerrainReverseStoneFirst:
 byte $00,$02,$06,$06,$07,$07,$07,$07,$07,$07,$06,$06,$04,$04,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainReverseStoneFirstTreeSecond:
 byte $00,$22,$26,$26,$27,$27,$77,$77,$77,$77,$76,$76,$34,$34,$30,$30
 byte $20,$20,$30,$30,$30,$30,$30,$20,$20,$20,$20,$20,$20,$00
 ds 2,0
TerrainReverseStoneSecond:
 byte $00,$20,$60,$60,$70,$70,$70,$70,$70,$70,$60,$60,$40,$40,$00,$00
 byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
 ds 2,0
TerrainReverseTreeFirstStoneSecond:
 byte $00,$22,$62,$62,$72,$72,$77,$77,$77,$77,$67,$67,$46,$46,$06,$06
 byte $02,$02,$06,$06,$06,$06,$06,$02,$02,$02,$02,$02,$02,$00
 ds 2,0
PFLeft1Lo:
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalTreeFirst,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTreeFirst
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalBlank
 byte <TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalTreeFirst,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond
 byte <TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalTreeFirst,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTwoTrees,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalTwoTrees,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
PFLeft2Lo:
 byte <TerrainReverseStoneSecond,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirstStoneSecond,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseStoneFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeSecond,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseTreeFirst
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseTreeFirst,<TerrainReverseStoneFirstTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseStoneSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseStoneSecond
 byte <TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseTreeSecond,<TerrainReverseTreeSecond,<TerrainReverseTreeFirst,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseStoneSecond
 byte <TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseTreeSecond
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseStoneSecond
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
PFRight1Lo:
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalStoneFirst
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalTwoTrees,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalTreeFirst,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalBlank,<TerrainNormalTreeSecond,<TerrainNormalTwoTrees,<TerrainNormalTreeSecond
 byte <TerrainNormalTwoTrees,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecondEdgeGap,<TerrainNormalTreeSecond,<TerrainNormalBlank
 byte <TerrainNormalTwoTrees,<TerrainNormalTreeSecond,<TerrainNormalTreeSecond,<TerrainNormalStoneFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeSecond
 byte <TerrainNormalStoneFirst,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalTreeFirst,<TerrainNormalBlank,<TerrainNormalBlank
 byte <TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank,<TerrainNormalBlank
PFRight2Lo:
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseStoneFirst
 byte <TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseTwoTrees,<TerrainReverseStoneFirst,<TerrainReverseTreeFirst
 byte <TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst
 byte <TerrainReverseTreeFirst,<TerrainReverseStoneFirst,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseTwoTrees,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseBlank,<TerrainReverseTreeFirst,<TerrainReverseTreeFirst,<TerrainReverseStoneFirst,<TerrainReverseBlank,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTreeSecond,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTwoTrees,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseTwoTrees,<TerrainReverseBlank
 byte <TerrainReverseBlank,<TerrainReverseTwoTrees,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank,<TerrainReverseBlank

; active tables relocated into unused F680..F6FF alignment gap
TopLByEvent: byte $ff,$ff,$ff,$ff,$ff,$0f,$ff,$ff,$ff,$ff,$c3,$ff,$ff,$3c,$81
TopRByEvent: byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$33,$ff,$ff,$ff,$f3,$ff,$ff,$e7
BottomLByEvent: byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$0f,$ff,$ff,$ff,$ff,$33,$ff,$ff
BottomRByEvent: byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$3f,$ff,$ff,$ff,$0f,$ff
HazardRows: byte $02,$02,$02,$04,$02,$05,$01,$01,$04,$04,$01,$04,$03,$00,$03,$ff
HazardX: byte $14,$74,$44,$54,$44,$74,$54,$44,$24,$34,$34,$14,$34,$74,$24,$00
HazardStone: byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$01,$00,$01,$00
