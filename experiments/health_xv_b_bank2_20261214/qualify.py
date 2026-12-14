#!/usr/bin/env python3
"""POLISH frozen SHA native Gopher qualification. Sharded adapter derived from HEALTH XI's qualified boundary12.py, native_shield_uncover.py and negative_XI.py. No ROM writes; directed POKE only in labelled tests. Native STEP FRAME and TRACE VSYNC; outputs raw scripts/logs and exact case keys."""
import argparse,collections,hashlib,json,os,re,subprocess as sp,time
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--rom-dir',type=Path,required=True);ap.add_argument('--oracle',type=Path,required=True);ap.add_argument('--gopher',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--shard',type=int,default=0);ap.add_argument('--shards',type=int,default=32);ap.add_argument('--suite',choices=['all','control','fatal','shield','negative','idle','coda','peak','audio'],default='all');ap.add_argument('--timeout',type=int,default=900);a=ap.parse_args();R=a.rom_dir.resolve();O=a.out.resolve();O.mkdir(exist_ok=True,parents=True);rom=R/'r3.bin';SHA=hashlib.sha256(rom.read_bytes()).hexdigest();assert SHA in ('74a2f4a2cfee616debcfbe57ecb72aea5944d0a249cf9c3e26c0d89885de7390','b54536ce58c003c5055668235fa5c5d29e790262d2e666caf9943447cc79f44e','04ada113c96278ce1d67f8aa111e13d356767e44d748bdd2e7a0f945e0d0b9aa','0428693c5c5aa199aa68bcd4fddc9f7b094b6926dcc4e722a02c2019cb4be1d3','9b28cbf5350d80948ce817fb53af6f8fa722fafe77fe1de0527e962133c556ea','bac2ea7cf901d0ca9f671b2398af5a3915f1f1be2c33bb18527b3131cac65ca3','ce479327ae6db7c10815843fb4b80c87330ceeef21393a9fde93012577a5daee','c479fefdcc216ceb78fb63f8f9e2bb6885591dc0dcff8d9b98c6d075b7a24fae','8be4546b982563cd23b927bbd0931cbdd47a28dd0b3ce253677e4790cf181c43','6e21a24af1d6e9161739d54c20e10a1bcc6abaddf94a071982291a071fce3b33','d96a2164f1890ab9741f453783e8f63cd3a8762a528699d58d6c5d325a0ade5a','eabfb5c061eb4c5bd582b8a3e5d774a95bea999780ad6b82fbb3510991a80d7b','6dd597b38b6b54e4b5577506e384327e5d3f254788407bd4367a266fd2d2b77c','dcad231dd38d2af13eace9d9f4b7dfe76471d07151bf4766e14e990bed54da54') and rom.stat().st_size==16384;assert hashlib.sha256(a.gopher.read_bytes()).hexdigest()=='9ed97d256504cf0c0052444f8f37e49ffd357ff90532b03d90d98c56a4547da5'
M=json.loads((R/'locked_maps.json').read_text());W=json.loads((a.oracle/'results/witnesses.json').read_text());Q=json.loads((a.oracle/'results/oracle_states.json').read_text());B=json.loads((a.oracle/'results/boundary_results.json').read_text());D=json.loads((a.oracle/'inputs/FINAL_CAMPAIGN_DESIGN.json').read_text());S={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(R/'r3.sym').read_text(),re.M)};keys=dict(E='RIGHT',S='DOWN',W='LEFT',N='UP');active=dict(E=0x70,S=0xd0,W=0xb0,N=0xe0);guard=bytes([0xa5]*6);midx={m['id']:i for i,m in enumerate(M)};L={(e['room'],tuple(e['state']),e['command']) for e in B['late']};assert len(W['fatal'])==1064 and len(L)==367
prior=json.loads((Path(__file__).parent/'prior_coverage.json').read_text());prior_keys={(e['room'],tuple(e['state']),e['direction']) for e in prior['fatals']};assert len(prior_keys)==28

def kf(e):return e['room'],tuple(e['state']),e['direction']
def sample(d):return [f'POKE ${k:02x} ${v:02x}' for k,v in d.items()]
def pose(i,s,latch=1):
 m=M[i];return {0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0xab:0,0xac:0,0xad:0,0xae:latch,0xaf:0,0xb0:0,0x8a:0,0xb7:0,0xb9:0,0x91:0,**{x:0xa5 for x in range(0xf6,0xfc)}}
def release():return ['STICK LEFT NO'+x for x in [*keys.values(),'FIRE']]
def step(n):return ['STEP FRAME']*n
def traces(addresses=(0,)):return [f'TRACE STRICT ${x:02x}' for x in addresses]+['ONTRACE TV']
def run(cmd,name):
 p=O/(name+'.script');log=O/(name+'.log');home=O/('home_'+name);home.mkdir(exist_ok=True);p.write_text('\n'.join(cmd+['QUIT'])+'\n');env={**os.environ,'HOME':str(home),'XDG_CONFIG_HOME':str(home/'config'),'XDG_DATA_HOME':str(home/'data')};args=[str(a.gopher.resolve()),'DEBUG','-fpscap=false','-term','plain','-mapping','F6','-tv','NTSC',str(rom)];start=time.monotonic();timedout=False
 with log.open('wb') as f:
  try:r=sp.run(args,input=f'SCRIPT {p}\n'.encode(),stdout=f,stderr=sp.STDOUT,env=env,timeout=a.timeout);code=r.returncode
  except sp.TimeoutExpired:code=None;timedout=True
 z=log.read_text(errors='replace');rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);assert len(rr)%8==0,(name,'incomplete RAM dump');ram=[bytes.fromhex(' '.join(rr[j:j+8])) for j in range(0,len(rr),8)];ra=list(map(int,re.findall(r'total: (\d+)',z)));ev=[(int(f),int(y),int(x),int(v,16),n) for f,y,x,v,n in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z)];sync=[y+1 for f,y,x,v,n in ev if n=='VSYNC' and v==0];return {'name':name,'exit':code,'timeout':timedout,'wall_s':round(time.monotonic()-start,3),'ram':ram,'ra':ra,'ev':ev,'sync':sync,'raw':z}
def save(name,d):
 d={'rom_sha256':SHA,'gopher_sha256':hashlib.sha256(a.gopher.read_bytes()).hexdigest(),**d};(O/(name+'.json')).write_text(json.dumps(d,indent=2));print(name, d.get('pass'), d.get('checks'),flush=True);return d

def fatal(cc,name,neg=False):
 cmd=step(4)+traces()
 for e in cc:
  i=midx[e['room']];s=e['state'];n=e['contact_frame'];di=keys[e['direction']];cmd+=release()+sample(pose(i,s))+step(2)+['RAM','STICK LEFT '+di,'STEP FRAME','RAM','STICK LEFT NO'+di]+step(n-1)+['RAM','STEP FRAME','RAM','TV FRAME','CPU']+step(35)+['RAM','STEP FRAME','RAM','TV FRAME','CPU']
 r=run(cmd,name);ram,ra,sync=r['ram'],r['ra'],r['sync'];out=[]
 for j,e in enumerate(cc):
  if len(ram)<(j+1)*6 or len(ra)<(j+1)*2:break
  i=midx[e['room']];m=M[i];s=e['state'];n=e['contact_frame'];expected=n+1 if neg else n;aa,b,c,d,dd,f=ram[j*6:j*6+6]
  checks={'initial':list(aa[:3])==s and aa[4]==i and aa[5]==i and aa[0x26]==0 and aa[8]==0 and aa[0x31]==1,'accepted_input':b[0x24]==active[e['direction']] and b[8]==1 and b[0x2c]==expected and b[1:3]==bytes(s[1:]),'precontact':c[0x2c]==1 and c[0x2b]==0 and c[0x24]==240,'fatal':d[0x2b]==36 and d[0x2c]==0 and d[7]==0 and d[1:3]==bytes(s[1:]),'death_end':dd[0x2b]==1,'reload':f[0x2b]==0 and list(f[:3])==[m['owl'],m['hunter'],m['heading']] and f[0x31]==0,'guard':all(t[0x76:0x7c]==guard for t in (aa,b,c,d,dd,f)),'endpoints':ra[j*2:j*2+2]==[262,262]}
  out.append({'room':e['room'],'state':s,'direction':e['direction'],'contact':n,'half_open':e['half_open_frame'],'equality':kf(e) in L,'checks':checks,'pass':all(checks.values()),'samples':[t.hex() for t in (aa,b,c,d,dd,f)]})
 checks={'complete':len(out)==len(cc) and len(ram)==6*len(cc) and r['exit']==0,'raster':bool(sync) and set(sync)=={262},'cases':all(e['pass'] for e in out)};return save(name,{'pass':all(checks.values()),'checks':checks,'requested':len(cc),'cases':out,'raster_samples':dict(collections.Counter(sync)),'wall_s':r['wall_s'],'timeout':r['timeout']})

def shield(cc,name):
 cmd=step(4)+traces()
 for i,s,e in cc:
  di=keys[e['direction']];cmd+=release()+sample(pose(i,s))+step(2)+['RAM','STICK LEFT '+di,'STEP FRAME','RAM','STICK LEFT NO'+di]+step(e['safe_settle_frames'] or 1)+['RAM','TV FRAME','CPU','RIOT TIMER']
 r=run(cmd,name);ram,ra,sync=r['ram'],r['ra'],r['sync'];out=[]
 for j,(i,s,e) in enumerate(cc):
  if len(ram)<(j+1)*3 or len(ra)<=j:break
  aa,b,c=ram[j*3:j*3+3];expect=e['to'] if e['kind']=='safe' else s;checks={'start':list(aa[:3])==s,'result':list(c[:3])==expect and list(c[23:26])==expect and c[8]==0,'win':bool(c[7])==bool(e['win']),'no_death':c[0x2b]==0,'guard':all(t[0x76:0x7c]==guard for t in (aa,b,c)),'raster':ra[j]==262};out.append({'room':M[i]['id'],'state':s,'direction':e['direction'],'shield':bool(e.get('shield')),'uncover':bool(e.get('uncover')),'kind':e['kind'],'expected':expect,'actual':list(c[:3]),'checks':checks,'pass':all(checks.values()),'samples':[t.hex() for t in (aa,b,c)]})
 checks={'complete':len(out)==len(cc) and len(ram)==3*len(cc) and r['exit']==0,'raster':bool(sync) and set(sync)=={262},'cases':all(e['pass'] for e in out)};return save(name,{'pass':all(checks.values()),'checks':checks,'requested':len(cc),'cases':out,'raster_samples':dict(collections.Counter(sync)),'wall_s':r['wall_s'],'timeout':r['timeout']})

def negative(i):
 m=M[i];mid=m['id'];states={tuple(x['state']):x for x in Q[mid]};s0=[m['owl'],m['hunter'],m['heading']];s=s0;w=min((e for e in W['fatal'] if e['room']==mid),key=lambda e:(len(e['prefix']),e['contact_frame']));cmd=step(4)+sample(pose(i,s,0))+step(2)+['RAM','TV']+traces();expected=[('start',s)]
 blocked=next((x for x in states[tuple(s)]['edges'] if x['kind']=='blocked'),None)
 if blocked:
  di=keys[blocked['direction']];cmd+=['STICK LEFT '+di]+step(8)+['STICK LEFT NO'+di,'STEP FRAME','RAM','TV'];expected.append(('blocked',s))
 ev=D['rooms'][i]['intrusion'];count=0;latched=False
 for c in w['prefix']:
  e=states[tuple(s)]['edges']['ESWN'.index(c)];assert e['kind']=='safe' and not e['win'];s=e['to'];expected.append(('prefix',s));n=e['safe_settle_frames'];di=keys[c];count+=1
  if ev and not latched and ((ev['trigger']=='settled_count' and count>=ev['threshold']) or (ev['trigger']=='prewin_deflection' and e['deflection'])):
   latched=True
   if ev['blocking']:n+=ev['frames']+2
  cmd+=['STICK LEFT '+di,'STEP FRAME','STICK LEFT NO'+di]+step(n)+['RAM','TV']
 assert s==w['state'];n=w['contact_frame'];di=keys[w['direction']];cmd+=['STICK LEFT '+di,'STEP FRAME','STICK LEFT NO'+di]+step(n)+['RAM','TV']+step(37)+['RAM','TV'];first=W['initial'][i]['optimal'][0];e=states[tuple(s0)]['edges']['ESWN'.index(first)];di=keys[first];cmd+=['STICK LEFT '+di,'STEP FRAME','STICK LEFT NO'+di,'RAM','TV'];name='negative_'+mid;r=run(cmd,name);ram=r['ram'];sync=r['sync'];complete=len(ram)==len(expected)+3 and r['exit']==0;checks={'complete':complete,'prefix':complete and [list(t[:3]) for t in ram[:len(expected)]]==[s for k,s in expected],'contact':complete and ram[-3][0x2b]==36,'reload':complete and list(ram[-2][:3])==s0 and ram[-2][0x2b]==0,'recover_accept':complete and ram[-1][8]==1 and ram[-1][0x2c]==0 and ram[-1][0]==e['to'][0],'guard':complete and all(t[0x76:0x7c]==guard for t in ram),'raster':bool(sync) and set(sync)=={262}};return save(name,{'pass':all(checks.values()),'checks':checks,'room':mid,'prefix':w['prefix'],'fatal_direction':w['direction'],'contact':n,'blocked':blocked['direction'] if blocked else None,'first_recovery_move':first,'expected_prefix':expected,'raster_samples':dict(collections.Counter(sync)),'ram_samples':[t.hex() for t in ram],'wall_s':r['wall_s'],'timeout':r['timeout']})

def idle(i):
 m=M[i];mid=m['id'];s=[m['owl'],m['hunter'],m['heading']];name='idle_'+mid;cmd=step(4)+release()+sample(pose(i,s,0))+step(2)+['RAM']+traces()
 # Every frame: native RAM dump and CPU stack register. VSYNC collected on actual TIA writes.
 cmd+=['STEP FRAME','RAM','CPU']*1800;r=run(cmd,name);ram=r['ram'];sync=r['sync'];spvals=re.findall(r'SP=(?:0x|\$)?([\da-fA-F]{2})',r['raw']);complete=len(ram)==1801 and r['exit']==0;checks={'complete':complete,'exact_frames':len(sync)==1800,'raster':bool(sync) and set(sync)=={262},'no_auto_win_or_move':complete and all(list(t[:3])==s and t[4]==i and t[5]==i and t[7]==0 and t[8]==0 and t[0x26]==0 and t[0x2b]==0 for t in ram),'guard':complete and all(t[0x76:0x7c]==guard for t in ram),'stack_endpoint_count':len(spvals)==1800,'stack_endpoint':len(spvals)==1800 and min(int(x,16) for x in spvals)>=0xfb};return save(name,{'pass':all(checks.values()),'checks':checks,'room':mid,'pose':s,'raster_samples':dict(collections.Counter(sync)),'ram_frames':len(ram)-1,'stack_samples':len(spvals),'stack_min':min((int(x,16) for x in spvals),default=None),'wall_s':r['wall_s'],'timeout':r['timeout']})

def coda():
 i=14;m=M[i];mid=m['id'];states={tuple(x['state']):x for x in Q[mid]};s=W['initial'][i]['state'];path=W['initial'][i]['optimal'];
 for d in path[:-1]:s=states[tuple(s)]['edges']['ESWN'.index(d)]['to']
 e=states[tuple(s)]['edges']['ESWN'.index(path[-1])];assert e['win'];n=e['safe_settle_frames'];di=keys[e['direction']];cmd=step(4)+release()+sample(pose(i,s))+step(2)+['RAM']+traces((0,0xa6,0x15,0x16,0x17,0x18,0x19,0x1a))+['STICK LEFT '+di,'STEP FRAME','STICK LEFT NO'+di]+step(n)+['RAM','TV FRAME','CPU','TV']
 for n in (200,200,400,300,99,1):cmd+=step(n)+['RAM','CPU','TV FRAME']
 r=run(cmd,'coda');ram,sync=r['ram'],r['sync'];au=collections.defaultdict(dict)
 for f,y,x,v,k in r['ev']:
  if k.startswith('AUD'):au[f][k]=v
 start=next((f for f,y,x,v,k in r['ev'] if k=='title' and v==2),None);end=next((f for f,y,x,v,k in r['ev'] if k=='title' and v==1 and start is not None and f>start),None); assert start is not None and end-start==1200,(start,end);au={f:v for f,v in au.items() if start<=f<end};sync=[y+1 for f,y,x,v,k in r['ev'] if k=='VSYNC' and v==0 and start<=f<end]; vals=[(t[0x26],t[0x34]+256*t[0x35],t[7],list(t[:3]),t[0x76:0x7c].hex()) for t in ram];counts=[(k,len(v),v) for k,v in sorted(au.items())];complete=len(ram)==8 and r['exit']==0;checks={'complete':complete,'initial_legal':complete and list(ram[0][:3])==s,'win_settled':complete and list(ram[1][:3])==e['to'] and ram[1][8]==0 and ram[1][7]==1,'countdowns':complete and [v[1] for v in vals[1:]]==[1200,1000,800,400,100,1,0],'modes':complete and [v[0] for v in vals[1:]]==[2,2,2,2,2,2,1],'raster':len(sync)==1200 and set(sync)=={262},'guard':complete and all(v[-1]=='a5'*6 for v in vals),'audio_all_six':len(counts)==1200 and all(n==6 for _,n,v in counts),'last100_silence':len(counts)==1200 and all(v.get('AUDV0',-1)==0 and v.get('AUDV1',-1)==0 for k,_,v in counts[-100:])};return save('coda',{'pass':all(checks.values()),'checks':checks,'actual_terminal_predecessor':s,'direction':e['direction'],'settled_pose':e['to'],'ram_samples':vals,'raster_samples':dict(collections.Counter(sync)),'audio_frame_count':len(counts),'frame_registers':counts,'wall_s':r['wall_s'],'timeout':r['timeout']})

def peak(i):
 m=M[i];mid=m['id'];name='peak_'+mid;cmd=step(4)+traces();cases=[]
 for mode in ('safe','fatal'):
  es=[(r['state'],e) for r in Q[mid] for e in r['edges'] if (e['kind']=='safe' and not e['win'])] if mode=='safe' else [(r['state'],e) for r in Q[mid] for e in r['edges'] if e['kind'] in ('passage','landing')]
  if not es:continue
  s,e=max(es,key=lambda t:len(t[1]['path']));di=keys[e['direction']]
  for phase in range(8):
   d=pose(i,s,0);d[0x8e]=phase*2+2;cmd+=release()+sample(d)+step(2)+['STICK LEFT '+di]
   for point in ['launch','postlaunch']:
    for l in ['BlankWait','TopPrepWait','WaitTimer']:cmd += [f'BREAK PC ${S[l]:04x} & BANK 3','RUN','RIOT TIMER','CPU','RAM','CLEAR BREAKS']
    cmd+=['STEP FRAME','TV FRAME'];cases.append({'mode':mode,'state':s,'direction':e['direction'],'phase':phase,'point':point})
   cmd+=['STICK LEFT NO'+di]+step(80)
 r=run(cmd,name);z=r['raw'];ti=[(int(x,16),int(y,16),c=='true') for x,y,c in re.findall(r'INTIM=0x([\da-f]+) remn=0x([\da-f]+) intv=TIM64T TIMINT=(true|false)',z)];ram,ra,sync=r['ram'],r['ra'],r['sync'];checks={'exit':r['exit']==0,'timer_count':len(ti)==len(cases)*3,'no_underflow':bool(ti) and not any(t[2] for t in ti),'raster':len(ra)==len(cases) and set(ra)=={262},'continuous_raster':bool(sync) and set(sync)=={262},'guard':len(ram)==len(ti) and bool(ram) and all(t[0x76:0x7c]==guard for t in ram)};return save(name,{'pass':all(checks.values()),'checks':checks,'room':mid,'cases':cases,'timers':ti,'raster_samples':dict(collections.Counter(sync)),'minimum_ticks':{l:min((x*64+y for x,y,c in ti[j::3]),default=-1) for j,l in enumerate(['BlankWait','TopPrepWait','WaitTimer'])},'wall_s':r['wall_s'],'timeout':r['timeout']})

suites=[]
if a.suite=='control':
 case=next(e for e in W['fatal'] if kf(e) in L);p=fatal([case],'control_positive');n=fatal([case],'control_negative',True);assert p['pass'] and not n['pass'] and not n['cases'][0]['checks']['accepted_input'];save('control',{'pass':True,'checks':{'positive':p['pass'],'negative_rejected':not n['pass']}})
else:
 if a.suite in ('all','fatal'):
  cc=W['fatal'];assert len(cc)==1064;cc=cc[a.shard::a.shards];
  for j in range(0,len(cc),8):suites.append(fatal(cc[j:j+8],f'fatal_{a.shard:02}_{j//8:02}'))
 if a.suite in ('all','shield'):
  cc=[(i,r['state'],e) for i,m in enumerate(M) for r in Q[m['id']] for e in r['edges'] if e.get('shield') or e.get('uncover')];assert len(cc)==376,len(cc);cc=cc[a.shard::a.shards]
  for j in range(0,len(cc),8):suites.append(shield(cc[j:j+8],f'shield_{a.shard:02}_{j//8:02}'))
 if a.suite in ('all','negative'):
  for i in list(range(15))[a.shard::a.shards]:suites.append(negative(i))
 if a.suite in ('all','idle'):
  for i in list(range(15))[a.shard::a.shards]:suites.append(idle(i))
 if a.suite in ('all','peak'):
  for i in list(range(15))[a.shard::a.shards]:suites.append(peak(i))
 if a.suite in ('all','coda') and a.shard==0:suites.append(coda())
 save('shard_summary',{'pass':bool(suites) and all(t['pass'] for t in suites),'checks':{'complete_suites':len(suites),'passed_suites':sum(t['pass'] for t in suites)},'results':[{k:v for k,v in t.items() if k in ('pass','checks','room','label','requested','raster_samples','wall_s','timeout')} for t in suites]})
