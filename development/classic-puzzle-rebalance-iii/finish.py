"""Refuse final packaging unless all mandatory development evidence is present and bound."""
import collections,json,hashlib,sys,re,io,zipfile,os,wave
from pathlib import Path
import numpy as np
W=Path.cwd();R=Path(sys.argv[1]);sha='4380410822db1a790b161249edb50a00e33edf85a902a1219fc8f77ef9d3fbc0'
commit='615effa61652c02d23421a0fc83bdca5b5fa582f'
B='MELLANRUM_CLASSIC_PUZZLE_REBALANCE_III'
def read(p):return json.loads(Path(p).read_text())
def lines(p):return [z.split() for z in Path(p).read_text().splitlines()]
def dig(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def st(p):return int(Path(p).stat().st_size)
rom=W/'src/candidate.bin';assert st(rom)==16384 and dig(rom)==sha
assert dig('FINAL/1/candidate.bin')==dig('FINAL/2/candidate.bin')==dig('readback/candidate.bin')==sha
assert Path('SMOKE-FRESH.log').read_text().rstrip().endswith('SMOKE_PASS')
native=read('native/INDEX.json');assert len(native)==28 and all(x['sha']==sha for x in native)
n=collections.Counter(); arcs=set()
for v in native:
 n[v['tag']]+=v.get('idle',v.get('wins',0));arcs.update(tuple(x) for x in v.get('arcs',[]))
assert n=={'classic-idle':5400000,'unclassic-idle':2880000,'wins':1000} and len(arcs)==20
p2=read('p2/RESULT.json');assert len(p2)==15
acts=[]
for j in range(0,15,5):
 a=p2[j:j+5]
 acts.append([sum(x[k][s] for x in a) for k in ('old','new') for s in ('waves','active')])
assert acts[0][2]==0 and 0<acts[1][2]<acts[2][2] and acts[2][2]<acts[2][0]
case=[read(p) for p in Path('final-cases').glob('*/case.json')]
assert len(case)==65 and all(x['rom_sha']==sha and set(x['raster'])<={'37','262'} for x in case)
assert all(sum(x['mode']==v for x in case)==15 for v in ('password','blocked','fatal','budget'))
truefatal=sum(x['mode']=='fatal' and x.get('applicability')!='NOT_REACHABLE' for x in case);last=sum(bool(x.get('last_debit_win')) for x in case)
assert truefatal==13 and last>=3
stella=read('release-classic/campaign.json');assert stella['rom_sha256']==sha and len(stella['rooms'])==15 and stella['raster']=={'37':1,'262':12478}
G=lines('release-gopher.tsv'); assert len(G)==12479 and all(v[2]=='262' for v in G[1:])
def room(z):a=bytes.fromhex(z[4]);return a[5],a[38]
rooms={room(v)[0] for v in G if room(v)[1]==0}
assert rooms==set(range(15)) and sum(room(v)[1]==2 for v in G)==1200 and room(G[-1])[1]==1
gc=read('release-gopher.json');assert gc['maximum_stack_bytes']<=4
H=[lines(f'gopherpass/{i}.tsv') for i in range(1,16)];assert all(room(v[-1])==(i-1,0) and all(f[2]=='262' for f in v[1:]) for i,v in enumerate(H,1))
U=read('uc-base/frames.json');V=read('uc-release/frames.json');assert [f[5] for f in U]==[f[5] for f in V] and len(V)==29749
assert dig('uc-base/audio.wav')==dig('uc-release/audio.wav')
Ga=lines(R/'evidence/native/gopher/repeat.tsv');Gb=lines('uc-final-gopher.tsv');assert Ga==Gb and len(Gb)==29749
def audiobus(p):return [z[:6] for z in lines(p) if 0x15<=int(z[4],16)<=0x1a]
a=audiobus(R/'evidence/native/gopher/repeat.tsv.bus');b=audiobus('uc-final-gopher.tsv.bus');assert a==b
panel=read('panel-release/frames.json')
edge=sum((int(bytes.fromhex(x[2])[0x7a]!=0)!=int(bytes.fromhex(y[2])[0x7a]!=0)) for x,y in zip(panel,panel[1:]))
S=read('stress/RESULT.json');assert len(S)==15 and all(x['sha']==sha and x['raster_err']==0 for x in S)
c0=read('coda-base/frames.json');c1=read('coda-release/frames.json')
starts=[next(i for i,x in enumerate(z) if bytes.fromhex(x[2])[38]==2) for z in (c0,c1)]
assert starts==[8572,11196]
z,e=starts;assert all(c0[z+i][5]==c1[e+i][5] for i in range(1,1200))
def pcm(path,rows,n):
 with wave.open(str(path)) as f:
  f.setpos(rows[n-1][4])
  return np.frombuffer(f.readframes(rows[n+1199][4]-rows[n-1][4]),'<i2').reshape(-1,2)
u=pcm('coda-base/audio.wav',c0,z);v=pcm('coda-release/audio.wav',c1,e);pcm_diff=int(np.any(u!=v,axis=1).sum())
def coda_audio(p,start):
 x=[]
 for f,_,y,c,k,v in audiobus(p):
  f=int(f)-start
  if 0<=f<1200:x.append([f,int(y),int(c),k,v])
 return x
old=R/'audio/runs/final-61dc87409bb458992f889beab01264c7293d0f6e61aeedd38f140a60093ad5c3/classic.tsv.bus'
C,D=coda_audio(old,z),coda_audio('coda-release-aligned.tsv.bus',e)
assert len(C)==len(D)==7200 and [(f,k,v) for f,y,c,k,v in C]==[(f,k,v) for f,y,c,k,v in D]
ph=collections.Counter((y1-y0)*228+c1-c0 for (f,y0,c0,k,v),(f1,y1,c1,k1,v1) in zip(C,D))
M=read('MAPS.json');A=read('DEEP-MODEL.json');assert len(M)==len(A)==15
assert sum(x['states'] for x in M)==9996 and sum(x['shortest'] for x in M)==313
video=W/'release-video/real.mp4';vm=read('release-video/metadata.json')
assert vm['rom']==sha and vm['recorded_frames']==12479 and st(video)>0
table='| Rum | Glidbudget | Kortaste säkra lösning | Minst P1-stopp |\n|---:|---:|---:|---:|\n'+'\n'.join(f"| {m['id']} | {m['budget']} | {m['shortest']} | {a['minimum_p1_stops']} |" for m,a in zip(M,A))
report=f"""# MELLANRUM: CLASSIC Puzzle Rebalance III
**BUILD_PASS / DEVELOPER_EMULATOR_PASS i provdomänen / HUMAN_PLAYTEST_PENDING / RELEASE_HOLD.**
Källcommit: {commit}. NTSC F6; 16 384 byte; 128 byte RIOT. ROM SHA-256: {sha}.
Referens a9bf427819744f04f4e1b5eb1062040c7fd10f9e / 61dc87409bb458992f889beab01264c7293d0f6e61aeedd38f140a60093ad5c3 oförändrad. Källgren romdev-xiii/classic-puzzle-rebalance-iii.

## Kampanj och kontinuitet
MAIN:s 15 exakta logiska kartor och budgetar; 1–3:s geometri orörd. Ingen sänkt budget. Säkra kortaste vägar summerar till 313 glid. Separat BFS/DP gav 9 996 säkert nåbara tillstånd som har lösning utan död om budgeten bortses från. I alla nya rum ryms även kortaste säkra ankomst + optimalt avslut för samtliga sådana tillstånd. Alla säkra prefix upp till åtta drag och en säker avvikelse längs en optimal väg kan repareras i nya rum. Detta är inte garanti för godtyckliga omvägar. 163 800 periodiska modellprov (5 460 ord per rum × två budgetar), ingen enkel periodisk vinst i nya rum. Modellering ersätter inte speltest.

{table}

## Verkliga prov
- Två byteidentiska rena native DASM-byggen och samma sammansättning efter GitHub-återläsning. Faktisk gemensam SMOKE_PASS. Inga ändrade timers, RAM-allokeringar, bankportar eller extra hårdvara. Bank 0 och 2 byteidentiska.
- CLASSIC: 15/15 och hel coda i **båda** emulatorer; 12 478 mogna 262-radsbilder per genomspelning. 14 lösenord och kall rum 1 i båda. 15 blockerade drag och 15 fulla lokala omstarter med exakt 32/16/8/2-varning, {truefatal} naturligt tillgängliga dödsfall med återhämtning. Rum 4 och 11 har ingen dödlig kant från nåbart säkert läge i modellen. {last} verifierade säkra nollmarginalsvinster. 5 400 000 neutrala bilder utan självvinster; {sum(x['frames'] for x in S):,} extra varierade faktiska bildrutor. Gopher: stack högst 4 byte och endast avsedda F6-portar.
- UNCLASSIC: exakt bild och PCM i 29 749 Stella-bilder; samma hela RAM och {len(a):,} absoluta TIA-ljudskrivningar i Gopher på samma jämförelsespår. 1 000 naturliga vinster, 20 tillåtna kartövergångar; poäng, kartor och RNG mot fryst referens. 2 880 000 neutrala bildrutor; SELECT/FIRE/RESET ingår i panelspåret. Ingen expansion.
- Tidsstyrt P2 på identiska neutrala indata per rum (9 600 bilder per rum): akt I {acts[0][0]}→{acts[0][2]} vågor, {acts[0][1]}→{acts[0][3]} aktiva bilder; akt II {acts[1][0]}→{acts[1][2]}, {acts[1][1]}→{acts[1][3]}; akt III {acts[2][0]}→{acts[2][2]}, {acts[2][1]}→{acts[2][3]}. Befintliga händelseutlösta lås, ljuddesign och budgetvarningar ändrades inte. Provet mäter inte hur ofta en människa når en viss exponering.
- Coda: originalterrängen och P1:s referenspose är isolerade från rum 15; uggleflykten och musiktabellerna orörda. Matchad ingångsfas ger 1 199/1 200 bildhashar exakt; första callback visar slutet av det föregående, olika spelrummet. Samtliga 7 200 TIA-registervärden/ordning identiska i matchad Gopher-coda; absoluta fasskillnader per färgklocka: {dict(sorted(ph.items()))}. {pcm_diff:,} av {len(u):,} PCM-par skilde i Stella. Ingen påstådd bitidentisk ljudvåg vid olika föregående spelrutter. Kärnscener/takt/längd bevarade.
- Längre färgkontroll: träd närmast stenen kan ärva stenkernelns grå ton på vissa nya stenkombinationer, utan ändrad form eller kollisionscell. P2:s befintliga stil kan tillfälligt klippa träd. Rekommenderat provspel: rummen 8→9, 12→13 och 15.

Longplay: faktiska 12 479 Stella-bilder vid 60 Hz med emulatorns tvåkanaliga TIA-ljud. Ingen RAM-injektion för kampanj, lösenord, vinst eller idle.
Oberoende VERIFICATION, PACHINKO, fysisk Atari/RetroN 77 och mänsklig acceptans: NOT_RUN. Ingen merge, release, tagg eller produktpromotion.
"""
out=W/'delivery';out.mkdir(exist_ok=True)
(out/'SLUTRAPPORT.md').write_text(report)
(out/'RUMSTABELL_SPOILERFRI.md').write_text('# CLASSIC Puzzle Rebalance III – rumstabell\n\n'+table+'\n')
(out/f'{B}.bin').write_bytes(rom.read_bytes())
(out/'RESULT.json').write_text(json.dumps({'commit':commit,'rom_sha256':sha,'native':dict(n),'unclassic_arcs':sorted(arcs),'p2':acts,'coda_tia_phase_colorclocks':ph,'coda_pcm_pairs_different':pcm_diff,'coda_pixel_hashes_match':1199,'stella_directed':len(case),'gopher_passwords':len(H),'panel_mode_changes':edge,'stress_native_frames':sum(x['frames'] for x in S),'video':vm},indent=2))
from shutil import copyfile
copyfile(video,out/f'{B}_LONGPLAY.mp4')
# Include full source, harnesses, inputs, logs and sufficient proof to reproduce.
items={}
for p in Path('FINAL/1').iterdir():items['rom/src/'+p.name]=p
for p in list(Path('checkpoint/tools').iterdir())+list(Path('checkpoint').glob('*.py'))+[Path('stress-final.py'),Path('finish.py')]:
 items['tools/'+p.name]=p
for name in ['ORDER.txt','RESUME.md','MAPS.json','NATIVE-MAPS.json','DEEP-MODEL.json','SMOKE-FRESH.log','p2-final.log','native-final.log','release-gopher.json','release-gopher.tsv','release-gopher.tsv.bus','uc-final-gopher.json','uc-final-gopher.tsv','uc-final-gopher.tsv.bus','coda-release-aligned.json','coda-release-aligned.tsv.bus']:
 items['evidence/'+name]=Path(name)
for name in ('native','final-cases','gopherpass','stress','p2','release-classic'):
 for p in Path(name).rglob('*'):
  if p.is_file() and (p.suffix in ('.tape','.json','.log','.tsv','.bgra','.bus') or p.name=='tape'):
   items['evidence/'+str(p)]=p
for p in [out/'SLUTRAPPORT.md',out/'RUMSTABELL_SPOILERFRI.md',out/'RESULT.json',out/f'{B}.bin',out/f'{B}_LONGPLAY.mp4']:
 items[p.name]=p
items['evidence/coda-phase-matched.tape']=Path('classic/aligned64.tape')
items['evidence/video-metadata.json']=Path('release-video/metadata.json')
items['evidence/GEOMETRY.json']=Path('GEOMETRY.json')
items['tools/geometry-audit.py']=Path('geometry-audit.py')
items['evidence/PANEL.tape']=R/'evidence/native/panel/panel.tape'
items['evidence/UNCLASSIC-29K.tape']=R/'evidence/native/gopher/repeat.tape'
items['evidence/UNCLASSIC-base-gopher.tsv']=R/'evidence/native/gopher/repeat.tsv'
items['evidence/UNCLASSIC-base-gopher.tsv.bus']=R/'evidence/native/gopher/repeat.tsv.bus'
items['evidence/CODA-base.tsv.bus']=old
items['evidence/CODA-base.stella.json']=Path('coda-base/frames.json')
items['evidence/CODA-final.stella.json']=Path('coda-release/frames.json')

cp=out/f'{B}_EVIDENS.zip'
with zipfile.ZipFile(cp,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 z.writestr('SHA256SUMS',''.join(f'{dig(p)}  {k}\n' for k,p in sorted(items.items())))
 for k,p in items.items():z.write(p,k)
with zipfile.ZipFile(cp) as z:
 assert z.testzip() is None
 for k,p in items.items():assert hashlib.sha256(z.read(k)).hexdigest()==dig(p)
(out/'SHA256SUMS').write_text(''.join(f'{dig(p)}  {p.name}\n' for p in sorted(out.iterdir()) if p.is_file() and p.name!='SHA256SUMS'))
print(report);print(cp,st(cp),dig(cp),len(items))
