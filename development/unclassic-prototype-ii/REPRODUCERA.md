# Reproducera utvecklarproven

Paketet innehåller en spelbar ROM, källkod, emulatorloggar, kontrolltaper och rådata. Det finns inget krav att bygga för att spela. Råmodellens katalog och testtaper kan avslöja lösningar.

## Binär

Verifiera hela paketet från dess rot med sha256sum -c SHA256SUMS. ROM-hash ska vara 5112cc17ad0ae8e32cf0eb9a85be9a540ecb7a521b163c966ad459fd3bf20de2.

Hämta den av projektet godkända toolchainen från https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F och kör dess SMOKE enligt toolchainens instruktioner. VERSIONS i evidence/build anger de använda versionerna. Två rena DASM-byggen genereras med:

    bash tools/native-build.sh /sökväg/till/kit/bin/dasm rom/src /tmp/mellanrum-två-byggen

## Stella: faktisk referenskärna och kontrolltaper

Linux amd64, C++17 och libdl. Bokförande callback tillför ingen indata eller RAM-ändring i de ordinarie testerna. Samma ROM och laddade input används i bägge emulatorerna.

    g++ -O3 -std=c++17 tools/fast_uc.cpp -ldl -o /tmp/mellanrum-replay
    /tmp/mellanrum-replay tools/observer-final.so MELLANRUM_UNCLASSIC_PROTO_II_NTSC_F6.bin evidence/classic-idle/01/idle.tape /tmp/mellanrum-rum01.raw

Varje rådatapost är 136 byte: 128 RIOT-RAM, två rasterbyte, två stackobservationsbyte, två PCM-antalbyte, en bildcallbackräknare och en boolesk bildvaliditet. Alla heltal i formatet är little-endian. Stack i paketet kvalificeras från Gopher:s CPU- och F6-observationer, inte från den snabba Stella-tapereplayens stapel-fält. För CLASSIC-idle använd respektive rumskatalogs neutraltest efter den verkliga prefixlängden. Råfilernas exakta SHA sparas i varje result.json före gzip-komprimering.

För ett nytt nativepass om 250 naturliga vinster från kallstart:

    g++ -O3 -std=c++17 tools/play.cpp -ldl -o /tmp/mellanrum-vinn
    /tmp/mellanrum-vinn tools/observer-final.so MELLANRUM_UNCLASSIC_PROTO_II_NTSC_F6.bin /tmp/mellanrum-input.tape 250 run 0

De fyra använda cold-start-tiderna i tilläggsbildrutor var 0, 11, 27 och 93. Ingen RAM-deponering i dessa prov. När saturation.cpp används är exakt en förladdning av BCD-poäng avsiktlig; det är inte del av de 1 000 naturliga vinsterna.

## Gopher2600 och modeller

Bygg tools/trace-gopher.go mot samma kvalificerade projektkälla av Gopher2600 som evidensen. Den länkade motorn är omodifierad. Kör den med ROM, inputtape och ny TSV-utdata. Ta evidence/try.tape för den 6 213 bilder långa native rumssekvensen och evidence/native/panel.tape för det fysiska knappfallet. De lagrade .bus-spåren är faktisk TIA/RIOT-busobservation; råresultaten och kontrolltaperna finns i evidence. CLASSIC-katalogen i evidence/audio innehåller grundtape, 60 riktade kontrolltaper, reducerad native data och reproduktionsnoter.

Kör Python-script tools/sequence.py för modellens 1 048 576 kartval. Karturvalet och den exakta rörelsegrafen kan byggas om med model/qualify.py och arkiverade beroenden under model/reference/. Se model/README.md för beroenden. I ZIP finns autentisk gameplayvideo plus den ursprungliga 31 440 Hz stereo PCM-strömmen innan videons AAC-kodning.
