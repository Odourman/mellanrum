# Direkta svårighetsjämförelser

| Grupp | Säkert minimum | Exakt uniform | Plan 3 | Plan 6 | Plan 12 | UCT | Lärande, fyra försök | Periodord |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| classic (15) | 3–24 | 5.80 % | 36.61 % | 45.18 % | 84.19 % | 70.21 % | 72.21 % | 37/5100 |
| old (128) | 5–23 | 9.40 % | 53.72 % | 75.12 % | 97.82 % | 85.67 % | 75.59 % | 175/43520 |
| proto (8) | 8–21 | 3.22 % | 41.02 % | 69.68 % | 99.85 % | 77.34 % | 67.63 % | 5/2720 |
| expert (128) | 26–53 | 0.17 % | 2.05 % | 12.12 % | 31.92 % | 17.92 % | 10.49 % | 0/43520 |

Gemensam budgetmarginal, inte bara den valda spelbudgeten:
- **classic**: optimum +12: 2.68 %; optimum +24: 4.50 %; egen budget +25 %: 7.23 %; median antal meningsfulla förgreningar längs en optimal väg 14.0; genomsnittlig optimalvalsöverraskning 0.515 bit. Kräver rörlig P1: 15/15.
- **old**: optimum +12: 3.32 %; optimum +24: 6.19 %; egen budget +25 %: 11.76 %; median antal meningsfulla förgreningar längs en optimal väg 13.0; genomsnittlig optimalvalsöverraskning 0.523 bit. Kräver rörlig P1: 119/128.
- **proto**: optimum +12: 1.35 %; optimum +24: 2.04 %; egen budget +25 %: 4.31 %; median antal meningsfulla förgreningar längs en optimal väg 14.5; genomsnittlig optimalvalsöverraskning 0.425 bit. Kräver rörlig P1: 8/8.
- **expert**: optimum +12: 0.13 %; optimum +24: 0.24 %; egen budget +25 %: 0.27 %; median antal meningsfulla förgreningar längs en optimal väg 29.5; genomsnittlig optimalvalsöverraskning 0.413 bit. Kräver rörlig P1: 128/128.

## Föreslagna nivåband
| Band | Antal | Glidintervall | Plan 3 | Plan 12 | UCT | Exakt uniform |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 32 | 26–28 | 4.99 % | 45.51 % | 30.76 % | 0.42 % |
| 2 | 32 | 31–34 | 0.49 % | 30.37 % | 17.97 % | 0.14 % |
| 3 | 32 | 38–44 | 2.69 % | 33.30 % | 16.89 % | 0.07 % |
| 4 | 32 | 45–53 | 0.05 % | 18.48 % | 6.05 % | 0.03 % |

## Avvikare att uppmärksamma vid mänskligt speltest
- EX-T1-F016: plan 3 41.41 %, uniform 4.10 %, periodord 0/340.
- EX-T1-F019: plan 3 37.89 %, uniform 4.06 %, periodord 0/340.

Värdena beskriver testade modellpolicyer, inte mänsklig spelbarhet. En periodordsseger är inte en idle-seger. Om lokal beslutssurprisal går ned medan faktisk agentprestanda försämras är slutsatsen längre strategisk beroendekedja, inte att varje enskilt drag blev svårare.
