"""SOURCE_ONLY placement of exact donor visible FRI kernel; unlinked/no runnable ROM."""
import re,sys
from pathlib import Path
src=Path(sys.argv[1]).read_text()
o=Path(sys.argv[2]);o.mkdir(parents=True,exist_ok=True)
def seg(a,b):
 return src[src.index(a):src.index(b,src.index(a))]
header=src[src.index('AUDC0='):src.index('        SEG score')]
shadow=seg('ShadowCrownOr:','NumberEntry:')
helpers=seg('NumberEntry:','FRIDispatch:')
kernel=seg('RenderPlay:','OverscanWork:')
atlas=seg('BlankSprite:','        ORG $FEF0')
atlas='\n'.join(l for l in atlas.splitlines() if not re.match(r'^\s*ORG\s+',l))+'\n'
def nest(name,pc,cap,code):
 return f'\n        ORG ${pc:04X}\n{name}Start:\n{code}\n{name}End:\n if * > ${cap:04X}\n err\n endif\n'
f='        processor 6502\n'+header
f+=nest('PlanShadow',0xF381,0xF400,shadow)
f+=nest('PlanAtlas',0xF54A,0xF600,atlas)
f+=nest('PlanHelpers',0xF951,0xFA00,helpers)
f+=nest('PlanKernel',0xFD41,0xFF93,kernel)
(o/'place.asm').write_text(f)
