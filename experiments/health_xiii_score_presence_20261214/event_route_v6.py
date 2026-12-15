#!/usr/bin/env python3
'''Native actual directional prefix triggers and latch persistence after automatic fatal restart; win precedence. Start pose injection labelled.''' 
import sys
from pathlib import Path
R0=Path(__file__).resolve().parent;room=sys.argv[1];sys.argv=[sys.argv[0],'--rom-dir',str(R0/'Bplus_v6'),'--oracle',str(R0/'reference/ci'),'--gopher',str(R0/'kit/kit/bin/gopher2600'),'--out',str(R0/'event_routes'/room),'--timeout','240']
exec(compile((R0/'qualify.py').read_text().split('\nsuites=[]')[0],str(R0/'qualify.py'),'exec'))
i=midx[room];m=M[i];s0=[m['owl'],m['hunter'],m['heading']];e=D['rooms'][i]['intrusion'];states={tuple(x['state']):x['edges'] for x in Q[room]};w=next((x for x in W['events'] if x['room']==room),None);samples=[];cmd=step(4)+traces();
def releases():return ['STICK LEFT NO'+x for x in keys.values()]
def setpose(s,latch):return releases()+sample(pose(i,s,latch))+step(2)
def move(s,dr):
 x=states[tuple(s)]['ESWN'.index(dr)];assert x['kind']=='safe';di=keys[dr];return ['STICK LEFT '+di,'STEP FRAME','STICK LEFT NO'+di]+step(x['safe_settle_frames']),x['to'],x

def snap(label,expect):
 global cmd;cmd+=['RAM','TV FRAME'];samples.append({'label':label,'expect':expect})
if w:
 cmd+=setpose(s0,0);s=s0
 for j,dr in enumerate(w['prefix']):
  a1,s,x=move(s,dr);cmd+=a1;snap('initial_prefix_'+str(j+1),{'pose':s,'timer':e['frames'] if j==len(w['prefix'])-1 else 0,'flags':(3 if e['blocking'] else 1) if j==len(w['prefix'])-1 else 0})
 assert s==w['pose'];cmd+=step(e['frames']+2);snap('expired_neutral',{'pose':s,'timer':0,'flags':1,'armed':1})
 # Find a reachable nonwinning fatal edge from actual trigger pose via safe graph.
 queue=collections.deque([(s,'')]);seen={tuple(s)};found=None
 while queue:
  x,path=queue.popleft();es=states[tuple(x)];fatal_edge=next((y for y in es if y['kind'] in ('passage','landing')),None)
  if fatal_edge:found=(x,path,fatal_edge);break
  for y in es:
   if y['kind']=='safe' and not y['win'] and tuple(y['to']) not in seen:seen.add(tuple(y['to']));queue.append((y['to'],path+y['direction']))
 assert found is not None,room
 fs,path,fx=found
 for j,dr in enumerate(path):
  a1,s,x=move(s,dr);cmd+=a1;snap('latch_route_'+str(j+1),{'pose':s,'timer':0,'flags':1})
 assert s==fs;di=keys[fx['direction']];cmd+=['STICK LEFT '+di,'STEP FRAME','STICK LEFT NO'+di]+step(fx['contact_frame']);snap('contact',{'death':36,'timer':0,'flags':1,'won':0});cmd+=step(37);snap('reloaded',{'pose':s0,'timer':0,'flags':1,'death':0});cmd+=step(2);s=s0
 for j,dr in enumerate(w['prefix']):
  a1,s,x=move(s,dr);cmd+=a1;snap('repeat_prefix_'+str(j+1),{'pose':s,'timer':0,'flags':1})
# Actual winning input from legal predecessor, latch cleared; simultaneous event-threshold pending if applicable.
winlist=[(r['state'],x) for r in Q[room] for x in r['edges'] if x['kind']=='safe' and x['win']];assert winlist
s,x=max(winlist,key=lambda q:int(q[1]['deflection']));d=pose(i,s,0);d[0xaf]=max(0,(e.get('threshold',1) if e else 1)-1);cmd+=releases()+sample(d)+step(2);di=keys[x['direction']];cmd+=['STICK LEFT '+di,'STEP FRAME','STICK LEFT NO'+di]+step(x['safe_settle_frames']);snap('win_precedence',{'pose':x['to'],'timer':0,'flags':0,'won':1,'title':2 if i==14 else 5});
r=run(cmd,'route');rows=[]
for j,(v,b) in enumerate(zip(samples,r['ram'])):
 exp=v['expect'];actual={'pose':list(b[:3]),'timer':b[0x2d],'flags':b[0x2e],'armed':b[0x31],'death':b[0x2b],'won':b[7],'title':b[0x26]};chk={k:actual[k]==val for k,val in exp.items()};chk['raster']=j<len(r['ra']) and r['ra'][j]==262;chk['guard']=b[0x76:0x7c]==guard;rows.append({**v,'actual':actual,'checks':chk,'pass':all(chk.values()),'ram':b.hex()})
res=save('summary',{'pass':r['exit']==0 and len(rows)==len(samples)==len(r['ram'])==len(r['ra']) and set(r['sync'])=={262} and all(x['pass'] for x in rows),'room':room,'witness_prefix':w['prefix'] if w else None,'fatal_path':path if w else None,'win_state':s,'win_direction':x['direction'],'win_deflection':x['deflection'],'raster_samples':dict(collections.Counter(r['sync'])),'cases':rows});print(room,[(x['label'],x['expect'],x['actual']) for x in rows if not x['pass']],flush=True)
