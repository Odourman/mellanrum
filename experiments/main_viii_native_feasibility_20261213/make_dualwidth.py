from pathlib import Path
import shutil, re, json, subprocess as sp, hashlib
R=Path(__file__).parent; B=R/'top_prep_lab'; D=R/'dualwidth_lab'; D.mkdir(exist_ok=True)
for p in B.iterdir():
 if p.is_file() and p.suffix in ('.asm','.inc','.json','.py','.md') and ('results' not in p.name and not p.name.startswith('audio_native_')): shutil.copy2(p,D/p.name)
A=json.load(open(R/'art/DATA/ART_TARGET_16x32_UNQUALIFIED.json'))['phase_masks_16strings_32rows'];profiles=[]
# Alternate per-line updates to missile widths. Keep the two intervals disjoint
# (including their largest used width), no complete hiding by P0's missile.
# P0/P1 player width and copy bits unchanged. First line black width changes,
# pale starts at 2; no temporal multiplex or arbitrary skipped scanlines.
for phase,rows in enumerate(A):
 best=None
 for p0 in range(15):
  for p1 in range(p0+2,16):
   vw=[w for w in [1,2,4,8] if p1+w<=16];pw=[w for w in [1,2,4,8] if p0+w<=p1];dp={(8,2):(0,[])}
   for j,row in enumerate(rows[2:]):
    nd={}
    for (w,e),(cost,seq) in dp.items():
     for nw,ne in ([(v,e) for v in vw] if j%2==0 else [(w,v) for v in pw]):
      pix=['.']*16;pix[p1:p1+nw]=['V']*nw;pix[p0:p0+ne]=['S']*ne
      c=sum(0 if a==b else 4 if a=='E' and b=='V' else 2 if a=='E' and b=='S' else 1 if a=='E' and b=='.' else 3 for a,b in zip(row,pix))
      v=(cost+c,seq+[(nw,ne)])
      if (nw,ne) not in nd or v<nd[nw,ne]:nd[nw,ne]=v
    dp=nd
   cost,seq=min(dp.values());cand=(cost,p0,p1,seq)
   if best is None or cand<best:best=cand
 cost,p0,p1,seq=best;profiles.append({'phase':phase,'score':cost,'pale_x':p0,'void_x':p1,'widths':seq});print(phase,cost,p0,p1,seq)
(D/'dualwidth_profiles.json').write_text(json.dumps(profiles,indent=2));s=(B/'sprites_g.inc').read_text()
for i,r in enumerate(profiles):
 vals=[(w.bit_length()-1)*16 if j%2==0 else (e.bit_length()-1)*16 for j,(w,e) in enumerate(r['widths'])];s=re.sub(r'RuptureMotion'+str(i)+r':\n(?: byte [^\n]*\n)+','RuptureMotion'+str(i)+':\n byte '+','.join(f'${v:02x}' for v in vals[::-1])+'\n',s)
(D/'sprites_g.inc').write_text(s);s=(B/'rupture.inc').read_text().replace(' stx ENAM0',' stx NUSIZ0');s=re.sub(r'WidthPaleX: byte .*','WidthPaleX: byte '+','.join(str(r['pale_x']) for r in profiles),s);s=re.sub(r'WidthVoidX: byte .*','WidthVoidX: byte '+','.join(str(r['void_x']) for r in profiles),s);(D/'rupture.inc').write_text(s)
with (D/'build.log').open('w') as f:sp.run([str(R/'kit/kit/bin/dasm'),'r3.asm','-f3','-DDAMAGE=0','-or3.bin','-lr3.lst','-sr3.sym'],cwd=D,stdout=f,stderr=sp.STDOUT,check=True)
b=(D/'r3.bin').read_bytes();assert len(b)==16384 and b[:12288]==(B/'r3.bin').read_bytes()[:12288];print(hashlib.sha256(b).hexdigest())
