# Adress- och cykelskiss (inte assemblerad)

Schematiska 6507-instruktioner; rena ankarprover på fryst ROM finns i audit_music.py. Förslagets kod ska inte byggas eller infogas före separat mandat.

    ; Bank 0, BeatReady $F00B. A=0 fortsätter att betyda PLAY.
        LDA title
        BEQ PlayBridge
        CMP #2
        BEQ CodaBridge
        BNE LegacyEntry       ; ovillkorlig här: Z=0
    CodaBridge:
        JMP CodaAudio
    PlayBridge:
        JMP PlayRoute
    LegacyEntry:
        LDX musicPage
        NOP
    ; LegacyCampaignAudio flyttar en byte till F01E, men exekverar på samma cykel.
    ; I slutet av Codan flyttar gamla JMP vid F0ED till F0EE och blir BNE ClockNext.
    ; Fast BassC-adress F0F0 behålls. Slutprovet måste verifera alla branch cycles.

    ; Bank 0, PlayRoute vid F624; slut inklusive F63E, 27 byte.
    PlayRoute:
        LDX map
        CPX #15
        BEQ UCCheck
        JMP NewScore
    UCCheck:
        BIT INPT4
        BMI UCReady
        JMP MuteEntry         ; befintliga LDY musicRem vid F526; A fortfarande 0
    UCReady:
        LDA #<RoomScore10
        STA numLo
        LDA #>RoomScore10
        STA numHi
        JMP PhaseRead

    ; Bank 0, PhaseRead vid F6E0; slut inklusive F6F3, 20 byte.
    PhaseRead:
        LDA musicPage
        AND #31
        ASL
        LDY.w musicRem        ; 1 extra CPU-cykel mot ZP för uttrycklig kompensation
        CPY #26
        BCS PairHalf
        ORA #1
    PairHalf:
        EOR #$3F
        TAY
        JMP PairLoad          ; befintlig LDA (numLo),Y vid F555

Jämför originalets sammanslagna kod: BeatReady→PLAY 3+3+2+3+3+2+3 = 19; BeatReady→Legacy 17; BeatReady→Coda 13. Samma ankartider med denna skiss. Alla index till befintlig partituradress är sidan $FB: från FB80 via 0–63 till FBBF. Föreslagen metod skickar exakt samma klang- och volumenvelopper som motorn redan använder (TIA AUDC/AUDF/AUDV); inget nytt klock- eller RAM-ägarskap.
