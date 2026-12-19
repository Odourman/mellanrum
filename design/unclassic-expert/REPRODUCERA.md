# Expertatlas – reproduktion (SOURCE_ONLY)

Det här är pusseldesign och verifierbar matematik, inte en spelbar ROM. Datatabellen i hardware är inte körbar kod. Katalogen innehåller kartbilder utan facit; facit och råspår som kan avslöja lösningar är separata i ZIP.

## Identiteter

Utgångspunkt: Native Technical Prototype II, GitHub Issue #87 kommentar 7872318757. Källcommit 724e7eac5a38e02dc34312fffcb7fe87ba797116, fryst ROM-hash 5112cc17ad0ae8e32cf0eb9a85be9a540ecb7a521b163c966ad459fd3bf20de2; Puzzle Rebalance II frysreferens 1e6fadc0a379f5c2f52b0c08e6b1d1b5d5ed9e81, d9f851101a209e43ee71cb5c898920d5eca860219b013eed75a95f787077c925. Den gamla kartatlasen och jämförelsens frysta CLASSIC-geometrier finns i reference/ och SHA-manifestet.

## Reproduktion från ZIP-roten

Python 3, numpy, scipy och reportlab; C++17 för sökning och UCT. Inga emulatorprov körs för detta designpaket.

1. Kör sha256sum -c SHA256SUMS.
2. Kör python audit/exact.py reference/atlas-128.json /tmp/unclassic-old och python audit/exact.py reference/classic-rebalance-ii.json /tmp/unclassic-classic. Den förra omvärderar även de tidigare ej aktiva varianterna med Prototype II:s P2-lås; den senare bevarar frysta CLASSIC-händelseprofiler.
3. Kör python audit/exact.py design/FINAL_SELECTION.json /tmp/unclassic-expert new. För varje start indexeras P1, uggla och P2 och två grafimplementeringar jämför varje kant. Filen PROFILES innehåller bara profiler och SOLUTIONS är facit. RAW.npz innehåller adjacens, kantklass, avstånd och bitpackad budgeträckvidd.
4. Kör python audit/sequence.py /tmp/unclassic-expert/MAPS.json. Den förkastade stride-1-varianten finns separat som diagnostisk jämförelse. Kör python audit/sensitivity.py /tmp/unclassic-expert/MAPS.json för de oaktiverade enträdsproven.
5. Kompilera search/expert.cpp med g++ -O3 -std=c++17 och se search/README.md för exakta sökfrön och loggar. Search- och preflight-data ändrar inte den frysta designens ordning; rekommenderat atlasindex är finalt MAPS.json.
6. Kompilera policies/uct.cpp enligt policies/METOD.md och kör policies/diagnose.py med de verifierade kartfilerna; experimentets storlek, fröning, villkor och resultat finns i policies. Kombinera exact/profil med audit/combined.py. Modellresultat är inte oberoende produktverifiering.
7. Utför den statiska datapaketeringen utan nya ROM-byggen: python hardware/placement.py /tmp/unclassic-expert/MAPS.json /sökväg/till/fryst-prototype-II.bin /tmp/unclassic-placement. Skriptet verifierar originalets SHA och tomma intervall och skriver data-hex och placeringsmanifest; filen blir aldrig en ROM.
8. Bygg katalogen med python audit/catalog.py /tmp/unclassic-expert/MAPS.json /tmp/unclassic-expert/PROFILES.json /tmp/unclassic-expert-katalog.pdf.
