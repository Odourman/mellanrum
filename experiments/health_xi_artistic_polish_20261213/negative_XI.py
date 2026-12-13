import json,sys,os,re,subprocess as sp,collections,hashlib
from pathlib import Path
R=Path('/mnt/data/health_xi/delivery/variants');O=Path('/mnt/data/health_xi/delivery/negative');O.mkdir(exist_ok=True);K=Path('/mnt/data/health_xi/kit/kit');B=R/'polish';M=json.loads((B/'locked_maps.json').read_text());W=json.loads((R/'oracle/results/witnesses.json').read_text());oracle=json.loads((R/'oracle/results/oracle_states.json').read_text());D=json.loads((R/'oracle/inputs/FINAL_CAMPAIGN_DESIGN.json').read_text());keys=dict(E='RIGHT',S='DOWN',W='LEFT',N='UP');rom=B/'r3.bin';out=[]
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe'
for i,m in enumerate(M):
 mid=m['id'];states={tuple(x['state']):x for x in oracle[mid]};s0=[m['owl'],m['hunter'],m['heading']];s=s0;w=min((e for e in W['fatal'] if e['room']==mid),key=lambda e:(len(e['prefix']),e['contact_frame']));d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0xab:0,0xac:0,0xad:0,0xae:0,0xaf:0,0xb0:0,0x8a:0,0xb7:0,**{x:0xa5 for x in range(0xf6,0xfc)}};cmd=['STEP FRAME']*4+[f'POKE ${k:02x} ${v:02x}' for k,v in d.items()]+['STEP FRAME']*2+['RAM','TV','TRACE STRICT $00','ONTRACE TV'];expected=[('start',s)]
 blocked=next((x for x in states[tuple(s)]['edges'] if x['kind']=='blocked'),None)
 if blocked:
  di=keys[blocked['direction']];cmd += [f'STICK LEFT {di}']+['STEP FRAME']*8+[f'STICK LEFT NO{di}','STEP FRAME','RAM','TV'];expected.append(('blocked',s))
 ev=D['rooms'][i]['intrusion'];count=0;latched=False
 for c in w['prefix']:
  e=states[tuple(s)]['edges']['ESWN'.index(c)];assert e['kind']=='safe' and not e['win'];s=e['to'];expected.append(('prefix',s));n=e['safe_settle_frames'];di=keys[c];count+=1
  if ev and not latched and ((ev['trigger']=='settled_count' and count>=ev['threshold']) or (ev['trigger']=='prewin_deflection' and e['deflection'])):
   latched=True
   if ev['blocking']:n+=ev['frames']+2
  cmd += [f'STICK LEFT {di}','STEP FRAME',f'STICK LEFT NO{di}']+['STEP FRAME']*n+['RAM','TV']
 assert s==w['state'];n=w['contact_frame'];di=keys[w['direction']];cmd += [f'STICK LEFT {di}','STEP FRAME',f'STICK LEFT NO{di}']+['STEP FRAME']*n+['RAM','TV']+['STEP FRAME']*37+['RAM','TV'];first=W['initial'][i]['optimal'][0];e=states[tuple(s0)]['edges']['ESWN'.index(first)];di=keys[first];cmd += [f'STICK LEFT {di}','STEP FRAME',f'STICK LEFT NO{di}','RAM','TV']
 label='negative11_'+mid;home=O/('home_'+label);home.mkdir(exist_ok=True);p=O/(label+'.script');log=O/(label+'.log');p.write_text('\n'.join(cmd+['QUIT'])+'\n');env={**os.environ,'HOME':str(home),'XDG_CONFIG_HOME':str(home/'config'),'XDG_DATA_HOME':str(home/'data'),'LD_LIBRARY_PATH':str(K/'lib')}
 with log.open('wb') as f:r=sp.run([str(K/'bin/gopher2600'),'DEBUG','-fpscap=false','-term','plain','-mapping','F6','-tv','NTSC',str(rom)],input=f'SCRIPT {p}\n'.encode(),stdout=f,stderr=sp.STDOUT,env=env,timeout=120)
 z=log.read_text(errors='replace');rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);ram=[bytes.fromhex(' '.join(rr[j:j+8])) for j in range(0,len(rr),8)];sync=[int(y)+1 for f,y,x,v,name in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z) if name=='VSYNC' and int(v,16)==0];checks={'exit':r.returncode==0,'prefix':[list(a[:3]) for a in ram[:len(expected)]]==[s for k,s in expected],'contact':ram[-3][0x2b]==36,'reload':list(ram[-2][:3])==s0 and ram[-2][0x2b]==0,'recover_accept':ram[-1][8]==1 and ram[-1][0x2c]==0 and ram[-1][0]==e['to'][0],'guard':all(a[0x76:0x7c]==bytes([0xa5]*6) for a in ram),'raster':bool(sync) and set(sync)=={262}}
 rec={'room':mid,'prefix':w['prefix'],'fatal_direction':w['direction'],'contact':n,'blocked':blocked['direction'] if blocked else None,'first_recovery_move':first,'expected_prefix':expected,'raster_samples':len(sync),'raster_counts':dict(collections.Counter(sync)),'checks':checks,'ram_samples':[a.hex() for a in ram]};(O/(label+'.json')).write_text(json.dumps(rec,indent=2));print(mid,checks,'prefix',w['prefix'],'samples',len(sync),flush=True);out.append(rec)
(O/'negative11_summary.json').write_text(json.dumps([{k:v for k,v in r.items() if k!='ram_samples'} for r in out],indent=2))
