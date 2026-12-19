# Reproduktion: endast source/model

Installera standard C++17-kompilator och Python 3 med NumPy, SciPy, Pillow och ReportLab. Ingen Atari-assembler, ny ROM eller emulator används för modellen. Ett exakt **befintligt** Puzzle Rebalance II-BIN från [Google Drive](https://drive.google.com/file/d/19it6Zl9Bi7iZrU3_YZZ9Fcq_U07UvgM3/view), SHA-256 d9f851101a209e43ee71cb5c898920d5eca860219b013eed75a95f787077c925, behövs enbart för statisk kontroll av listing. Lämna det utanför arbetsmappen.

Kör från ZIP-roten:

    export OPENBLAS_NUM_THREADS=1
    sha256sum -c inputs/BASELINE_REFERENS.sha256
    g++ -O3 -std=c++17 src/search.cpp -o /tmp/unclassic_search
    /tmp/unclassic_search 100000 > results/search.csv
    python src/study.py
    python src/combine.py
    python src/stress.py
    python src/ablation.py
    python src/stream.py
    python src/inventory.py inputs/frozen.lst /absolut/bana/till/fryst-Puzzle-Rebalance-II.bin > results/bank-inventory.json
    python src/catalog.py

Periodiska fönster har bokstavsordning E,S,W,N och högst 192 kommandon. NPZ: varje *_graph har (uggla, P1-cell, P1-riktning, fyra kantmål, fyra kanttyper, avstånd). Kanttyp 0 blockerad, 1 säker, 2 död/omstart, 3 vinst. *_periodic: vinstflagga, antal dödsfall, fortfarande aktiv vid testslut. Övriga arrays: vinstens försöksnummer (0=ej vinst), debiterade glid, dödar, budgetomstarter. Seeds finns i stress.json per rum/policy. stream-raw.bin är en byte per kart-ID i tio separata sekvenser om 100 000. **Detta är inte en ROM.** Kart-ID 0–127 motsvarar maps.json i ordning. Atlas.hex är 32 rader × 14 byte packade data. Rummen skrivs inte av emulator. PDF kan få annan rå kontrollsumma vid ändrad version av typsnitt/ReportLab; jämför då data och renderingen. NPZ kan jämföras nyckel för nyckel och själva arrayerna över NumPy-versioner.

iteration1/ innehåller den P1-dominerade första omgången, vars senare band kombineras med tidiga band från omgång 2 i combine.py. Den misslyckade striktare mellanomgången är endast loggad. Slutversionens stress/atlas/katalog ligger en nivå ovanför. Död, SELECT, poäng, timing- och hårdvarubegränsningar redovisas uttryckligen som modell eller NOT_RUN. Projektets policy kräver nytt uttryckligt mandat före native experiment.
