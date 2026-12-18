# MELLANRUM: 15 omarbetade kampanjpussel

Budgetarna är individuella: kortaste säkra lösning, återhämtning och planerings-/utforskningsmarginal. De behåller den första tröskeln på 32 nåbar. Gamla kartor och revisioner är frysta.

| Rum | Glidbudget förr → nu | Kortaste säkra förr → nu | Slump förr → nu | Planerare nu | Återhämtning P90 |
|---|---:|---:|---:|---:|---:|
| 01 | 64 → 40 | 1 → 3 | 100.0 % → 44.3 % | 100.0 % | 8 |
| 02 | 768 → 49 | 2 → 4 | 43.1 % → 7.8 % | 100.0 % | 18 |
| 03 | 128 → 41 | 4 → 5 | 52.5 % → 35.1 % | 100.0 % | 11 |
| 04 | 168 → 35 | 5 → 6 | 29.6 % → 51.0 % | 100.0 % | 6 |
| 05 | 224 → 36 | 6 → 7 | 19.8 % → 21.5 % | 99.9 % | 8 |
| 06 | 96 → 40 | 7 → 8 | 25.8 % → 9.7 % | 94.7 % | 13 |
| 07B | 96 → 40 | 10 → 9 | 44.7 % → 15.0 % | 100.0 % | 14 |
| 08 | 72 → 36 | 9 → 10 | 70.9 % → 22.5 % | 100.0 % | 11 |
| 09 | 304 → 35 | 10 → 10 | 20.4 % → 9.7 % | 80.8 % | 12 |
| 10B | 1176 → 44 | 12 → 11 | 26.9 % → 1.9 % | 34.6 % | 22 |
| 11B | 144 → 34 | 12 → 12 | 24.9 % → 11.1 % | 40.8 % | 11 |
| 12 | 128 → 36 | 13 → 13 | 22.9 % → 4.0 % | 99.7 % | 15 |
| 13 | 280 → 42 | 16 → 14 | 6.6 % → 0.3 % | 42.5 % | 19 |
| 14B | 208 → 47 | 15 → 15 | 3.8 % → 0.4 % | 31.4 % | 21 |
| 15B | 2848 → 49 | 16 → 16 | 8.4 % → 0.2 % | 56.2 % | 26 |

## Individuella pussel

### Rum 01 (akt 1)

Ugglan börjar på H4; P1 på D2, riktad W. Stenen D1; Bristningen A3. Tillagda träd: B2, E2, A4. Borttagna träd: inga.
Faktisk lösning SNW (2.7 s med controller-tapens pauser). Rutten har 1 stopp mot P1, 0 avledningar före mål och 3 punkter med flera säkra riktningar. Modell utan Bristningen: 3 glid.
998 modellerade tillstånd mot tidigare 1; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 1 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): S:3, W:7, N:5. Återhämtning: 90:e percentil 8, sämsta 16. Budgeten lämnar 37 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 454/1024, anti_repeat 401/1024, local 953/1024, goal_chasing 1024/1024, planner3 1024/1024, optimal 1024/1024.
Illustrativt tempo: 15–27 s efter att spelaren börjat förstå rummet, med 4–8 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 02 (akt 1)

Ugglan börjar på C1; P1 på H1, riktad W. Stenen E2; Bristningen G3. Tillagda träd: F4, B5, G5. Borttagna träd: B4.
Faktisk lösning SESN (3.1 s med controller-tapens pauser). Rutten har 1 stopp mot P1, 0 avledningar före mål och 4 punkter med flera säkra riktningar. Modell utan Bristningen: 4 glid.
956 modellerade tillstånd mot tidigare 891; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 2 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): E:26, S:4, W:12. Återhämtning: 90:e percentil 18, sämsta 26. Budgeten lämnar 45 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 80/1024, anti_repeat 61/1024, local 241/1024, goal_chasing 0/1024, planner3 1024/1024, optimal 1024/1024.
Illustrativt tempo: 19–35 s efter att spelaren börjat förstå rummet, med 4–8 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 03 (akt 1)

Ugglan börjar på H3; P1 på H4, riktad N. Stenen G4; Bristningen D3. Tillagda träd: G2, C5. Borttagna träd: inga.
Faktisk lösning NSSSW (2.9 s med controller-tapens pauser). Rutten har 3 stopp mot P1, 1 avledningar före mål och 4 punkter med flera säkra riktningar. Modell utan Bristningen: 5 glid.
645 modellerade tillstånd mot tidigare 826; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 2 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): N:5. Återhämtning: 90:e percentil 11, sämsta 14. Budgeten lämnar 36 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 359/1024, anti_repeat 296/1024, local 887/1024, goal_chasing 1024/1024, planner3 1024/1024, optimal 1024/1024.
Illustrativt tempo: 23–43 s efter att spelaren börjat förstå rummet, med 4–8 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 04 (akt 1)

Ugglan börjar på A6; P1 på G1, riktad W. Stenen D2; Bristningen E5. Tillagda träd: D3. Borttagna träd: E3.
Faktisk lösning ENWWWS (4.0 s med controller-tapens pauser). Rutten har 2 stopp mot P1, 2 avledningar före mål och 6 punkter med flera säkra riktningar. Modell utan Bristningen: 6 glid.
901 modellerade tillstånd mot tidigare 937; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 1 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): E:6, N:7. Återhämtning: 90:e percentil 6, sämsta 8. Budgeten lämnar 29 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 522/1024, anti_repeat 515/1024, local 1023/1024, goal_chasing 0/1024, planner3 1024/1024, optimal 1024/1024.
Illustrativt tempo: 28–52 s efter att spelaren börjat förstå rummet, med 4–8 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 05 (akt 1)

Ugglan börjar på A1; P1 på B5, riktad N. Stenen C4; Bristningen D3. Tillagda träd: D2, F2, D5. Borttagna träd: C2.
Faktisk lösning SESWNEN (4.0 s med controller-tapens pauser). Rutten har 0 stopp mot P1, 1 avledningar före mål och 7 punkter med flera säkra riktningar. Modell utan Bristningen: 7 glid.
1,073 modellerade tillstånd mot tidigare 1,201; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 1 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): E:9, S:7. Återhämtning: 90:e percentil 8, sämsta 10. Budgeten lämnar 29 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 220/1024, anti_repeat 222/1024, local 925/1024, goal_chasing 1023/1024, planner3 1023/1024, optimal 1024/1024.
Illustrativt tempo: 32–60 s efter att spelaren börjat förstå rummet, med 4–8 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 06 (akt 2)

Ugglan börjar på D3; P1 på F2, riktad N. Stenen G1; Bristningen G6. Tillagda träd: E2, F5, H5. Borttagna träd: inga.
Faktisk lösning NSENENNW (4.5 s med controller-tapens pauser). Rutten har 2 stopp mot P1, 2 avledningar före mål och 8 punkter med flera säkra riktningar. Modell utan Bristningen: 8 glid.
142 modellerade tillstånd mot tidigare 677; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 1 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): E:12, S:14, W:10, N:8. Återhämtning: 90:e percentil 13, sämsta 16. Budgeten lämnar 32 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 99/1024, anti_repeat 72/1024, local 744/1024, goal_chasing 974/1024, planner3 970/1024, optimal 1024/1024.
Illustrativt tempo: 52–100 s efter att spelaren börjat förstå rummet, med 6–12 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 07B (akt 2)

Ugglan börjar på H3; P1 på E1, riktad N. Stenen G6; Bristningen E2. Tillagda träd: B3. Borttagna träd: inga.
Faktisk lösning SWEWESESE (4.8 s med controller-tapens pauser). Rutten har 2 stopp mot P1, 1 avledningar före mål och 9 punkter med flera säkra riktningar. Modell utan Bristningen: 9 glid.
384 modellerade tillstånd mot tidigare 662; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 17 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): S:9, N:9. Återhämtning: 90:e percentil 14, sämsta 18. Budgeten lämnar 31 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 154/1024, anti_repeat 84/1024, local 519/1024, goal_chasing 0/1024, planner3 1024/1024, optimal 1024/1024.
Illustrativt tempo: 59–113 s efter att spelaren börjat förstå rummet, med 6–12 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 08 (akt 2)

Ugglan börjar på C6; P1 på D4, riktad S. Stenen C3; Bristningen D2. Tillagda träd: C5, G5. Borttagna träd: A5.
Faktisk lösning EWEENWEWWN (6.0 s med controller-tapens pauser). Rutten har 4 stopp mot P1, 2 avledningar före mål och 10 punkter med flera säkra riktningar. Modell utan Bristningen: 10 glid.
270 modellerade tillstånd mot tidigare 342; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 51 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): E:10, W:10. Återhämtning: 90:e percentil 11, sämsta 13. Budgeten lämnar 26 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 230/1024, anti_repeat 271/1024, local 992/1024, goal_chasing 0/1024, planner3 1024/1024, optimal 1024/1024.
Illustrativt tempo: 66–126 s efter att spelaren börjat förstå rummet, med 6–12 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 09 (akt 2)

Ugglan börjar på E2; P1 på B1, riktad N. Stenen D3; Bristningen B5. Tillagda träd: C2, G2. Borttagna träd: F2.
Faktisk lösning WNWWSWESEE (4.6 s med controller-tapens pauser). Rutten har 4 stopp mot P1, 3 avledningar före mål och 10 punkter med flera säkra riktningar. Modell utan Bristningen: 10 glid.
973 modellerade tillstånd mot tidigare 1,102; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 6 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): E:12, S:12, W:10, N:10. Återhämtning: 90:e percentil 12, sämsta 16. Budgeten lämnar 25 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 99/1024, anti_repeat 78/1024, local 426/1024, goal_chasing 0/1024, planner3 827/1024, optimal 1024/1024.
Illustrativt tempo: 65–125 s efter att spelaren börjat förstå rummet, med 6–12 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 10B (akt 2)

Ugglan börjar på H4; P1 på D1, riktad W. Stenen D2; Bristningen C5. Tillagda träd: F4. Borttagna träd: inga.
Faktisk lösning SWNWEWSWSNE (7.3 s med controller-tapens pauser). Rutten har 2 stopp mot P1, 1 avledningar före mål och 11 punkter med flera säkra riktningar. Modell utan Bristningen: 11 glid.
1,019 modellerade tillstånd mot tidigare 1,093; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 9 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): S:11, W:11. Återhämtning: 90:e percentil 22, sämsta 26. Budgeten lämnar 33 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 19/1024, anti_repeat 17/1024, local 102/1024, goal_chasing 0/1024, planner3 354/1024, optimal 1024/1024.
Illustrativt tempo: 73–139 s efter att spelaren börjat förstå rummet, med 6–12 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 11B (akt 3)

Ugglan börjar på A6; P1 på A3, riktad N. Stenen D4; Bristningen C2. Tillagda träd: B5. Borttagna träd: E5.
Faktisk lösning EWEWEWNSNESE (8.0 s med controller-tapens pauser). Rutten har 2 stopp mot P1, 1 avledningar före mål och 12 punkter med flera säkra riktningar. Modell utan Bristningen: 12 glid.
370 modellerade tillstånd mot tidigare 359; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 128 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): E:12, N:12. Återhämtning: 90:e percentil 11, sämsta 14. Budgeten lämnar 22 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 114/1024, anti_repeat 95/1024, local 532/1024, goal_chasing 0/1024, planner3 418/1024, optimal 1024/1024.
Illustrativt tempo: 104–200 s efter att spelaren börjat förstå rummet, med 8–16 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 12 (akt 3)

Ugglan börjar på G1; P1 på C5, riktad N. Stenen G4; Bristningen A5. Tillagda träd: E2. Borttagna träd: inga.
Faktisk lösning ESWNEESWEWENW (8.6 s med controller-tapens pauser). Rutten har 3 stopp mot P1, 2 avledningar före mål och 13 punkter med flera säkra riktningar. Modell utan Bristningen: 13 glid.
544 modellerade tillstånd mot tidigare 738; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 14 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): E:13, W:13. Återhämtning: 90:e percentil 15, sämsta 19. Budgeten lämnar 23 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 41/1024, anti_repeat 33/1024, local 818/1024, goal_chasing 0/1024, planner3 1021/1024, optimal 1024/1024.
Illustrativt tempo: 113–217 s efter att spelaren börjat förstå rummet, med 8–16 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 13 (akt 3)

Ugglan börjar på B1; P1 på D3, riktad E. Stenen E4; Bristningen C4. Tillagda träd: inga. Borttagna träd: inga.
Faktisk lösning SWNESWENSWWNEW (9.1 s med controller-tapens pauser). Rutten har 4 stopp mot P1, 2 avledningar före mål och 14 punkter med flera säkra riktningar. Modell utan Bristningen: 8 glid.
1,021 modellerade tillstånd mot tidigare 1,137; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 2 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): S:14, W:22. Återhämtning: 90:e percentil 19, sämsta 24. Budgeten lämnar 28 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 3/1024, anti_repeat 4/1024, local 84/1024, goal_chasing 0/1024, planner3 435/1024, optimal 1024/1024.
Illustrativt tempo: 121–233 s efter att spelaren börjat förstå rummet, med 8–16 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 14B (akt 3)

Ugglan börjar på F5; P1 på A6, riktad E. Stenen E3; Bristningen G1. Tillagda träd: inga. Borttagna träd: C4.
Faktisk lösning EWNWSEENNWESWNW (9.1 s med controller-tapens pauser). Rutten har 4 stopp mot P1, 2 avledningar före mål och 15 punkter med flera säkra riktningar. Modell utan Bristningen: 15 glid.
1,228 modellerade tillstånd mot tidigare 1,130; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 32 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): E:15, S:15, N:15. Återhämtning: 90:e percentil 21, sämsta 25. Budgeten lämnar 32 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 4/1024, anti_repeat 0/1024, local 10/1024, goal_chasing 0/1024, planner3 322/1024, optimal 1024/1024.
Illustrativt tempo: 129–249 s efter att spelaren börjat förstå rummet, med 8–16 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

### Rum 15B (akt 3)

Ugglan börjar på D2; P1 på C2, riktad W. Stenen D4; Bristningen B4. Tillagda träd: D3. Borttagna träd: inga.
Faktisk lösning NSWWEWEWENESWSWN (9.3 s med controller-tapens pauser). Rutten har 2 stopp mot P1, 3 avledningar före mål och 15 punkter med flera säkra riktningar. Modell utan Bristningen: 9 glid.
1,103 modellerade tillstånd mot tidigare 1,288; varje säkert nåbart tillstånd kan nå målet utan död/omstart. 15 optimala riktningssekvenser; säkra första drag med optimal fortsättning (total glid): N:16. Återhämtning: 90:e percentil 26, sämsta 30. Budgeten lämnar 33 glid utöver kortaste vägen.
Agentvinster inom budget, 1 024 försök per strategi: uniform 2/1024, anti_repeat 1/1024, local 52/1024, goal_chasing 0/1024, planner3 575/1024, optimal 1024/1024.
Illustrativt tempo: 137–265 s efter att spelaren börjat förstå rummet, med 8–16 s beslutstid per drag utan omstarter. Inte uppmätt mänsklig speltid.

## Avvägningar

Akt I introducerar styrning och P1 med korta lösningar, utan instruktionstext. Akt II växlar mellan återhämtningssvängar, positionering och timing. Akt III håller de kortaste lösningarna till 12–16 glid. Svårigheten varierar även inom en akt: rum 10 är ett språng för de enkla agentstrategierna; rum 12 är en mer läsbar paus. Mänskligt speltest återstår.
Teoretisk säker återhämtning bortser enligt mandatet från glidbudgeten; faktisk budget kan medföra avsiktlig kollaps till föregående färska rum. Uniform och anti-repeat väljer riktning utan kartanalys; local undviker synliga hinder/fara och försöker nya positioner; goal_chasing jagar närhet; planner3 ser tre säkra glid framåt och provar mindre besökta tillstånd; optimal följer hela grafen. P2 kan skjuta upp ett drag men är ingen logisk livsfara. Räknade vinster gäller givna agentpolicyer, inte slumpmässiga människor.
