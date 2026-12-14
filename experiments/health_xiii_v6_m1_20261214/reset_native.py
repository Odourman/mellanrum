import sys
from pathlib import Path
R0=Path(__file__).resolve().parent;v=sys.argv[1];sys.argv=[sys.argv[0],'--rom-dir',str(R0/v),'--oracle',str(R0/'reference/ci'),'--gopher',str(R0/'kit/kit/bin/gopher2600'),'--out',str(R0/'reset_native'/v),'--timeout','120']
exec(compile((R0/'qualify.py').read_text().split('\nsuites=[]')[0],str(R0/'qualify.py'),'exec'))
cmd=step(4)+traces((0,0x15,0x16,0x17,0x18,0x19,0x1a));cases=[]
for room in ['06','10B','14B']:
 i=midx[room];m=M[i];s=[m['owl'],m['hunter'],m['heading']]
 for t in (1,6):
  d=pose(i,s,3);d.update({0xad:t,0xb1:1,0x8e:8,0xb9:17});cmd+=release()+['PANEL RELEASE RESET']+sample(d)+step(1)+['RAM','PANEL HOLD RESET']+step(1)+['RAM','TV FRAME','PANEL RELEASE RESET']+step(2)+['RAM','TV FRAME'];cases.append([room,t])
r=run(cmd,'reset');out=[]
for i,c in enumerate(cases):
 aa,b,d=r['ram'][i*3:i*3+3];checks={'title':b[0x26]==d[0x26]==1,'map_slot':b[4:6]==d[4:6]==b'\0\0','old_lock_clear':b[0x2d]==d[0x2d]==0,'guard':all(t[0x76:0x7c]==guard for t in (aa,b,d)),'raster':r['ra'][2*i:2*i+2]==[262,262]};out.append({'case':c,'ram':[t.hex() for t in (aa,b,d)],'checks':checks,'pass':all(checks.values())})
save('results',{'pass':r['exit']==0 and len(out)==len(cases) and all(t['pass'] for t in out),'cases':out})
