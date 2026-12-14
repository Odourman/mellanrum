#!/usr/bin/env python3
"""Actual Gopher native idle room audio/phase trace. Directed initialization only; no gameplay claims."""
from pathlib import Path
import argparse,json,hashlib,subprocess as sp,os,re,collections,sys
p=argparse.ArgumentParser();p.add_argument('--rom-dir',type=Path,required=True);p.add_argument('--gopher',type=Path,required=True);p.add_argument('--design',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--mode',choices=['music','B','Bplus','M1','DYAD11'],required=True);p.add_argument('--room',type=int,required=True);p.add_argument('--frames',type=int,default=1600);a=p.parse_args();R=a.rom_dir.resolve();O=a.out.resolve();O.mkdir(exist_ok=True,parents=True);S=json.loads((a.design/'score.json').read_text());P=json.loads((a.design/'presence.json').read_text());m=json.loads((R/'locked_maps.json').read_text())[a.room];i=a.room;seq=S['rooms'][i]['seq'];pitch=S['pitch'];pitch['-']={'AUDC':0,'AUDF':0};N=a.frames;dyads=json.loads((a.design/'dyad_score.json').read_bytes());rom=R/'r3.bin';sha=hashlib.sha256(rom.read_bytes()).hexdigest();gsha=hashlib.sha256(a.gopher.read_bytes()).hexdigest();assert gsha=='9ed97d256504cf0c0052444f8f37e49ffd357ff90532b03d90d98c56a4547da5'
# Independent model based on immutable JSON, not assembly codebooks.
def phase(f):
 if a.mode=='music':return 0
 t=f//8-P['onset_ticks'][i];d=P['durations_ticks'][i]
 if d==0 or t<0 or (d is not None and t>=d):return 0
 if t<4 or d is not None and t>=d-4:return 1
 return P['waves'][i//5][(t+P['offsets'][i])%32]
def expected(f):
 j=f//25%64;ph=phase(f+1);n0,n1=seq[0][j],seq[1][j];v0=3 if j%8<2 else 2;v1=(1 if a.mode=='M1' else (2 if i<10 else 1)) if n1!='-' else 0;v0=v0 if n0!='-' else 0;v0=max(1,v0-1) if ph==3 else v0
 c0,f0=pitch[n0]['AUDC'],pitch[n0]['AUDF'];c1,f1=pitch[n1]['AUDC'],pitch[n1]['AUDF'];owner='melody' if v1 else 'rest'
 if a.mode=='DYAD11':
  c0,f0,v0,c1,f1,v1,release=dyads[i]['steps'][j];owner='melody' if v1 else 'rest'
 if ph:
  k=((f+1)//8-P['onset_ticks'][i]+P['offsets'][i])%8;nf,nv,nd=P['noise_profiles']['andning'][k]
  if ph==1 and k not in (0,1,4,6) or (f+1)%8>=nd:nv=0
  if nv and ph==3 and k==3 and (f+1)%8<3:nv=2
  rel=(j>0 and seq[1][j-1]==n1 and seq[1][(j+1)%64]!=n1 and f%25>=21 and ph>=2)
  if a.mode=='DYAD11':rel=bool(release and f%25>=21 and ph>=2)
  if nv and (not v1 or (a.mode in ('Bplus','M1','DYAD11') and rel)):c1,f1,v1=8,nf,nv;owner='noise'
 return [c0,f0,v0,c1,f1,v1],ph,owner
# RAM state exactly documented; physical direction neutral. Initial native title frame followed by directed PLAY setup.
base={x:0 for x in range(0x80,0xbd)};base.update({0x80:m['owl'],0x81:m['hunter'],0x82:m['heading'],0x83:m['stone'],0x84:i,0x85:i,0x8b:240,0x93:i*6,0x94:P['background_registers'][i//5][0],0x97:m['owl'],0x98:m['hunter'],0x99:m['heading'],0xae:1,0xb1:1,0xb8:0,0xb9:0,0xba:50,**{x:0xa5 for x in range(0xf6,0xfc)}})
cmd=['STEP FRAME']*4+['STICK LEFT NO'+x for x in ('UP','DOWN','LEFT','RIGHT')]+[f'POKE ${k:02x} ${v:02x}' for k,v in base.items()]+['RAM']+[f'TRACE STRICT ${x:02x}' for x in [0,9,0x15,0x16,0x17,0x18,0x19,0x1a]]+['ONTRACE TV']+['STEP FRAME']*N+['RAM','CPU','QUIT'];script=O/'test.script';script.write_text('\n'.join(cmd)+'\n');home=O/'home';home.mkdir(exist_ok=True);env={**os.environ,'HOME':str(home),'XDG_CONFIG_HOME':str(home/'config'),'XDG_DATA_HOME':str(home/'data'),'GOMAXPROCS':'1'}
with (O/'run.log').open('wb') as f:r=sp.run([str(a.gopher.resolve()),'DEBUG','-fpscap=false','-term','plain','-mapping','F6','-tv','NTSC',str(rom)],input=f'SCRIPT {script}\n'.encode(),stdout=f,stderr=sp.STDOUT,env=env,timeout=300)
z=(O/'run.log').read_text(errors='replace');ev=[(int(f),int(y),int(x),int(v,16),k) for f,y,x,v,k in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z)];sync=[y+1 for f,y,x,v,k in ev if k=='VSYNC' and v==0];au=collections.defaultdict(dict);bg=collections.defaultdict(list)
for f,y,x,v,k in ev:
 if k.startswith('AUD'):au[f][k]=v
 if k=='COLUBK':bg[f].append(v)
keys=['AUDC0','AUDF0','AUDV0','AUDC1','AUDF1','AUDV1'];rows=[];fails=[];bgfail=[];counts=collections.Counter();phasecounts=collections.Counter();s0=min(au) if au else 0
for n,(f,v) in enumerate(sorted(au.items())):
 e,ph,owner=expected(n);actual=[v.get(k,-1) for k in keys];b=bg.get(f,[]);expectbg=P['background_registers'][i//5][phase(n)];diff=actual!=e;bd=(n>0 and (not b or expectbg not in b));counts['noise' if actual[3]==8 and actual[5]>0 else 'melody' if actual[5]>0 else 'rest']+=1;phasecounts[ph]+=1
 if diff:fails.append({'frame':n,'native_frame':f,'expected':e,'actual':actual,'phase':ph,'owner':owner})
 if bd:bgfail.append({'frame':n,'native_frame':f,'expected':expectbg,'actual':b,'phase':ph})
 rows.append({'frame':n,'native_frame':f,'actual':actual,'expected':e,'phase':ph,'owner':owner,'bg':b,'expected_bg':expectbg})
rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);ram=[bytes.fromhex(' '.join(rr[j:j+8])) for j in range(0,len(rr),8)];checks={'exit':r.returncode==0,'audio_frames':len(rows)==N,'all_registers':not fails,'raster':len(sync)==N and set(sync)=={262},'background':not bgfail,'guard':len(ram)==2 and all(b[0x76:0x7c]==b'\xa5'*6 for b in ram),'no_move':len(ram)==2 and all(list(b[:3])==[m['owl'],m['hunter'],m['heading']] and b[7]==0 and b[8]==0 for b in ram),'continuous_bass':all(x['actual'][2]==1 if a.mode=='DYAD11' else x['actual'][2]>0 for x in rows)}
res={'rom_sha256':sha,'gopher_sha256':gsha,'room':m['id'],'mode':a.mode,'frames_requested':N,'checks':checks,'pass':all(checks.values()),'actual_counts':dict(counts),'phase_counts':dict(phasecounts),'raster':dict(collections.Counter(sync)),'mismatches':fails,'background_mismatches':bgfail,'rows':rows,'ram':[b.hex() for b in ram]};(O/'results.json').write_text(json.dumps(res,indent=2));print(m['id'],a.mode,checks,dict(counts),'first failures',fails[:2],bgfail[:2],flush=True);sys.exit(0 if res['pass'] else 1)
