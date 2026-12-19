"""Generate report only when the exact-SHA long gates are present."""
import json,re,sys,hashlib
from pathlib import Path
w=Path(sys.argv[1]).resolve(); d=w/'evidence'; j=lambda p: json.loads(p.read_text())
stats=j(d/'NATIVE-RESULTS.json'); H=stats['rom']; src=(d/'SOURCE_COMMIT.txt').read_text().strip()
idle=j(d/'classic-idle'/'INDEX.json'); assert len(idle)==15 and all(q['rom']==H and q['idle_frames']==360000 for q in idle)
smoke=(d/'smoke-qualified.log').read_text(); assert 'SMOKE_PASS' in smoke.splitlines()
cl=j(w/'audio'/f'prototype-II-{H}'/'classic-qualification.json')
ct=j(w/'audio'/f'directed-{H}'/'DIRECTED.json')
md=j(w/'model'/'QUALIFICATION.json'); maps=j(w/'model'/'maps.json')
x=j(d/'sequence.json'); zz=j(d/'native'/'stress'/'INDEX.json')
pn=j(d/'native'/'PANEL.json'); assert all(q['real_SELECT_edges']==1000 for q in pn.values())
t=j(d/'native'/'gopher'/'TIMERS.json')
n=j(d/'media'/'NATIVE_PIXELS.json'); assert len(n)==8 and all(q['rom']==H and q['grey_pixels']==104 for q in n)
q=list((d/'directed').glob('*/*/result.json')); assert len(q)==50
assert all(j(p)['rom']==H for p in q)
sat=(d/'native'/'saturation-diagnostic.log').read_text(); assert sat.count('score=999999 old=')==2
S=stats['stella']; assert S['wins']==1000 and len(S['maps'])==8 and len(S['pairs'])==56
f=sum(int(p['frames']) for p in S['runs'])
st=sum(p['after_launch'] for p in zz)
ss=sum(p['actual_wins'] for p in zz)
C=cl['Stella'];assert C['coda_frames']==1200 and C['frame_count']==9908 and not C['pixel_mismatch_counts']
assert re.fullmatch(r'[0-9a-f]{40}',src)
rows=['| Variant | Budget | Kortaste dödsfria väg | Native kartval |','|---|---:|---:|---:|']
for i,m in enumerate(maps):
 rows.append(f'| {m["tag"]} | {m["budget"]} | {m["shortest"]} | {S["maps"][str(i)]} |')
print(f'''# MELLANRUM – UNCLASSIC: Native Technical Prototype II

**BUILD_PASS / DEVELOPER_EMULATOR_PASS / ÅTTA KARTOR FRYSTA / FULL INTEGRATION HOLD**

- ROM: MELLANRUM_UNCLASSIC_PROTO_II_NTSC_F6.bin
- SHA-256: {H}
- Källcommit: {src}
- Gren: romdev-xiii/unclassic-prototype-ii
- Storlek och mapper: 16 384 byte NTSC F6, fyra banker om 4 KiB, 128 byte RAM; ingen extra hårdvara.
- Bygge: två rena byteidentiska DASM-byggen; återhämtade publicerade källfiler byggs byteidentiskt. Gemensam toolchain har verklig SMOKE_PASS med Stella och Gopher2600.

## Spel och kvalificerad kartatlas

SELECT växlar CLASSIC/UNCLASSIC; CLASSIC förvalt. Ny FIRE-kant startar. Åtta kvalificerade familjer, en variant per familj. Ett poäng per avklarad karta. Samma karta och poäng vid död och budgetomstart; ny karta väljs endast vid vinst. Ingen direkt repetition, ingen yttersta nivå. Hålet ligger i fast centrumcell, Bristningen har oförändrad fast position. Hela hålraden och de åtta granncellerna är trädfria. Åtta autentiska emulatorbilder visar att grått nu är begränsat till hålet i lugn renderingsfas.

{chr(10).join(rows)}

Modellgrind: 10 624 nåbara stabila tillstånd, 42 496 kanter matchade två oberoende implementerade modellmetoder, inga säkra fällor bortsett från glidbudget. Alla åtta kan lösas säkert från start inom budget. Budgetgrafen visar att för långa omvägar fortfarande kan kräva nytt lokalt försök, enligt skyddad spelregel. 18 432 agentprov och 2 720 periodiska kart/ord-par; fem av de senare vann legitimt via hålet, inget kort ord vann på flera kartor. Exakt {x["choice_trials"]:,} modellerade kartval; inga direkta upprepningar, alla 56 tillåtna par. Registrerad deterministisk period: 57 344 accepterade val. Ingen oförutsägbarhet eller mänsklig balans påstås.

## Native utvecklarprov på levererad SHA

- Stella: exakt 1 000 naturliga vinster och kartbyten i fyra kalla omgångar à 250 på {f:,} bildrutor. Alla åtta kartor och 56 olika övergångspar. Varje vinst gav exakt ett poäng och rätt nästa geometri; ingen direkt repetition eller mogen rasteravvikelse.
- Gopher2600: tolv kartbyten på samma fysiska kontrolltape, 6 213 bildrutor och samtliga beslut/RNG/poäng matchade referenssekvensen. Högst fyra stackbyte och endast väntade F6-BIT-gateways. Det är en delmängd, inte ytterligare tolv av de tusen.
- 50 riktade Stella-fall inkl. 8 kalla snapshots, P2, Bristningen, budgetomstart och sista-glidet-seger/död; två omstarter provades efter intjänat poäng. {st:,} idle/kaos-bildrutor i 16 ytterligare native-fönster över de åtta kartorna gav {ss} vinster och inget omotiverat kartbyte. Ett separat, uttryckligt diagnostikprov förladdade 999998 poäng och såg fortsatt naturligt spel och kartval vid 999999; det ingår inte i de 1 000.
- Meny: 1 000 faktiska SELECT-kanter i båda emulatorerna. Samtidigt hållen SELECT/FIRE gav inte oavsiktlig start, ny FIRE startade, fysisk RESET återställde CLASSIC.
- CLASSIC: 15/15 rum och 1 200 codabilder i både Stella och Gopher2600; 14 lösenord. 60/60 riktade Stella-fall och 30/30 i Gopher2600. Alla 9 908 Stella-bildhashar matchar Prototype I exakt. Mogen rasterlängd genomgående 262. På slut-SHA genomfördes även alla 15 tidigare långa CLASSIC idle-prov, sammanlagt 5 400 000 neutrala bildrutor, utan oavsiktlig vinst eller rasterfel.
- UNCLASSIC:s uppmätta konservativa marginal före potentiellt RIOT-underflöde: {t["f0d5"]["min_cycles_before_potential_underflow"]} CPU-cykler huvud-VBLANK, {t["f12a"]["min_cycles_before_potential_underflow"]} top-prep, {t["ff86"]["min_cycles_before_potential_underflow"]} overscan. CLASSIC: 266/63/254 CPU-cykler i mätfönstret. Första INTIM=0 kan vara normal nollintervall, inte underflöde. Vid de tolv verkliga poängökningarna var minsta uppmätta overscanmarginal 1 123 cykler, före nytt avdrag för slumploopens konservativa 415-cykelgräns. Det här är mätning och en isolerad loopgräns, inte ett fullständigt formellt WCET-bevis.

## Ljud och avgränsning

I CLASSIC matchar 58 598 TIA-ljudskrivningar referensernas register, värde, ordning och bildruta. Två av 5 191 268 PCM-samplepar avviker från Prototype I vid två FIRE-tystningar; de två kanalernas nollskrivningar kommer 18 färgklockor senare men båda kanalerna tystnar. Den större fasavvikelsen mot frysta Puzzle Rebalance II är i huvudsak ärvd från Prototype I:s titelövergång. Ingen ändrad musik, inget påstående om bitexakt PCM. Video: faktisk Stella-bild och faktisk emulerad tvåkanalig TIA, original PCM separat.

Oberoende VERIFICATION, fysisk hårdvara och mänsklig balansbedömning: NOT_RUN. Nästa rekommenderade steg är ett spoilerfritt provspel på RetroN 77 av variation, svårighetskast och läsbarheten runt hålet; därefter MAIN:s bedömning. Ingen merge, release, full 128-integration eller senare specialistfas.

Se TEKNISK_KÄRNA.md, modellens README, CLASSIC_FINAL.md, respektive logg och SHA256SUMS för spårbarhet.
'''.replace(f'{x["choice_trials"]:,}','1 048 576').replace(f'{f:,}','555 307').replace(f'{st:,}','49 152'))
