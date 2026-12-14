from pathlib import Path
import subprocess as sp,sys,os,re,json,collections,hashlib
R=Path(__file__).parent.resolve();v=sys.argv[1];d=R/'title_trace'/v;d.mkdir(parents=True,exist_ok=True);h=d/'home';h.mkdir(exist_ok=True);r=R/v/'r3.bin';cmd=['STEP FRAME']*4+[f'TRACE STRICT ${x:02x}' for x in [0,0x15,0x16,0x17,0x18,0x19,0x1a]]+['ONTRACE TV']+['STEP FRAME']*180+['RAM','QUIT'];s=d/'test.script';s.write_text('\n'.join(cmd)+'\n');env={**os.environ,'HOME':str(h),'XDG_CONFIG_HOME':str(h/'config'),'XDG_DATA_HOME':str(h/'data'),'GOMAXPROCS':'1'};p=sp.run([str(R/'kit/kit/bin/gopher2600'),'DEBUG','-fpscap=false','-term','plain','-mapping','F6','-tv','NTSC',str(r)],input=f'SCRIPT {s}\n'.encode(),stdout=(d/'run.log').open('wb'),stderr=sp.STDOUT,env=env,timeout=240);z=(d/'run.log').read_text(errors='replace');ev=[(int(f),int(y),int(x),int(v,16),k) for f,y,x,v,k in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z)];a=collections.defaultdict(dict);sync=[]
for f,y,x,v,k in ev:
 if k.startswith('AUD'):a[f][k]=v
 if k=='VSYNC' and v==0:sync.append(y+1)
json.dump({'rom_sha256':hashlib.sha256(r.read_bytes()).hexdigest(),'exit':p.returncode,'raster':dict(collections.Counter(sync)),'frames':list(a.values())},open(d/'result.json','w'));print(v,p.returncode,len(a),collections.Counter(sync))
