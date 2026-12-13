"""Native no-POKE natural campaign from cartridge power-on via Gopher debugger.
Uses oracle only as joystick input/expected-state guide. Each input is real active-low controller.
"""
from gopher_harness_uncapped import *
O=json.loads((R.parent/'oracle/results/oracle_states.json').read_text());W=json.loads((R.parent/'oracle/results/witnesses.json').read_text());C=json.loads((R.parent/'oracle/inputs/FINAL_CAMPAIGN_DESIGN.json').read_text());cmd=[];checks=[];frames=0
keys={'E':'RIGHT','S':'DOWN','W':'LEFT','N':'UP'}
def step(n=1):
 global frames
 cmd.extend(['STEP FRAME']*n);frames+=n
def check(label,pose=None,mode=None,map=None,death=None,won=None):checks.append({'label':label,'pose':pose,'mode':mode,'map':map,'death':death,'won':won,'scheduled_frame':frames});cmd.extend(['RAM','TV FRAME','CPU','RIOT TIMER'])
def input(k):cmd.append('STICK LEFT '+k);step();cmd.append('STICK LEFT NO'+k)
def fire():input('FIRE');step(2)
step(4);cmd.extend(['TRACE STRICT $00','ONTRACE TV']);check('title',mode=1);fire();check('menu',mode=3);fire();check('start01',W['initial'][0]['state'],0,0)
# Natural room01 fatal move as earlier GUI route. Wait through 36-frame local restore.
input('DOWN');step(50);check('01_fatal_reload',W['initial'][0]['state'],0,0,0,False)
for i,m in enumerate(M):
 mid=m['id'];s=W['initial'][i]['state'];check(mid+'_start',s,0,i,0,False);records={tuple(x['state']):x for x in O[mid]};event=C['rooms'][i]['intrusion'];count=0;fired=False
 for j,a in enumerate(W['initial'][i]['optimal']):
  e=records[tuple(s)]['edges']['ESWN'.index(a)];assert e['kind']=='safe';input(keys[a]);step(e['safe_settle_frames']);s=e['to'];check(f'{mid}_move{j+1}',s,2 if e['win'] and i==14 else 5 if e['win'] else 0,i,0,e['win']);count+=1
  if event and not fired and not e['win'] and ((event['trigger']=='settled_count' and count>=event['threshold']) or (event['trigger']=='prewin_deflection' and e['deflection'])):
   fired=True
   if event['blocking']:step(event['frames']+2)
  if not e['win']:step(2)
 if i<14:step(32);check(mid+'_code',s,6,i,0,True);fire()
 else:step(1201);check('coda_return',mode=1)
print('scheduled frames',frames,'checkpoints',len(checks),flush=True)
z=go(cmd,'natural_route9');rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);assert len(rr)==len(checks)*8,(len(rr),len(checks));ras=list(map(int,re.findall(r'total: (\d+)',z)));assert len(ras)==len(checks);out=[]
for j,e in enumerate(checks):
 b=bytes.fromhex(' '.join(rr[j*8:j*8+8]));ok=(e['pose'] is None or list(b[:3])==e['pose']) and (e['mode'] is None or b[0x26]==e['mode']) and (e['map'] is None or b[4]==e['map']) and (e['death'] is None or b[0x2b]==e['death']) and (e['won'] is None or bool(b[7])==e['won']) and ras[j]==262
 out.append({**e,'actual_pose':list(b[:3]),'actual_mode':b[0x26],'actual_map':b[4],'actual_death':b[0x2b],'actual_won':bool(b[7]),'raster':ras[j],'pass':ok})
 print(e['label'],ok,flush=True)
(R/'natural_route9_results.json').write_text(json.dumps({'rom_sha256':hashlib.sha256((R/'r3.bin').read_bytes()).hexdigest(),'scope':'natural controller script, no POKEs, checkpoint raster only','frames_scheduled':frames,'results':out},indent=2));assert all(x['pass'] for x in out)
