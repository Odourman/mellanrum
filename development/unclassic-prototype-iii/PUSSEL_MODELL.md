# Prototype III: kvalificerat karturval på modellnivå

Endast modellresultat. Inga native-emulator- eller hårdvarutester görs av programmet här. Kartorna tas oförändrade ur det frysta expertunderlaget, inklusive träd, startpositioner och individuella glidbudgetar. Index är nollbaserade, rutnät 8×6.

| Nivå och familj | Optimalt | Budget | P1-start (cell/riktning) | Säkra fällor | Utan P1/still P1 | Slump, exakt | Planering 12 | UCT |
|---|---:|---:|---|---:|---|---:|---:|---:|
| EX-T1-F009 | 27 | 42 | 19/E | 0 | Ingen lösning i någon modell | 0.01149581% | 37.1% | 40.6% |
| EX-T1-F029 | 28 | 44 | 0/E | 0 | Ingen lösning i någon modell | 0.08189920% | 49.6% | 75.0% |
| EX-T2-F033 | 31 | 49 | 30/S | 0 | Ingen lösning i någon modell | 0.00070368% | 60.2% | 9.4% |
| EX-T2-F060 | 32 | 50 | 6/W | 0 | Ingen lösning i någon modell | 0.00289869% | 2.7% | 3.1% |
| EX-T3-F069 | 39 | 61 | 39/W | 0 | Ingen lösning i någon modell | 0.01315940% | 36.7% | 0.0% |
| EX-T3-F073 | 39 | 61 | 3/S | 0 | Ingen lösning i någon modell | 0.00002798% | 9.0% | 0.0% |
| EX-T4-F121 | 52 | 81 | 41/N | 0 | Ingen lösning i någon modell | 0.00000057% | 0.0% | 0.0% |
| EX-T4-F127 | 53 | 83 | 42/N | 0 | Ingen lösning i någon modell | 0.00000526% | 0.0% | 0.0% |

Alla åtta uppfyller hålets skyddszon, har oförändrad Bristningen-position, behöver en rörlig P1 och har säkra lösningar från alla säkert nåbara tillstånd om glidbudgeten ignoreras. Optimala glid ökar 27–28, 31–32, 39, 52–53. Slumpagenten är experimentell: den gör likformiga val bland glid som förbrukar budget och resultaten är inte mänskliga vinstsannolikheter. Inget av 2 720 periodiska kontrollord om längd 1–4 vann inom budget. Enskilda mätvärden kan gå upp från en nivå till nästa; valda nivåer rangordnas efter kortaste säkra lösning, inte efter varje agent.

Varje karta har sex modellvittnen: kortaste säkra lösning, första P2-händelse, död, död efter P2, vinst med sista glidet samt budgetuttömning utan vinst. JSON innehåller förväntat läge före/efter varje kommando samt om P1 stoppat ugglan eller faktiskt avletts. Testa på stabila logiktillstånd; JSON beskriver varken frame-för-frame TIA-förlopp eller joystickens rearm-timing.

Originalurvalet i `select_and_witness.py` ersattes (inte gömt): strikt per-karta-försök i `EXPERT_8_WITNESSES.log` misslyckades för F064. Oberoende exakt-längdskontroll hittade även att F113-R1 saknar en dödsfri vinst exakt vid sista glidet från färsk start vid skyddad budget. Sluturvalet i `select_alternate_and_witness.py` har positiva vittnen på alla åtta utan att ändra någon budget.

Endast tre nya unika PF-radmönster mot frysta Prototype II, med slot 90–95 fria att återanvända. Slutrader sattes till slot 90=(0,32,87,96), 91=(29,64,29,32), 92=(58,0,0,64). Samtliga övriga rader återanvänder låsta slots. Detta är en tabelljämförelse, inte native rasterkvalificering.

Reproduktion från arbetsytans projektrot: `python unclassic-prototype-iii/model/select_alternate_and_witness.py`.

## Arbetssvårighet kontra pendling och budget

Frysta expertatlasens grafprofil för valda kartor (geometri och spelregler oförändrade). Beslutspunkter räknas vid kortaste säkra förloppet när minst två lagliga drag finns. Senare omvägar jämförs separat och garanteras inte inom budget.

| Karta | Nåbara säkra tillstånd | P1-lägen | Beslutspunkter | Felval med ≥3 glids följd | Säker inkörning |
|---|---:|---:|---:|---:|---|
| EX-T1-F009 | 1039 | 90 | 25 | 10 | E |
| EX-T1-F029 | 1024 | 104 | 26 | 11 | E, W |
| EX-T2-F033 | 1176 | 107 | 28 | 17 | W |
| EX-T2-F060 | 1221 | 113 | 29 | 19 | W, E |
| EX-T3-F069 | 997 | 104 | 38 | 9 | W |
| EX-T3-F073 | 1202 | 115 | 32 | 20 | W |
| EX-T4-F121 | 1167 | 113 | 45 | 23 | W, E |
| EX-T4-F127 | 970 | 79 | 41 | 18 | E |

Ingen banlösning kan väntas fram, ingen idle-vinst hittad, och att hålla eller ta bort P1 gör alla åtta olösbara. Det betyder inte att riktade återgångar är spelmässigt gratis: de kan behövas för att flytta P1. I högsta bandet vann varken planering 12 eller UCT i de uppmätta försöken. Det motiverar verkligt mänskligt speltest innan en bred atlas tillåts. F102/F110 ingår inte.
