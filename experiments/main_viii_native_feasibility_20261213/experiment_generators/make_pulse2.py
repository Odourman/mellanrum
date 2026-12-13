from pathlib import Path
import json,re
R=Path(__file__).parent; B=R/'combined_width';D=R/'combined_pulse'; A=json.load(open(R/'art/DATA/ART_TARGET_16x32_UNQUALIFIED.json'))['phase_masks_16strings_32rows'];profiles=[]
# Full scanline P0/P1 every line; alternate NUSIZ1 and ENAM0 writes on successive lines, no frame flicker.
for phase,rows in enumerate(A):
 best=None
 for p0 in range(15):
  for p1 in range(9):
   dp={(8,1):(0,[])}
   for j,row in enumerate(rows[2:]):
    nd={}
    for (w,e),(cost,seq) in dp.items():
     for nw,ne in ([(v,e) for v in [1,2,4,8]] if j%2==0 else [(w,v) for v in [0,1]]):
      pix=['.']*16;pix[p1:p1+nw]=['V']*nw
      if ne:pix[p0:p0+2]=['S']*2
      c=sum(0 if a==b else 4 if a=='E' and b=='V' else 2 if a=='E' and b=='S' else 1 if a=='E' and b=='.' else 3 for a,b in zip(row,pix));c+=2 if all(c!='V' for c in pix) else 0
      v=(cost+c,seq+[(nw,ne)])
      if (nw,ne) not in nd or v<nd[nw,ne]:nd[nw,ne]=v
    dp=nd
   cost,seq=min(dp.values());cand=(cost,p0,p1,seq)
   if best is None or cand<best:best=cand
 cost,p0,p1,seq=best;profiles.append({'phase':phase,'score':cost,'pale_x':p0,'void_x':p1,'width_enable':seq});print(phase,cost,p0,p1,seq)
(D/'pulse_profiles.json').write_text(json.dumps(profiles,indent=2));s=(B/'sprites_g.inc').read_text();
for i,r in enumerate(profiles):
 vals=[(w.bit_length()-1)*16 if j%2==0 else 2*e for j,(w,e) in enumerate(r['width_enable'])];s=re.sub(r'RuptureMotion'+str(i)+r':\n(?: byte [^\n]*\n)+','RuptureMotion'+str(i)+':\n byte '+','.join(f'${v:02x}' for v in vals[::-1])+'\n',s)
(D/'sprites_g.inc').write_text(s)
s=(B/'rupture.inc').read_text();s=re.sub(r'WidthPaleX: byte .*','WidthPaleX: byte '+','.join(str(r['pale_x']) for r in profiles),s);s=re.sub(r'WidthVoidX: byte .*','WidthVoidX: byte '+','.join(str(r['void_x']) for r in profiles),s)
for prefix in ['Rupture0','RuptureStone0']:
 a=s.index(prefix+'Core:');b=s.index(prefix+'Done:',a);core=s[a:b];second=core.replace(prefix+'Core:',prefix+'CoreB:').replace(' stx NUSIZ1',' stx ENAM0');core=core.replace(' jmp '+prefix+'Core\n',' jmp '+prefix+'CoreB\n');s=s[:a]+core+second+s[b:]
(D/'rupture.inc').write_text(s)
