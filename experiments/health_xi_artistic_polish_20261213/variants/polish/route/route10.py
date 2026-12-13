"""Natural GUI input route. Same ROM, no debugger state injection. Actual capture and per-step checks."""
import os,subprocess as sp,time,json,hashlib,io,pathlib,sys,numpy as np,re,signal
from PIL import Image
R=pathlib.Path(__file__).resolve().parent;ROOT=R.parent;K=pathlib.Path(os.environ['ATARI_KIT']);typ=sys.argv[1];variant='healthXI';ROM=ROOT/'r3.bin';T=R/(variant+'_'+typ);T.mkdir(exist_ok=True);S=T/'screens';S.mkdir(exist_ok=True)
M=json.loads((ROOT/'locked_maps.json').read_text());W=json.loads((pathlib.Path(os.environ['ORACLE'])/'results/witnesses.json').read_text());O={k:{'states':[r['state'] for r in v],'records':{tuple(r['state']):r for r in v}} for k,v in json.loads((pathlib.Path(os.environ['ORACLE'])/'results/oracle_states.json').read_text()).items()};initial={r['room']:r for r in W['initial']};A=json.loads((ROOT/'art_g.json').read_text());C=json.loads((pathlib.Path(os.environ['PASSWORD_TABLE'])).read_text())['codes'];keys={'E':'Right','S':'Down','W':'Left','N':'Up'};Dsg=json.loads((pathlib.Path(os.environ['ORACLE'])/'inputs/FINAL_CAMPAIGN_DESIGN.json').read_text())
os.environ.update(DISPLAY=os.environ.get('DISPLAY',':92' if typ=='gopher' else ':93'),SDL_AUDIODRIVER='dummy',SDL_VIDEODRIVER='x11',HOME=str(T/'home'),XDG_CONFIG_HOME=str(T/'config'),LD_LIBRARY_PATH=str(K/'lib'),PATH=str(K/'bin')+':'+os.environ['PATH']);(T/'home').mkdir(exist_ok=True);(T/'config/gopher2600').mkdir(parents=True,exist_ok=True)
(T/'config/gopher2600/preferences').write_text((R/'prefs_input.txt').read_text().replace('/mnt/data/g1/work/r3.bin',str(ROM)).replace('128, 90, 820, 614','128, 90, 480, 360'))
log=open(T/'campaign.jsonl','w',buffering=1);start=time.monotonic();glog=T/(typ+'.log')
def frames():
 try:
  with glog.open('rb') as f:f.seek(max(0,glog.stat().st_size-4096));s=f.read();n=re.findall(rb'frame (\d+)\r',s);return int(n[-1]) if n else 0
 except:return 0
def rec(**x):print(json.dumps({'wall':round(time.monotonic()-start,3),'encoded_frame_est':frames(),**x}),file=log);print(json.dumps(x),flush=True)
def cmd(*a):return sp.check_output(a,stderr=sp.STDOUT,timeout=25)
def wait_frames(n,base=None):
 if typ!='gopher':time.sleep(n/60);return
 if base is None:base=frames()
 deadline=time.monotonic()+max(30,n/3)
 while frames()<base+n:
  if time.monotonic()>deadline:raise RuntimeError(('frame clock stalled',base,n,frames()))
  time.sleep(.025)
def key(k,hold=.14,settle=.22):
 base=frames();cmd('xdotool','keydown',k)
 if typ=='gopher':wait_frames(max(3,round(hold*60)),base)
 else:time.sleep(hold)
 cmd('xdotool','keyup',k)
 if typ=='gopher':wait_frames(round(settle*60)+4)
 else:time.sleep(settle)
 rec(event='input',key=k,hold=hold,settle=settle,frame_start=base,frame_end=frames())
def shot(name=None):
 raw=cmd('/usr/bin/magick-im7.q16','import','-window',w,'png:-');
 if name:(S/(name+'.png')).write_bytes(raw)
 return np.array(Image.open(io.BytesIO(raw)).convert('RGB'))
Xs=list(range(16,144,16));
def masks(im,m,s):
 # Determine actual game viewport from chromatic rows. Frame surrounds 192-line board with 8+8 lines.
 h,w0,_=im.shape;chrom=im.max(2).astype(int)-im.min(2).astype(int)>12;rows=np.where(chrom.sum(1)>w0*.65)[0]
 if not len(rows):return []
 y0,y1=int(rows[0]),int(rows[-1]+1);scale=(y1-y0)/212
 if scale<1:return []
 v=im[np.ix_(np.clip(np.floor(y0+(10+np.arange(192)+.5)*scale).astype(int),0,h-1),np.clip(np.floor((np.arange(160)+.5)*w0/160).astype(int),0,w0-1))];tests=[]
 for role,cell,k in [('owl',s[0],'OwlMask'),('presence',s[1],'Shade'+'ESWN'[s[2]])]:
  row,col=divmod(cell,8);samples=[]
  for y,line in enumerate(A['sprites'][k]):
   for i,c in enumerate(line):
    if c=='#':samples.append(v[row*32+2+y,Xs[col]+5+i])
  q=np.array(samples,dtype=int);lo=q.min(1);hi=q.max(1);neutral=(hi-lo<=8)
  match=neutral&(lo>=200) if role=='owl' else hi<=25
  tests.append({'role':role,'cell':cell,'mask':k,'pixels':len(samples),'matching':int(match.sum()),'fraction':float(match.mean()),'median':float(np.median(lo)),'viewport':[y0,y1,w0,h]})
 return tests
def matches(im,m,s):
 a=masks(im,m,s);return bool(a) and all(x['fraction']>=.90 for x in a)
def verify(name,m,ex,prior=None,button=None):
 last=None
 for i in range(24):
  a=shot(name);last=masks(a,m,ex)
  if last and all(x['fraction']>=(.60 if x['role']=='presence' and x['cell']==Dsg['rooms'][M.index(m)]['hazard_cell'] else .90) for x in last):rec(event='pixel_checkpoint',image=name,expected=ex,pass_=True,checks=last);return
  # No automatic retries: unexpected position is a failed natural witness.
  time.sleep(.13)
 raise RuntimeError(('position mismatch',name,ex,last,a.shape))
def groups(a):
 g=(a.min(2)>150)&((a.max(2).astype(int)-a.min(2).astype(int))<18);rows=np.flatnonzero(g.sum(1)>max(3,a.shape[1]*.015));gr=np.split(rows,np.flatnonzero(np.diff(rows)>1)+1);return g,[z for z in gr if len(z)>=4]
def readcode(a):
 g,gr=groups(a)
 if len(gr)<2:return None
 # second group is 4-digit display; sample normalized 15 PF pixels ×5 glyph rows.
 rr=gr[1];v=g[rr[0]:rr[-1]+1];cc=np.flatnonzero(v.sum(0)>0)
 if not len(cc):return None
 x0,x1=cc[0],cc[-1]+1;y0,y1=rr[0],rr[-1]+1
 if (x1-x0)/a.shape[1]<.28 or (x1-x0)/a.shape[1]>.47:return None
 yy=np.floor(y0+(np.arange(5)+.5)*(y1-y0)/5).astype(int);xx=np.floor(x0+(np.arange(15)+.5)*(x1-x0)/15).astype(int);b=g[np.ix_(yy,xx)];out=''
 for i in range(4):
  pat=b[:,i*4:i*4+3];d=[sum((pat!=np.array([[c=='#' for c in r] for r in glyph])).ravel()) for glyph in A['text']['digits']];mi=min(d)
  if mi>1 or d.count(mi)>1:return None
  out+=str(d.index(mi))
 return out
def code_screen(name,code,prior=None,button=None,m=None):
 for i in range(35):
  a=shot(name);v=readcode(a)
  if v==code:
   rec(event='code_visible',image=name,expected=code,observed=v);return True
  # No automatic retries.
  time.sleep(.15)
 raise RuntimeError(('code not observed',name,code,v,a.shape))
def title_screen(name):
 for i in range(30):
  a=shot(name);_,gr=groups(a)
  if len(gr)==1 and (a.max(2)<25).mean()>.75:rec(event='title_visible',image=name);return
  time.sleep(.3)
 raise RuntimeError('title not observed')
rec(event='start',rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),emulator=typ)
if typ=='gopher':
 env={**os.environ,'LD_PRELOAD':str(R/'sdlhost.so')};p=sp.Popen([str(K/'bin/gopher2600'),'RUN','-fpscap=false','-mapping','F6','-tv','NTSC','-left','STICK','-record','-video','-wav',str(ROM)],cwd=T,stdout=glog.open('w'),stderr=sp.STDOUT,env=env)
else:p=sp.Popen([str(K/'bin/stella'),'-fullscreen','0','-vsync','0','-video','software','-autopause','0','-bs','F6','-format','NTSC','-audio.enabled','0','-tia.zoom','3','-phosphor','never','-ss1x','1','-snapsavedir',str(T),str(ROM)],stdout=glog.open('w'),stderr=sp.STDOUT)
(T/'pid').write_text(str(p.pid))
try:
 for _ in range(100):
  if p.poll() is not None:raise RuntimeError('emulator exited')
  try:w=cmd('xdotool','search','--onlyvisible','--pid',str(p.pid)).decode().split()[-1];break
  except Exception:time.sleep(.25)
 else:raise RuntimeError('no emulator window')
 time.sleep(.8);cmd('xdotool','windowfocus',w)
 if typ=='gopher':cmd('xdotool','mousemove','400','300','click','1');time.sleep(.7);cmd('xdotool','key','Pause');time.sleep(.7)
 title_screen('title');time.sleep(1.0);key('space',.23,.5);shot('menu');time.sleep(.5);key('space',.23,.55)
 # Natural lethal passage on room01; hold direction only, no injected state.
 m=M[0];verify('01-before-fatal',m,initial['01']['state']);cmd('xdotool','keydown','Down');wait_frames(10);cmd('xdotool','keyup','Down');wait_frames(5);shot('01-death');wait_frames(55);verify('01-fatal-auto-reload',m,initial['01']['state']);rec(event='NATURAL_FATAL_RELOAD_VISIBLE',map='01');time.sleep(.35)
 for i,m in enumerate(M):
  mid=m['id'];o=O[mid];s=initial[mid]['state'];verify(mid+'-start',m,s);rec(event='room_start',map=mid);time.sleep(.35)
  if typ=='stella':
   before=set(T.glob('r3*.png'));cmd('xdotool','key','F12');time.sleep(.12);new=set(T.glob('r3*.png'))-before
   if new: next(iter(new)).rename(S/(mid+'-start-native.png'))
  fired=False;count=0;event=Dsg['rooms'][i]['intrusion']
  for j,d in enumerate(initial[mid]['optimal']):
   prior=s;e=o['records'][tuple(s)]['edges']['ESWN'.index(d)];assert e['kind']=='safe';s=e['to'];wait=e['safe_settle_frames']/60+.40
   if event and not e['win'] and not fired:
    count+=1
    if (event['trigger']=='settled_count' and count>=event['threshold']) or (event['trigger']=='prewin_deflection' and e['deflection']):
     fired=True
     if event['blocking']:wait+=event['frames']/60+.15
   key(keys[d],.20,max(.25,wait-.20))
   if e['win'] and i<14:code_screen(mid+'-code',C[i]['code'],prior,keys[d],m)
   elif e['win'] and i==14:shot('15B-coda-entry');rec(event='final_command',map=mid,expected=s)
   else:verify(mid+'-'+str(j),m,s,prior,keys[d]);time.sleep(.30)
  rec(event='room_win',map=mid,expected=s,event_fired_model=fired);time.sleep(.35)
  if i<14:
   a=shot(mid+'-code-stable');assert readcode(a)==C[i]['code'];rec(event='code_stable',map=mid,code=C[i]['code']);key('space',.16,.45)
 for j in range(6):wait_frames(180);shot('coda-'+str(j));rec(event='coda',stage_sample=j)
 title_screen('return');rec(event='GUI_ROUTE_PASS',rooms=15);time.sleep(1.0)
 # Actual all 14 passwords using joystick. Stella only, following campaign. Reset via F2 and title.
 if typ=='stella' and os.getenv('PASSWORDS','1')=='1':
  for j,c in enumerate(C):
   key('F2',.13,.3);title_screen(f'pwd{j+2:02}-title');key('space',.13,.15);key('Down',.12,.13);key('space',.13,.15)
   code_screen(f'pwd{j+2:02}-zero','0000')
   for k,d in enumerate(map(int,c['code'])):
    for _ in range(min(d,10-d)):key('Up' if d<=5 else 'Down',.105,.12)
    if k<3:key('Right',.105,.12)
   code_screen(f'pwd{j+2:02}-entry',c['code']);key('space',.15,.35);m=M[j+1];verify(f'pwd{j+2:02}-start',m,[m['owl'],m['hunter'],m['heading']]);rec(event='PASSWORD_NATIVE_PASS',code=c['code'],room=j+2)
  rec(event='ALL_PASSWORDS_NATIVE_PASS',count=14)
finally:
 if typ=='gopher':p.send_signal(signal.SIGINT)
 else:p.terminate()
 try:p.wait(timeout=45)
 except sp.TimeoutExpired:p.terminate();p.wait(timeout=5)
 rec(event='emulator_exit',exit=p.returncode);log.close()
