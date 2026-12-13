from pathlib import Path
import subprocess as sp,re,json,os,hashlib,collections,sys,time
R=Path(__file__).resolve().parent;K=Path(os.environ['ATARI_KIT']);O=Path(os.environ.get('OUT11','/tmp/mel11/out'));O.mkdir(exist_ok=True,parents=True)
M=json.loads((R/'locked_maps.json').read_text());W=json.loads((R.parent/'oracle/results/witnesses.json').read_text());B=json.loads((R.parent/'oracle/results/boundary_results.json').read_text());L={(e['room'],tuple(e['state']),e['command']):e for e in B['late']};cases=[e for e in W['fatal'] if ((e['room'],tuple(e['state']),e['direction']) in L) != (os.getenv('REMAINING_FATAL')=='1')];assert len(cases)==(697 if os.getenv('REMAINING_FATAL')=='1' else 367)
keys=dict(E='RIGHT',S='DOWN',W='LEFT',N='UP'); active=dict(E=0x70,S=0xd0,W=0xb0,N=0xe0);guard=bytes([0xa5]*6)
assert hashlib.sha256((R/'r3.bin').read_bytes()).hexdigest()=='82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe'
def poke(d):return [f'POKE ${k:02x} ${v:02x}' for k,v in d.items()]
def run(cc,label,neg=False):
 home=O/('home_'+label);home.mkdir(exist_ok=True);p=O/(label+'.script');log=O/(label+'.log');cmd=['STEP FRAME']*4+['TRACE STRICT $00','ONTRACE TV']
 for e in cc:
  m=next(m for m in M if m['id']==e['room']);i=M.index(m);s=e['state'];f=e['contact_frame'];d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0xab:0,0xac:0,0xad:0,0xae:1,0xaf:0,0xb0:0,0x8a:0,0xb7:0,**{x:0xa5 for x in range(0xf6,0xfc)}};di=keys[e['direction']]
  cmd+=['STICK LEFT NO'+k for k in keys.values()]+poke(d)+['STEP FRAME']*2+['RAM',f'STICK LEFT {di}','STEP FRAME','RAM',f'STICK LEFT NO{di}']+['STEP FRAME']*(f-1)+['RAM','STEP FRAME','RAM','TV FRAME','CPU']
  # Full 36 frame death, sample endpoint; use all-frame VSYNC trace across it.
  cmd+=['STEP FRAME']*35+['RAM','STEP FRAME','RAM','TV FRAME','CPU']
 p.write_text('\n'.join(cmd+['QUIT'])+'\n');env={**os.environ,'HOME':str(home),'XDG_CONFIG_HOME':str(home/'config'),'XDG_DATA_HOME':str(home/'data'),'LD_LIBRARY_PATH':str(K/'lib')}
 with log.open('wb') as f: r=sp.run([str(K/'bin/gopher2600'),'DEBUG','-fpscap=false','-term','plain','-mapping','F6','-tv','NTSC',str(R/'r3.bin')],input=f'SCRIPT {p}\n'.encode(),stdout=f,stderr=sp.STDOUT,env=env,timeout=420)
 z=log.read_text(errors='replace');assert r.returncode==0; rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);assert len(rr)==len(cc)*6*8,(len(rr),len(cc),z[-2000:]); ram=[bytes.fromhex(' '.join(rr[j:j+8])) for j in range(0,len(rr),8)];ra=list(map(int,re.findall(r'total: (\d+)',z)));assert len(ra)==len(cc)*2
 ev=[int(y)+1 for f,y,x,v,n in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z) if n=='VSYNC' and int(v,16)==0];raster=collections.Counter(ev);assert ev and set(ev)=={262},raster
 out=[]
 for j,e in enumerate(cc):
  a,b,c,d,dd,f=ram[j*6:j*6+6];m=next(m for m in M if m['id']==e['room']);i=M.index(m);s=e['state'];n=e['contact_frame'];expected=n+1 if neg else n
  checks={'initial':list(a[:3])==s and a[4]==i and a[5]==i and a[0x26]==0 and a[8]==0 and a[0x31]==1,'accepted_input':b[0x24]==active[e['direction']] and b[8]==1 and b[0x2c]==expected and b[1:3]==bytes(s[1:]),'precontact':c[0x2c]==1 and c[0x2b]==0 and c[0x24]==240,'fatal':d[0x2b]==36 and d[0x2c]==0 and d[7]==0 and d[1:3]==bytes(s[1:]),'death_end':dd[0x2b]==1,'reload':f[0x2b]==0 and list(f[:3])==[m['owl'],m['hunter'],m['heading']] and f[0x31]==0,'guard':all(t[0x76:0x7c]==guard for t in (a,b,c,d,dd,f)),'endpoints':ra[j*2:j*2+2]==[262,262]}
  out.append({'room':e['room'],'state':s,'direction':e['direction'],'contact':n,'half_open':e['half_open_frame'],'checks':checks,'pass':all(checks.values()),'samples':[list(t[:3])+[t[8],t[9],t[0x24],t[0x2b],t[0x2c]] for t in (a,b,c,d,dd,f)]})
 result={'rom_sha256':hashlib.sha256((R/'r3.bin').read_bytes()).hexdigest(),'label':label,'raster_samples':dict(raster),'cases':out};(O/(label+'.json')).write_text(json.dumps(result,indent=2));print(label,len(out),sum(x['pass'] for x in out),dict(raster),flush=True);return result
if sys.argv[1]=='qualify':
 p=run([cases[0],cases[-1]],'boundary_positive'); assert all(x['pass'] for x in p['cases']),p
 n=run([cases[0]],'boundary_wrong_expected',True);assert not n['cases'][0]['pass'] and not n['cases'][0]['checks']['accepted_input'];print('ADAPTER_PASS',flush=True)
elif sys.argv[1]=='representative':
 allcases=W['fatal'];sel=[]
 for m in M:
  cc=[e for e in allcases if e['room']==m['id']];eq=[e for e in cc if (e['room'],tuple(e['state']),e['direction']) in L];neq=[e for e in cc if (e['room'],tuple(e['state']),e['direction']) not in L]
  for group in (eq,neq):
   if group:sel.append(max(group,key=lambda e:e['contact_frame']))
 for e in W['otherwise_win']:
  matches=[x for x in allcases if x['room']==e['room'] and x['state']==e['state'] and x['direction']==e['direction']]
  if matches and matches[0] not in sel:sel.append(matches[0])
 # Preserve per-room progress, include all 15 rooms and both boundary classes where available.
 for m in M:
  cc=[e for e in sel if e['room']==m['id']]
  if cc:run(cc,'representative_'+m['id'])
else:
 for mid in sys.argv[1:]:
  cc=[e for e in cases if e['room']==mid];
  if cc:run(cc,('fatal_remaining_' if os.getenv('REMAINING_FATAL')=='1' else 'boundary_')+mid)
