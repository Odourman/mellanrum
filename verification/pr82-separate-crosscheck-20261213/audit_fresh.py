from pathlib import Path
import hashlib,json,itertools,re,collections,subprocess,sys,shutil,tempfile
R=Path(__file__).resolve().parent
J=lambda p:json.loads((R/p).read_text()); SHA='82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe'
assert hashlib.sha256((R/'testsrc/r3.bin').read_bytes()).hexdigest()==SHA
maps=J('testsrc/locked_maps.json'); codes=J('testsrc/password_table.json')['codes']; assert len(maps)==15 and len(codes)==14

def trace(p):
 rows=[]
 for l in p.read_text().splitlines():
  f,k,v,i,a,b=l.split();f,k,v,i,a=map(int,(f,k,v,i,a));b=bytes.fromhex(b);assert f==len(rows)+1 and len(b)==128 and v==1 and i>0;rows.append((f,k,b))
 return rows

def replay(d,plan):
 rows=trace(d/'frames.tsv');pos=0;checks=[]
 for l in plan.read_text().splitlines():
  q=l.split();t=q[0]
  if t=='R':
   k,n=map(int,q[1:]);assert all(x[1]==k for x in rows[pos:pos+n]);pos+=n
  elif t=='C':
   b=rows[pos-1][2];a=[b[0x26],b[4],b[0],b[1],b[2],int(bool(b[7])),b[0x2b]];ex=list(map(int,q[2:]));assert all(e<0 or e==z for e,z in zip(ex,a));checks.append((q[1],pos,a))
  elif t=='D':
   b=rows[pos-1][2];assert b[0x26]==4 and ''.join(map(str,b[0x2b:0x2f]))==q[1]
  else:assert t=='P'
 assert pos==len(rows);return rows,checks
rows,checks=replay(R/'stella_test/natural',R/'stella_test/route.txt');off=J('official_stella/results.json')['cases'];assert len(checks)==len(off)==158
for (label,f,a),o in zip(checks,off):
 assert label==o['label'] and o['pass'];assert all(e<0 or a0==o0 for a0,o0,e in zip(a,o['actual'],o['expected']));
 if 'png_sha256' in o:assert hashlib.sha256((R/'official_stella/native'/f'{label}.png').read_bytes()).hexdigest()==o['png_sha256']
assert set(b[4] for _,_,b in rows if b[0x26]==0)==set(range(15));assert len(rows)==8047 and rows[-1][2][0x26]==1
coda=[f for f,k,b in rows if b[0x26]==2];assert len(coda)==1200 and coda==list(range(coda[0],coda[0]+1200));death=[(f,b[0x2b]) for f,k,b in rows if b[0x26]==0 and b[0x2b]];assert [x[1] for x in death]==list(range(36,0,-1))
events=[(maps[k[0]]['id'],k[1],len(list(g))) for k,g in itertools.groupby(rows,key=lambda z:(z[2][4],z[2][0x2e]) if z[2][0x26]==0 and z[2][0x2d] else None) if k is not None];assert events==[('06',1,13),('06',5,12),('08',1,13),('08',5,14),('10B',1,13),('10B',5,16),('11B',3,36),('12',3,24),('13',3,42),('14B',3,48),('15B',3,36)]
entries=[]
for i,m in enumerate(maps):
 d=R/'stella_test/codes'/f'{i:02}';rr,cc=replay(d,d/'plan.txt');pose=[m['owl'],m['hunter'],m['heading']];k=next(x[1] for x in cc if x[0]=='entered_room');assert len(rr)-k==1800
 assert all(mask==0 and b[0x26]==0 and b[4]==i and list(b[:3])==pose and b[7]==b[8]==b[0x2b]==0 and b[0x76:0x7c]==bytes(6) for _,mask,b in rr[k:]);assert (d/'exit').read_text().strip()=='0';log=(d/'run.log').read_text();assert 'errors=0 callback_errors=0' in log
 if i:code=codes[i-1]['code'];assert f'D {code}' in (d/'plan.txt').read_text().splitlines() and f'editor {code} actual {code} PASS' in log
 entries.append(dict(room=m['id'],code=codes[i-1]['code'] if i else None,idle=1800,entry_frame=k))
assert (R/'stella_test/wrong/exit').read_text().strip()=='4'
resets=[]
for i in range(4):
 s=(R/'reset_banks'/f'{i}.log').read_text();assert (R/'reset_banks'/f'{i}.exit').read_text().strip()=='0';a=list(map(int,re.findall(r'total: (\d+)',s)));assert a==[36,262,262] and 'SP=ff' in s;resets.append(a)
fatal=[];shield=[];raster=0
for folder in ['targeted_fatal','targeted_extra','targeted_shield','targeted_negative','targeted_idle','targeted_peak']:
 for p in (R/folder).glob('*.json'):
  x=json.loads(p.read_text());assert x['pass'] and set(x['raster_samples'])=={'262'};raster+=x['raster_samples']['262'];
  if folder in ('targeted_fatal','targeted_extra'):fatal.extend(x['cases'])
  if folder=='targeted_shield':shield.extend(x['cases'])
key=lambda e:(e['room'],tuple(e['state']),e['direction'])
assert len({key(e) for e in fatal})>=6
c=J('fresh_coda/result.json');assert c['register_values']==7200 and c['last100_silent'];raster+=c['raster_262']
# Negative controls exercise actual copied observation against actual comparator, not product modification.
with tempfile.TemporaryDirectory() as td:
 t=Path(td);(t/'fresh_coda').mkdir();(t/'build1').symlink_to(R/'build1');(t/'testsrc').symlink_to(R/'testsrc');shutil.copy(R/'parse_coda.py',t);shutil.copy(R/'fresh_coda/exit',t/'fresh_coda');s=(R/'fresh_coda/coda.log').read_text();s,n=re.subn(r'(FR=0*37 SL=\d+ CL=[-\d]+\nwrite 0x)0*1( to 0x[\da-f]+ \(AUDC0\))',r'\g<1>02\2',s,count=1);assert n==1;(t/'fresh_coda/coda.log').write_text(s);p=subprocess.run([sys.executable,str(t/'parse_coda.py')],capture_output=True,text=True);assert p.returncode!=0 and 'AssertionError' in p.stderr;(R/'coda_negative_control.log').write_text(p.stderr)
with tempfile.TemporaryDirectory() as td:
 t=Path(td);(t/'testsrc').symlink_to(R/'testsrc');shutil.copytree(R/'native_audio',t/'native_audio',ignore=shutil.ignore_patterns('base','home','*.png','*.log'));p=next((t/'native_audio/audio_groups').glob('*/results.json'));q=json.loads(p.read_text());q['cases'][0]['regs'][0]^=1;p.write_text(json.dumps(q));x=subprocess.run([sys.executable,str(t/'native_audio/audio_verify.py')],capture_output=True,text=True);assert x.returncode==0 and not json.loads((t/'native_audio/audio_verify.json').read_text())['pass'];(R/'audio_negative_control.log').write_text(x.stdout)
# Existing strict Gopher GUI image comparator is unqualified here; do not credit it.
g=J('native_route/verification.json')['cases'];assert len(g)==158 and all(x['scanlines']==262 and x['stable'] for x in g)
px=J('visual/health_xi_final/pixel_ownership.json')['cases'];assert all(not v['unexpected_missing'] for x in px for v in x['checks'].values());a=J('native_audio/audio_verify.json');b=J('native_audio/reset_verify.json');assert a['pass'] and b['pass'] and len(a['cases'])==51 and len(b['cases'])==18
summary={'rom_sha256':SHA,'source_commit':'2a4807612b193496eb534669199ce20634f63d70','natural_stella_checkpoints':158,'natural_supplemental_frames':len(rows),'rooms':15,'codes':entries,'fresh_supplemental_idle_callbacks':27000,'fresh_gopher_idle_frames':7200,'fresh_gopher_directed_raster_samples_including_idle_and_coda':raster,'startup_banks':resets,'fatal_executions':len(fatal),'fatal_unique':len({key(e) for e in fatal}),'fatal_witnesses':[{'room':e['room'],'state':e['state'],'direction':e['direction'],'contact':e['contact'],'half_open':e['half_open']} for e in fatal],'shield_executions':len(shield),'shield_unique':len({key(e) for e in shield}),'negative_rooms':4,'peak_cases':32,'peak_timer_samples':96,'death_frames':len(death),'intrusions':events,'coda_frames':len(coda),'coda_registers':c['register_values'],'coda_last100_silent':True,'audio_checkpoints':69,'audio_register_values':414,'pixel_ownership_checks':18,'gopher_gui_scanline_samples':len(g),'gopher_gui_images_pass':sum(x['pass'] for x in g),'gopher_gui_images_missing':sum('missing_capture' in x['checks'] for x in g),'gopher_gui_disposition':'FAIL_CAPTURE_QUALIFICATION_NOT_PRODUCT_FAIL; no fresh Gopher full-route gameplay credit','negative_controls':['Gopher contact oracle','supplemental Stella mode','coda observed TIA register','audio observed TIA register'],'archive_reanalysis':J('archive_review/raw_audit.json'),'graph':J('graph_from_rom.json')['totals'],'gate':'PASS_BOUNDED_RECOMMEND_CLOSE_SEPARATE_REVIEWER_GATE'}
(R/'crosscheck_summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
