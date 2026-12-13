import json,sys,os,re,subprocess as sp,collections,hashlib
from pathlib import Path
R=Path('/mnt/data/health_xi/delivery/variants');O=Path('/mnt/data/health_xi/delivery/events');O.mkdir(exist_ok=True);K=Path('/mnt/data/health_xi/kit/kit');B=R/'polish';M=json.loads((B/'locked_maps.json').read_text());W=json.loads((R/'oracle/results/witnesses.json').read_text());oracle=json.loads((R/'oracle/results/oracle_states.json').read_text());D=json.loads((R/'oracle/inputs/FINAL_CAMPAIGN_DESIGN.json').read_text());A=json.loads((B/'event_audio_expected.json').read_text());keys=dict(E='RIGHT',S='DOWN',W='LEFT',N='UP');rom=B/'r3.bin';out=[]
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe'
for w in W['events']:
 i=next(i for i,m in enumerate(M) if m['id']==w['room']);m=M[i];mid=m['id'];ev=D['rooms'][i]['intrusion'];H=ev['frames'];lock=ev['blocking'];states={tuple(x['state']):x for x in oracle[mid]};s=[m['owl'],m['hunter'],m['heading']];d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0xab:0,0xac:0,0xad:0,0xae:0,0xaf:0,0xb0:0,0x8a:0,0xb7:0,**{x:0xa5 for x in range(0xf6,0xfc)}}
 cmd=['STEP FRAME']*4+[f'POKE ${k:02x} ${v:02x}' for k,v in d.items()]+['STEP FRAME']*2+['RAM','TV']+['TRACE STRICT $%02x'%x for x in (0,0x15,0x16,0x17,0x18,0x19,0x1a)]+['ONTRACE TV'];expected=[s];nsteps=0
 for c in w['prefix']:
  e=states[tuple(s)]['edges']['ESWN'.index(c)];assert e['kind']=='safe' and not e['win'];s=e['to'];expected.append(s);n=e['safe_settle_frames'];di=keys[c];cmd += [f'STICK LEFT {di}','STEP FRAME',f'STICK LEFT NO{di}']+['STEP FRAME']*n+['RAM','TV'];nsteps+=n+1
 assert s==w['pose'];tail=0;direction=None
 if lock:
  e=next(x for x in states[tuple(s)]['edges'] if x['kind']=='safe');di=keys[e['direction']];cmd += [f'STICK LEFT {di}']+['STEP FRAME','RAM','TV']*3+[f'STICK LEFT NO{di}']+['STEP FRAME','RAM','TV']*(H-1)
 else:
  e=next(x for x in states[tuple(s)]['edges'] if x['kind']=='safe' and not x['win']);di=keys[e['direction']];direction=e['direction'];tail={5:12,7:14,9:16}[i];cmd+=['STEP FRAME','RAM','TV']*2+[f'STICK LEFT {di}','STEP FRAME','RAM','TV',f'STICK LEFT NO{di}']+['STEP FRAME','RAM','TV']*(tail+2)
 label='event11_'+mid;home=O/('home_'+label);home.mkdir(exist_ok=True);p=O/(label+'.script');log=O/(label+'.log');p.write_text('\n'.join(cmd+['QUIT'])+'\n');env={**os.environ,'HOME':str(home),'XDG_CONFIG_HOME':str(home/'config'),'XDG_DATA_HOME':str(home/'data'),'LD_LIBRARY_PATH':str(K/'lib')}
 with log.open('wb') as f:r=sp.run([str(K/'bin/gopher2600'),'DEBUG','-fpscap=false','-term','plain','-mapping','F6','-tv','NTSC',str(rom)],input=f'SCRIPT {p}\n'.encode(),stdout=f,stderr=sp.STDOUT,env=env,timeout=90)
 z=log.read_text(errors='replace');rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);ram=[bytes.fromhex(' '.join(rr[j:j+8])) for j in range(0,len(rr),8)];frames=[int(f) for f,y,x in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\s*\n(?!write)',z)];evs=[(int(f),int(y),int(x),int(v,16),name) for f,y,x,v,name in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z)];sync=[y+1 for f,y,x,v,name in evs if name=='VSYNC' and v==0];au=collections.defaultdict(dict)
 for f,y,x,v,name in evs:
  if name.startswith('AUD'):au[f][name]=v
 k=len(expected)-1;ar=ram[k:];timer=[a[0x2d] for a in ar];flags=[a[0x2e] for a in ar];busy=[a[8] for a in ar];checks={'exit':r.returncode==0,'prefix':[list(a[:3]) for a in ram[:k+1]]==expected,'event_onset':timer[0]==H and flags[0]==(3 if lock else 1),'raster':bool(sync) and set(sync)=={262},'guard':all(a[0x76:0x7c]==bytes([0xa5]*6) for a in ram)}
 if lock:checks.update(lock_holds=all(list(a[:3])==s for a in ar),timer_exact=timer==list(range(H,-1,-1))+[0,0],lock_cleared=flags[-1]==1)
 else:checks.update(tail_launch=timer[3]==tail and flags[3]==5 and busy[3]==1,tail_exact=timer[3:3+tail+1]==list(range(tail,-1,-1)),tail_cleared=flags[-1]==1)
 rec={'room':mid,'prefix':w['prefix'],'pose':s,'H':H,'T':tail,'tail_direction':direction,'timers':timer,'flags':flags,'busy':busy,'raster_samples':len(sync),'raster_counts':dict(collections.Counter(sync)),'checks':checks,'audio':dict(au),'ram_frames':frames,'ram_samples':[a.hex() for a in ram]};(O/(label+'.json')).write_text(json.dumps(rec,indent=2));print(mid,checks,'timer',timer[:5],timer[-5:],'audio',len(au),flush=True);out.append(rec)
(O/'event11_summary.json').write_text(json.dumps([{k:v for k,v in r.items() if k not in ('audio','ram_samples')} for r in out],indent=2))
