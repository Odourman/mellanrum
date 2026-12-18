"""Install donor visible kernel into audited R3 padding, no gameplay dispatch yet."""
import sys,re
from pathlib import Path
src=Path(sys.argv[1]); plan=Path(sys.argv[2]).read_text()
names=set()
for line in plan.splitlines():
 a=re.match(r'^([A-Za-z]\w*)\s*(?:[:=])',line)
 if a:names.add(a[1])
def segment(start,end):
 i=plan.index(start);j=plan.index(end,i);return plan[i:j]
def local(s):
 return '\n'.join(re.sub(r'\b[A-Za-z]\w*\b',lambda m:'Fri_'+m[0] if m[0] in names and (m.start()==0 or l[m.start()-1]!='$') else m[0],l.split(';')[0]) for l in s.splitlines())+'\n'
def put(p,needle,replacement):
 f=src/p;s=f.read_text();assert s.count(needle)==1,(p,needle,s.count(needle));f.write_text(s.replace(needle,replacement))
h=segment('AUDC0=','        ORG')
for name in ['Shadow','Atlas','Helpers','Kernel']:
 label=f'Plan{name}'
 data=segment(label+'Start:\n',label+'End:')
 (src/f'fri_{name.lower()}.inc').write_text('; Exact PR70 donor code with local namespace. Not routed.\n'+local(data))
(src/'fri_ram.inc').write_text('; PR70 FRI RAM layout: valid only in independently scheduled FRI mode.\n'+local(h))
put('main.asm','; bank 0 reserved',' include "fri_ram.inc"\n; bank 0 reserved')
put('text_g.inc',' align 256\nTextNumericCenterLine:', ' include "fri_shadow.inc"\n if * > $f400\n  err\n endif\n align 256\nTextNumericCenterLine:')
put('text_data_g.inc',' align 256\nLabelL0:', ' include "fri_atlas.inc"\n if * > $f600\n  err\n endif\n align 256\nLabelL0:')
put('liberation.inc',' align 256\nLibSkyColor:', ' include "fri_helpers.inc"\n if * > $fa00\n  err\n endif\n align 256\nLibSkyColor:')
put('main.asm','PrepEnd:\n org $2f93','PrepEnd:\n org $2d41\n rorg $fd41\n include "fri_kernel.inc"\n if * > $ff93\n  err\n endif\n org $2f93')
