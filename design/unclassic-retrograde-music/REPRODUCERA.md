# Reproduktion av värd­analysen

Det här paketet innehåller observationer och konstruktion för ett tänkbart framtida native prov. Ingen 2600-ROM eller patch ingår. Hämta original-ROM och DASM-symbolfil från den orörda Native Technical Prototype II-leveransen i GitHub Issue #87 kommentar 7872318757. Benämningen candidate.sym i det äldre kompletta ZIP:et är originalets listing-symbolfil, inte en ny artefakt i detta uppdrag.

Kör från denna paketrots katalog:

    python3 analysis/audit_music.py /sökväg/frozen-prototype-II.bin /sökväg/candidate.sym /tmp/mellanrum-retro-audit

Koden verifierar exakt 16 384 byte och originalets SHA-256, läser enbart fryst ROM, jämför två sätt att bilda retrograden, provar loop- och FIRE-gränser, och visar planerade adressintervall och cykelankare. Syntaxskissen är inte en byggfil; ny native assemblering kräver uttryckligt mandat. NOTMODELL.json innehåller den oförstörda observationen av registervärden och det exakt förväntade omvända spelpartituret utan eventöverlagring. Använd modellen, inte PCM i omvänd byteordning, som framtida musikreferens.
