from pathlib import Path
import sys
inp=Path(sys.argv[1]);outp=Path(sys.argv[2]);m=[int(x,16) for x in inp.read_text().splitlines()];out=['VERSION','CARTRIDGE HASH','CARTRIDGE MAPPER','PERIPHERAL LEFT STICK','PANEL SET P0AM'];out+=['TRACE STRICT '+x for x in ['0x0015','0x0017','0x0019','0x0016','0x0018','0x001a','0xfff6','0xfff7','0xfff8','0xfff9','0x0296']];out+=['ONTRACE CPU,TV'];old=0
for v in m:
 if v!=old:
  for b,x in [(4,'UP'),(5,'DOWN'),(6,'LEFT'),(7,'RIGHT'),(0,'FIRE')]:
   if (old^v)&1<<b:out+=['STICK LEFT '+('' if v>>b&1 else 'NO')+x]
  old=v
 out+=['STEP FRAME','TV FRAME','PEEK 0x00b8 0x00b9 0x00bc 0x00bd 0x00be 0x00c3 0x00c6 0x00d8 0x00d9 0x00dc 0x00f6 0x00f7']
out+=['QUIT'];outp.write_text('\n'.join(out)+'\n')
