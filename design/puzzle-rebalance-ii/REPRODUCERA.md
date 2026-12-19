# Reproduktion: SOURCE_ONLY
Kräver Python 3, NumPy och SciPy. Inget ROM-bygge, emulator eller Atari-verktyg behövs. Kör från arkivroten:

```sh
export OPENBLAS_NUM_THREADS=1
python design.py 2300
rm -f results/selected.json
python evaluate.py
python verify.py
python sensitivity.py
python report.py
python catalog.py # kräver också reportlab och DejaVu Sans
```

Source-only körning skapar kartor och underlag men skriver aldrig en ROM. Kontrollera fryst ROM-typ, SHA och karttabeller med `python intake.py /path/to/ROM.BIN /path/to/candidate.sym`. Originalsymboler kan hämtas ur Rebalance I-evidenspaketet; `inputs/` innehåller ett exemplar. Tidsstämplar i NPZ kan ge annan containerhash; jämför arrayerna för numerisk likhet. Kör arkivets manifest från arkivroten.

**Rådata:** `results/raw_agent_trials.npz` = matris per variant, rum, policy. 1 024 rader/nyckel; kolumner: vinst, vinst första försöket, debiterade glid, Bristning-dödsfall, budgetomstarter, blockerade kommandon, största observerade återhämtningsunderskott, censurerad. Fyra försök är hårt tak; oändlig omstart ger ingen meningsfull slumpvinstmetrik. `graph_*.npz`: stabilt (uggla, P1-cell, P1-riktning, eventräknare, latch); riktning E/S/W/N, kant 0 blockerad, 1 säker, 2 dödlig med lokal återställning, 3 vinst. Annotationskolumner: P1 avledd, P1 stoppar, färdade celler, event triggat. `comparison.json` innehåller Wilsonintervall, motprov, SCC, budgettäckning och återhämtningsvittnen. `search_*.json` sparar kvalificerade kandidater och grindarnas bortfall; `finalists_*.json` sparar Paretofronter och inner-loop-policyer; `selection.json` binder val till dataset. `iteration1/`, `iteration2/` och `iteration3/` sparar förkastade omgångar och utfall.

Det här är ett designpaket, inte native STELLA/Gopher eller oberoende VERIFICATION/PACHINKO. Symbolteckningarna är modeller. FACIT.md, kart-JSON och resultat innehåller spoilers; för blind visuell granskning öppnas endast RUMSKATALOG.html.
