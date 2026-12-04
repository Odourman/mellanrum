import sys,json
from pathlib import Path
inp=Path(sys.argv[1]);outp=Path(sys.argv[2]);parent=inp.parent;checks=json.load(open(parent/'checks.json'));shots=json.load(open(parent/'snapshots.json')) if (parent/'snapshots.json').exists() else []
m=[int(x,16) for x in inp.read_text().splitlines()];out=['VERSION','CARTRIDGE HASH','CARTRIDGE MAPPER','PERIPHERAL LEFT STICK','PANEL SET P0AM','BREAK SP 0xf6','BREAK SP 0xf5','ONHALT CPU,TV'];old=0
check={c['frame']+1 for c in checks};shot={c['frame']+1:c['label'] for c in shots}
for i in range(len(m)):
 v=m[i]
 if i and v==old and i not in check and i not in shot and i!=1:continue
 if i:
  out+=['BREAK FR '+str(i),'RUN','BREAK DROP FR '+str(i)]
  if i==1:out+=['WATCH WRITE 0x00f6','WATCH WRITE 0x00f7']
  if i in check:out+=['PEEK 0x00b8 0x00b9 0x00bc 0x00bd 0x00be 0x00c3 0x00c6 0x00d8 0x00d9 0x00dc 0x00f6 0x00f7']
  if i in shot:out+=['SCREENSHOT '+shot[i]+'.png']
 for b,x in [(4,'UP'),(5,'DOWN'),(6,'LEFT'),(7,'RIGHT'),(0,'FIRE')]:
  if (old^v)&1<<b:out+=['STICK LEFT '+('' if v>>b&1 else 'NO')+x]
 for b,x in [(2,'SELECT'),(3,'RESET')]:
  if (old^v)&1<<b:out+=['PANEL '+('HOLD' if v>>b&1 else 'RELEASE')+' '+x]
 old=v
out+=['BREAK FR '+str(len(m)),'RUN','PEEK 0x00b8 0x00b9 0x00f6 0x00f7','QUIT'];outp.write_text('\n'.join(out)+'\n')
