# UNCLASSIC — kvalificering på modellnivå

**SOURCE_ONLY / IKRAFTTRÄDANDE INTE AUKTORISERAT.** Alla siffror avser katalogen med 128 modellrum, inte en Atari 2600-ROM eller en uppmätt mänsklig svårighetsgrad.

- Deterministisk host-sökning med 100 000 dragningar; 26 082 poster överlevde första positions-/längdgallringen. 3 020 basposter i den fortsatta poolen före urval. 667+543 explicit kontrollerade mutationsförsök i två färdiga selektionsomgångar, en avvisad striktare mellanomgång separat dokumenterad. Minsta Hamming-avstånd mellan familjernas grundmasker **5**. Atlas **448 B**, budgettabell **128 B**, avkodade mask för mask.
- **112 069** verifierade säkert nåbara tillstånd och **448 276** kontrollerade riktade övergångar; **0** säkra kontrollpunkter utan vinstväg när budgeten bortses från. 128/128 optimala agentlösningar ligger på kortaste vägen. Positiv exakt chans vid kortaste budget, noll en tidigare, 128/128. Varje rum har ett dokumenterat säkert felval som förlänger vägen med minst tre glid.
- Med verkligt finit budget: 805 tillståndsankomster fördelat på 34 rum där även en tidigaste säker ankomst lämnar för lite budget för en säker obruten lösning. Detta räknar varje stabilt tillstånd en gång och missar avsiktligt upprepade vägar med mindre kvar. Det är en budgetfälla, inte en permanent geometrisk fälla. Lokal regel om full återstart gör ett nytt försök lösbart utan backtracking. Alla 128 startlägen har positiv marginal.
- Utan P1 i kontrollmodellen: **116** rum blir olösliga, **8** ändrar kortaste väg, **4** har samma kortaste avstånd (inte nödvändigtvis samma väg). P1 är ett verkligt logiskt beroende, inte bara ett längre avstånd.
- **294 912** körningar, 9 policyer med 256 oberoende deterministiska försök per rum och policy. Resultat från fyra-omgångars läraren ska inte jämföras direkt med ett ensamt försök. Wilsonintervall per observerat rum/policy i stress.json; inga konfidensutsagor om människor.
- **43 520** försök (340 periodiska riktningsord × 128 rum), högst 192 kommandon. Bästa ordet på hela katalogen **SWNE** vann **14/128**. Ordet som valdes på 96 träningsrum **ESWN** vann 11/96 där och **2/32** i familjeuppdelat valideringsprov. 16 583 var fortfarande aktiva vid 192-kommandotaket; detta är censurering, inte bevis på framtida förlust.
- **1 000 000** rumsgenereringar över extrem- och typfall i tio spelströmmar. RNG:s hela 65 535-stegsperiod kontrollerad. Inga följande identiska kartor eller familjer. I stabilt band: minsta och genomsnittliga uppmätta återanvändningsavstånd 5 respektive 31,999 rum. Marginalentropin ~5 bitar i band 4 säger inget om oberoende mellan nästa rum. 512 korta SELECT/FIRE/RESET-kombinationer i kontrollmodellen; riktade långa håll, två samtidiga kanter och återställning kontrollerade. 999 999 mättas men omgången fortsätter. Ingen osynlig omslagspoäng.

| Band | Kortaste glid | Budget | Uniform, exakt | Väggföljare | Närmaste | Plan 3 | Plan 5 | Lära, upp till 4 försök | Optimal |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5–9 | 48 | 23,3 % | 18,8 % | 32,0 % | 89,6 % | 99,2 % | 97,9 % | 100,0 % |
| 2 | 11–13 | 48 | 10,1 % | 18,8 % | 32,0 % | 66,1 % | 79,0 % | 88,8 % | 100,0 % |
| 3 | 14–17 | 48–55 | 2,8 % | 3,1 % | 8,2 % | 32,4 % | 57,5 % | 60,2 % | 100,0 % |
| 4 | 18–23 | 54–69 | 1,4 % | 0,0 % | 12,8 % | 26,1 % | 47,0 % | 56,9 % | 100,0 % |

Första omgången hade 126 kartor beroende av P1; rekommenderad utgåva har 12 kartor som även går att lösa utan P1, fördelade på tre tidiga familjer. En hård regel om två P1-oberoende familjer i **alla** band misslyckades på den givna kandidatpoolen. Omgång 2 gick igenom med blandning tidigt men gav en större Plan 3-vägg vid band 3 och 4 än önskat. Slututgåvan använder de två blandade tidiga banden och de två senare banden från första omgången, med ny full kontroll av den sammanlagda katalogen. Kontrollera själv bandbytet 2→3 under blindtest; en tydligare progressionskurva kräver människodata, inte bara utjämnad matematik. Enstaka policyer kan gå bättre i ett senare band. Hårt band 4 är medvetet inte helt slumpfritt; “hög svårighet” är inte samma sak som att göra utforskning meningslös.

Display och timer är inte kvalificerade. Inga originella P2-exponeringar, hårdvaruraster, omstarter i native eller emulerade TIA-resultat erhölls i denna fas.

**Databindning:** atlas SHA-256 807ee1a82f0fb983ae81d0eb577c3bb207eea472f3ceebc1571d783422c789b2; budgettabell SHA-256 99dfea89115aa6f5e4daed6fc8d1ef8cd6ec4734dbca832a0b7ed63a79a1e35a; rå rumsgeneratorström SHA-256 9e635ba7057ac3ee7255f4d9aa7e3ded5a29ff0574e9997e780fc6d84f503b20.
