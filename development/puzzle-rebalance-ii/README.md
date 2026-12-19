# Puzzle Rebalance II — utvecklarimplementation (ingen release)

- Bindande ingång: ägarens arbetsorder 19 december 2026 kl. 17.08 CET, “COMPLETE ROM IMPLEMENTATION & PLAYABLE TEST CANDIDATE”; [designslutrapport](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7870079531), [omstartsbeslut](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7869798180).
- Fryst Puzzle Rebalance I: ecf627d3e1ce0574cac4b3a222dc79c9bb8679f2, SHA-256 539c70493385bbf00a5282860c4cd5fa7369a907d03b6e9cdb0ea99897cdf26f. Exakt återbyggd före ändring.
- Design: f9d96128e001c16847805a2edc791cbb062fa4cb; [exakt ZIP](https://drive.google.com/file/d/17tl0P_PrpzhRr83pPLz2xDujgNxISGEX/view), SHA-256 de01646134f3dc12f4ec48b0a2207393749d536e9ccd1d7bbc27173484b07e55. Verifierat CRC och 124 verifierade medlemmar mot SHA-manifestet.
- NTSC F6, 16 384 byte. ROM SHA-256 d9f851101a209e43ee71cb5c898920d5eca860219b013eed75a95f787077c925. Två rena DASM-byggen. Bank 0 och 2 identiska. 1005 symboler utan adressändring.

| Krav | Implementation / prov |
|---|---|
| Bana 01 | Exakta oförändrade tabellvärden, oberoende ny baseline/candidate-uppspelning. |
| Bana 02–04 | Donorernas geometri och geometriberoende spelplansrader, sten- och faropointer. Aktidentitet, event och lösenord kvar i mottagarrummen. |
| Bana 05–15 | Exakt vald position och terräng, befintliga rastermallar. Alternativa visuella pointerindex uppdaterade endast där masken kräver det. |
| Budgetomstart | Det enda ändrade instruktionstecknet i ROM är DEC zp → BIT zp vid tillståndet som avslutar budgetkollapsen. Opener, slot-0-slinga, 48 kollapsbilder, StartRoom, bank/symbol/RAM-gränser kvar. För rum 02–15 2 CPU-cykler kortare just på återladdningen; valideras i native rastertest. |
| Vinst, död, P2, RESET/FIRE/SELECT | Respektive existerande prioritet/rutin är oförändrad. Kalla inputbaserade riktade prov; inga RAM-skrivningar från testaren. |
| Coda | Kod, musikdata, yttre geometri och sista rummets sten/fara oförändrade. Första 400 bildrutornas positioner kommer från det faktiska vunna tillståndet, inte en fast motsats till den nya geometrin. |
| FRI SKOG | Ingen ändrad FRI-kod; fyra jämförande native prov inklusive PCM/buss. |
| Grundkrav/renderer | F6-adresser, RIOT-RAM, ROM-symbollayout och skyddad kod data förutom beskrivna tillåtna tabeller oförändrade. Emulatorprov ska inte märkas som fysisk kvalificering. |

Bygg (godkänd DASM Debian 2.20.14.1-2, SHA256 cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291):

```sh
mkdir BUILD
cp rom/src/*.asm rom/src/*.inc BUILD/
(cd BUILD && dasm main.asm -f3 -ocandidate.bin -lcandidate.lst -scandidate.sym)
sha256sum BUILD/candidate.bin
```

`fixtures/selected.json` innehåller spoilers. Fältet `shortest` där är gammal beskrivande metadata för vissa donorrum. Bindande kortaste modellvägar härleds från `comparison.json` → `II[i].graph.L`; native körning mäter verkligt debiterade drag. Inga kartor ändrades för att passa gammal metadata.
