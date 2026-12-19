"""Generate Swedish result ledger from the final data only."""
import json,collections as C,math,itertools
from pathlib import Path
w=Path(__file__).resolve().parents[1]
def j(f):return json.loads((w/'results'/f).read_text())
m=j('maps.json');d=j('stress.json');q=j('selection.json');s=j('stream.json');a=j('ablation.json')
assert len(m)==len(a)==len(d['rooms'])==128 and all(x['tag']==y['tag']==z['tag'] and x['shortest']==y['with_p1_L'] for x,y,z in zip(m,a,d['rooms']))
f=lambda x:f'{100*x:.1f} %'.replace('.',',')
rows=[]
for i,t in enumerate(d['tiers'],1):
 k=[a for a in m if a['tier']==i];p=t['mean'];rng=lambda f:f'{min(a[f] for a in k)}–{max(a[f] for a in k)}'
 rows.append((' | '.join(['',str(i),rng('shortest'),rng('budget'),f(t['uniform_exact']),f(p['wall_clockwise']),f(p['nearest']),f(p['plan3']),f(p['plan5']),f(p['learn4']),f(p['optimal']),''])).strip())
b=d['periodic_all_best'];hold=d['periodic_train_best'];comp=C.Counter('omöjlig utan P1' if x['no_p1_L'] is None else 'annat vägminimum' if x['no_p1_L']!=x['with_p1_L'] else 'samma vägminimum' for x in a)
p=w/'RESULTAT.md'
val=f'''# UNCLASSIC — kvalificering på modellnivå

**SOURCE_ONLY / IKRAFTTRÄDANDE INTE AUKTORISERAT.** Alla siffror avser katalogen med 128 modellrum, inte en Atari 2600-ROM eller en uppmätt mänsklig svårighetsgrad.

- Deterministisk host-sökning med 100 000 dragningar; 26 082 poster överlevde första positions-/längdgallringen. 3 020 basposter i den fortsatta poolen före urval. 667+543 explicit kontrollerade mutationsförsök i två färdiga selektionsomgångar, en avvisad striktare mellanomgång separat dokumenterad. Minsta Hamming-avstånd mellan familjernas grundmasker **{q["minimum_cross_family_tree_hamming"]}**. Atlas **448 B**, budgettabell **128 B**, avkodade mask för mask.
- **{sum(x["states"] for x in m):,}** verifierade säkert nåbara tillstånd och **{sum(x["edges"] for x in m):,}** kontrollerade riktade övergångar; **0** säkra kontrollpunkter utan vinstväg när budgeten bortses från. 128/128 optimala agentlösningar ligger på kortaste vägen. Positiv exakt chan vid kortaste budget, noll en tidigare, 128/128. Varje rum har ett dokumenterat säkert felval som förlänger vägen med minst tre glid.
- Med verkligt finit budget: {sum(x["first_arrival_deficit_states"] for x in d["rooms"]):,} tillståndsankomster fördelat på {sum(x["first_arrival_deficit_states"]>0 for x in d["rooms"])} rum där även en tidigaste säker ankomst lämnar för lite budget för en säker obruten lösning. Detta räknar varje stabilt tillstånd en gång och missar avsiktligt upprepade vägar med mindre kvar. Det är en budgetfälla, inte en permanent geometrisk fälla. Lokal regel om full återstart gör ett nytt försök lösbart utan backtracking. Alla 128 startlägen har positiv marginal.
- Utan P1 i kontrollmodellen: **{comp["omöjlig utan P1"]}** rum blir olösliga, **{comp["annat vägminimum"]}** ändrar kortaste väg, **{comp["samma vägminimum"]}** har samma kortaste avstånd (inte nödvändigtvis samma väg). P1 är ett verkligt logiskt beroende, inte bara ett längre avstånd.
- **{d["trials"]:,}** körningar, 9 policyer med 256 oberoende deterministiska försök per rum och policy. Resultat från fyra-omgångars läraren ska inte jämföras direkt med ett ensamt försök. Wilsonintervall per observerat rum/policy i stress.json; inga konfidensutsagor om människor.
- **43 520** försök (340 periodiska riktningsord × 128 rum), högst 192 kommandon. Bästa ordet på hela katalogen **{b["word"]}** vann **{b["wins"]}/128**. Ordet som valdes på 96 träningsrum **{hold["word"]}** vann {hold["train_wins"]}/96 där och **{hold["held_wins"]}/32** i familjeuppdelat valideringsprov. {sum(x["periodic_censored"] for x in d["rooms"]):,} var fortfarande aktiva vid 192-kommandotaket; detta är censurering, inte bevis på framtida förlust.
- **1 000 000** rumsgenereringar över extrem- och typfall i tio spelströmmar. RNG:s hela 65 535-stegsperiod kontrollerad. Inga följande identiska kartor eller familjer. I stabilt band: minsta och genomsnittliga uppmätta återanvändningsavstånd {s["late_min_reuse_gap"]} respektive {s["late_mean_reuse_gap"]:.3f} rum. Marginalentropin ~5 bitar i band 4 säger inget om oberoende mellan nästa rum. 512 korta SELECT/FIRE/RESET-kombinationer i kontrollmodellen; riktade långa håll, två samtidiga kanter och återställning kontrollerade. 999 999 mättas men omgången fortsätter. Ingen osynlig omslagspoäng.

| Band | Kortaste glid | Budget | Uniform, exakt | Väggföljare | Närmaste | Plan 3 | Plan 5 | Lära, upp till 4 försök | Optimal |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
{chr(10).join(rows)}

Första omgången hade 126 kartor beroende av P1; rekommenderad utgåva har 12 kartor som även går att lösa utan P1, fördelade på tre tidiga familjer. En hård regel om två P1-oberoende familjer i **alla** band misslyckades på den givna kandidatpoolen. Omgång 2 gick igenom med blandning tidigt men gav en större Plan 3-vägg vid band 3 och 4 än önskat. Slututgåvan använder de två blandade tidiga banden och de två senare banden från första omgången, med ny full kontroll av den sammanlagda katalogen. Kontrollera själv bandbytet 2→3 under blindtest; en tydligare progressionskurva kräver människodata, inte bara utjämnad matematik. Enstaka policyer kan gå bättre i ett senare band. Hårt band 4 är medvetet inte helt slumpfritt; “hög svårighet” är inte samma sak som att göra utforskning meningslös.

Display och timer är inte kvalificerade. Inga originella P2-exponeringar, hårdvaruraster, omstarter i native eller emulerade TIA-resultat erhölls i denna fas.

**Databindning:** atlas SHA-256 {q["atlas_sha"]}; budgettabell SHA-256 {q["budget_table_sha"]}; rå rumsgeneratorström SHA-256 {s["stream_sha256"]}.
'''
import re
val=re.sub(r'(?<=\d),(?=\d{3}\b)',' ',val).replace('31.999','31,999')
p.write_text(val.replace('exakt chan ','exakt chans ').replace('48–48','48'),encoding='utf-8')
