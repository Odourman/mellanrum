#!/usr/bin/env python3
"""Apply exact source-only proposal to locked source. Do not edit frozen files."""
import pathlib,json,hashlib,re,shutil,subprocess,os,sys
from pathlib import Path
R=Path(__file__).resolve().parent.parent; BASE=R/'prior/src/coda12'; ART=R/'art/DATA/EXACT_ARTISTIC_PROPOSALS_SOURCE_ONLY.json'; D=R/'delivery'; K=R/'kit/kit/bin/dasm'; J=json.loads(ART.read_text()); sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(BASE/'r3.bin')==J['codA262_sha256']; assert sha(R/'art'/ 'REFERENCE/bank3.inc')==sha(BASE/'bank3.inc')
for f in (R/'art/REFERENCE').glob('*.inc'):assert f.read_bytes()==(BASE/f.name).read_bytes(),f

def replace(s,a,b):
 assert s.count(a)==1,(a,s.count(a));return s.replace(a,b)
def db(v):return ','.join(f'${x:02x}' for x in v)
def parse_bytes(s,label):
 m=re.search(r'^'+re.escape(label)+r':\s*byte\s+([^\n]+)(\n byte [^\n]+)*',s,re.M);assert m,label
 return [int(x[1:],16) if x.startswith('$') else int(x) for x in re.findall(r'\$[0-9a-fA-F]+|(?<!\w)\d+',m.group(0).split(':',1)[1])]
def table(s,label,old,new):
 assert parse_bytes(s,label)==old,(label,parse_bytes(s,label),old)
 pat=r'^'+re.escape(label)+r':(\s*byte\s+[^\n]+)(\n byte [^\n]+)*';return re.sub(pat,label+': byte '+db(new),s,count=1,flags=re.M)
def mk(name,visual=False,death=False,cue=False,fm=False):
 d=D/'variants'/name;d.mkdir(parents=True,exist_ok=True)
 for f in BASE.iterdir():
  if f.suffix in ('.asm','.inc','.json') and f.name not in ('native_matrix_results.json','startup_bank_fixed.json') and not f.name.startswith('shield_'):shutil.copy2(f,d/f.name)
 def read(f):return (d/f).read_text()
 def write(f,s):(d/f).write_text(s)
 if visual:
  b=read('bank3.inc');b=table(b,'ActBG',J['palettes']['before_ActBG'],J['palettes']['candidate_A_ActBG']);write('bank3.inc',b)
  b=read('rupture.inc');old=J['intrusions']['existing_60byte_arrays'];new=J['intrusions']['proposal_60byte_arrays'];assert sum(a!=b for k in old for a,b in zip(old[k],new[k]))==11
  for k in old:b=table(b,k,old[k],new[k]);
  write('rupture.inc',b)
 if death:
  b=read('sprites_g.inc');assert parse_bytes(b,'DeathFragment')==J['death']['source_DeathFragment'];assert [parse_bytes(b,k) for k in ['OwlMask','OwlMask1','OwlMask2']]==J['death']['source_U3_3x30']
  b=read('bank3.inc');m=J['death']['proposal_fragment_masks_30_each'];assert [sum(x.bit_count() for x in m[k]) for k in m]==[56,29,15]
  # Bank3 tail: $FE8C..$FEFF first 94-byte zero-padded mask; $FF00..$FF5D second.
  # Keep all old renderer labels and tables at identical addresses. Each pointer window
  # can read up to 31 bytes before/after the mask, without crossing page or hot spots.
  b=replace(b,'\nDataEnd:\n','\nOriginalDataEnd:\n ds 32,0\nDeathFragmentThin:\n byte '+db(m['FRAGMENT_THIN'])+'\n ds 32,0\n align 256\n ds 32,0\nDeathFragmentVanish:\n byte '+db(m['FRAGMENT_VANISH'])+'\n ds 32,0\nDataEnd:\n');write('bank3.inc',b)
  b=read('prep.inc');b=replace(b,' cpx #17\n bcc OwlDeathHidden\n lda #3\n bne OwlDeathReady\n',' jmp OwlDeathFragmentSelect\n ds 5,$ea ; preserve all following addresses\n');b=replace(b,' lda OwlMaskHi,x\n',' lda OwlMaskHiXI,x\n');b=replace(b,' lda OwlMaskLo,x\n',' lda OwlMaskLoXI,x\n');write('prep.inc',b)
  b=read('r3.asm');b=replace(b,'PrepEnd:\n','''OriginalPrepEnd:
; No new RAM, stack use or bank crossing. Old Coda kernel and old prep addresses unchanged.
OwlDeathFragmentSelect:
 cpx #17
 bcs DeathVisibleXI
 jmp OwlDeathHidden
DeathVisibleXI:
 lda #3
 cpx #24
 bcs DeathSelectedXI
 lda #4
 cpx #20
 bcs DeathSelectedXI
 lda #5
DeathSelectedXI:
 jmp OwlDeathReady
OwlMaskLoXI: byte <OwlMask,<OwlMask1,<OwlMask2,<DeathFragment,<DeathFragmentThin,<DeathFragmentVanish
OwlMaskHiXI: byte >OwlMask,>OwlMask1,>OwlMask2,>DeathFragment,>DeathFragmentThin,>DeathFragmentVanish
PrepEnd:
''');write('r3.asm',b)
 if cue or fm:
  b=read('music_original.inc');j=J['music'];
  if cue:b=table(b,'CueF',j['CueF_current'],j['CueF_candidate_only_on_existing_cues'])
  if fm:b=table(b,'ProfileF',j['ProfileTables_current']['ProfileF'],j['ProfileTables_Fm_optional']['ProfileF'])
  write('music_original.inc',b)
 for suffix in ('','_repeat'):
  cmd=[str(K),'r3.asm','-f3','-DDAMAGE=0',f'-or3{suffix}.bin',f'-lr3{suffix}.lst',f'-sr3{suffix}.sym'];r=subprocess.run(cmd,cwd=d,capture_output=True,text=True);(d/f'build{suffix}.log').write_text(' '.join(cmd)+'\n'+r.stdout+r.stderr);assert r.returncode==0,(name,r.stdout,r.stderr)
 assert (d/'r3.bin').read_bytes()==(d/'r3_repeat.bin').read_bytes();assert (d/'r3.bin').stat().st_size==16384
 sym={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(d/'r3.sym').read_text(),re.M)}
 base=(BASE/'r3.bin').read_bytes();rom=(d/'r3.bin').read_bytes();delta=[i for i,(a,b) in enumerate(zip(base,rom)) if a!=b];summary={'name':name,'sha256':sha(d/'r3.bin'),'size':len(rom),'delta_per_bank':[sum(i//4096==j for i in delta) for j in range(4)],'end':{k:hex(sym[k]) for k in ('MusicEnd','LogicEnd','PrepEnd','DataEnd')},'changed_offsets':[{'offset':i,'old':base[i],'new':rom[i]} for i in delta]}
 if death:
  for key in ('DeathFragmentThin','DeathFragmentVanish'):
   a=sym[key];off=0x3000+a-0xf000;assert (a&255)>=32 and (a&255)+61<=255; assert rom[off-32:off]==bytes(32) and rom[off+30:off+62]==bytes(32)
  assert sym['DataEnd']<=0xff90;assert sym['PrepEnd']<=0xff93
 for bank in range(4):assert rom[bank*4096+0xffc:bank*4096+0x1000]==bytes([0xe0,0xff]*2)
 (d/'build_summary.json').write_text(json.dumps(summary,indent=2));print({k:v for k,v in summary.items() if k!='changed_offsets'},flush=True);return summary
if __name__=='__main__':
 assert 'SMOKE_PASS' in (D/'smoke_retry.log').read_text().splitlines()[-1], 'actual fresh smoke required'
 baseline=mk('baseline');assert baseline['sha256']==J['codA262_sha256'];vis=mk('visual',visual=True);assert vis['delta_per_bank']==[0,0,0,12];pref=mk('polish',visual=True,death=True);cue=mk('cue',visual=True,death=True,cue=True);fm=mk('fm',visual=True,death=True,fm=True);(D/'builds.json').write_text(json.dumps([baseline,vis,pref,cue,fm],indent=2))
