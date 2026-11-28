#!/usr/bin/env python3
"""Static native-build audit; not an emulator test or promotion."""
from pathlib import Path
import re, hashlib, json, sys
root=Path(__file__).resolve().parent
def read(name):
 p=root/name
 syms={}
 for line in (p/'bank3.sym').read_text().splitlines():
  m=re.match(r'^(\S+)\s+([0-9a-fA-F]{4})\b',line)
  if m: syms[m[1]]=int(m[2],16)
 return (p/'MELLANRUM_16K_NTSC_F6.bin').read_bytes(), syms
def bytes_at(rom,addr,n): return rom[12288+addr-0xf000:12288+addr-0xf000+n]
new,s=read('build1')
base,b=read('../global_hold_final_polish_ii/build_fp3b_ref')
pr64,p=read('../global_hold_final_polish_iii/build_fp3b_ref')
assert hashlib.sha256(base).hexdigest()=='4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace'
assert hashlib.sha256(pr64).hexdigest()=='2110c9b62d5ff2faeb3ef56862b5d4f6c641e5da6db4682d1f3c2d91c4a4a2b7'
assert len(new)==16384
report={'scope':'STATIC_NATIVE_ROM_ONLY','sha256':hashlib.sha256(new).hexdigest(),'tables':{}}
for label,n in [('ShadowCrownOr',33),('ShadowCrownAnd',33),('ShadowStemOr',32),('ShadowStemAnd',32)]:
 a=s[label]; old=b[label]; prev=p[label]
 x=bytes_at(new,a,n); y=bytes_at(base,old,n)
 assert len(x)==n and x==y,(label,x.hex(),y.hex())
 assert a>>8==(a+n-1)>>8,(label,hex(a))
 report['tables'][label]={'address':hex(a),'domain':n,'bytes':x.hex(),'PR62_address':hex(old),'PR64_address':hex(prev),'PR64_different_indices':[i for i,(u,v) in enumerate(zip(bytes_at(pr64,prev,n),y)) if u!=v]}
# Data used by other kernels: no new indexed page crossing, exact values.
for label,n in [('NumberRows',75),('TitleLeftPF0',7),('TitleLeftPF1',7),('TitleLeftPF2',7),('TitleRightPF0',7),('TitleRightPF1',7),('TitleRightPF2',7),('GlyphA',9),('GlyphB',9),('CursorIdle',8),('CursorAck',8),('CursorDenied',8),('CursorIntercept',8),('CursorPlayNeutral',8),('CursorPlayAccepted',8),('CursorPlayDenied',8),('CursorPlayIntercept',8),('OwlReflect',4),('OwlB0',9),('OwlB1',9),('OwlB2',9),('OwlDown0',9),('OwlDown1',9),('OwlDown2',9),('OwlUp0',9),('OwlUp1',9),('OwlUp2',9)]:
 a=s[label]
 assert a>>8==(a+n-1)>>8,(label,hex(a))
 assert bytes_at(new,a,n)==bytes_at(pr64,p[label],n),label
for label,targets,high in [('CursorSpriteLo',['CursorIdle','CursorAck','CursorDenied','CursorIntercept'],False),('CursorPlayLo',['CursorPlayNeutral','CursorPlayAccepted','CursorPlayDenied','CursorPlayIntercept'],False),('CursorPlayHi',['CursorPlayNeutral','CursorPlayAccepted','CursorPlayDenied','CursorPlayIntercept'],True),('OwlFrameLo',['OwlB0','OwlDown0','OwlB0','OwlUp0','OwlB1','OwlDown1','OwlB1','OwlUp1','OwlB2','OwlDown2','OwlB2','OwlUp2'],False)]:
 assert bytes_at(new,s[label],len(targets))==bytes((s[t]>>8 if high else s[t]&255) for t in targets),label
 assert s[label]>>8==(s[label]+len(targets)-1)>>8,label
assert len({s[k]>>8 for k in ['CursorIdle','CursorAck','CursorDenied','CursorIntercept']})==1
assert len({s[k]>>8 for k in ['BlankSprite','OwlB0','OwlB1','OwlB2','OwlDown0','OwlDown1','OwlDown2','OwlUp0','OwlUp1','OwlUp2']})==1
for k in ['Frame','NumberContinue','NextRow','Stem13','PrepareOwlFrame','SelectReload','SelectOwlBand','F6ScoreTrampoline','F6BankReset','VerticalPrepBank','CodaPalette']:
 assert s[k]==p[k],(k,hex(s[k]),hex(p[k]))
assert new[:12288]==pr64[:12288], 'score/helper banks changed'
assert s['pfbuf']==0x80 and s['owlRenderScratch']==0xa0 and s['mapRows']==0xb0
report['banks']=[hashlib.sha256(new[i:i+4096]).hexdigest() for i in range(0,16384,4096)]
report['static_checks']='PASS'; report['emulator_checks']='NOT_RUN'
(root/'build1'/'FP3B_STATIC_AUDIT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
