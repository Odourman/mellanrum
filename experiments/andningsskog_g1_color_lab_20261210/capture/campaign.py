"""Natural Gopher gameplay with raw TIA audio; verify stationary positions/heading at pixel centers.
No RAM injection, no cheats, no playback modification. Human-paced inputs; report retries.
"""
import os,subprocess as sp,time,json,hashlib,io,pathlib,sys,numpy as np,re,signal
from PIL import Image
R=pathlib.Path(__file__).resolve().parent; ROOT=R.parent; K=ROOT/'kit/kit'; T=R/'screens';T.mkdir(exist_ok=True)
M={m['id']:m for m in json.loads((ROOT/'work/locked_maps.json').read_text())}; O=json.loads((ROOT/'base/tests/oracle_data.json').read_text()); A=json.loads((ROOT/'work/art_g.json').read_text()); keys={'E':'Right','S':'Down','W':'Left','N':'Up'}
os.environ.update(DISPLAY=':92',SDL_AUDIODRIVER='dummy',SDL_VIDEODRIVER='x11',HOME=str(R/'home'),XDG_CONFIG_HOME=str(R/'config'),LD_LIBRARY_PATH=str(K/'lib'),PATH=str(K/'bin')+':'+os.environ['PATH'])
log=open(R/'campaign.jsonl','w',buffering=1); start=time.monotonic();glog=R/'gopher.log'
def frames():
 try:
  with glog.open('rb') as f:f.seek(max(0,glog.stat().st_size-4096));s=f.read();n=re.findall(rb'frame (\d+)\r',s);return int(n[-1]) if n else 0
 except:return 0
def rec(**x):print(json.dumps({'wall':round(time.monotonic()-start,3),'encoded_frame_est':frames(),**x}),file=log);print(json.dumps(x),flush=True)
def cmd(*a):return sp.check_output(a,stderr=sp.STDOUT,timeout=8)
def key(k,hold=.18,settle=.52):
 cmd('xdotool','keydown',k);time.sleep(hold);cmd('xdotool','keyup',k);time.sleep(settle);rec(event='input',key=k,hold=hold,settle=settle)
def shot(name=None):
 raw=cmd('/usr/bin/magick-im7.q16','import','-window',w,'png:-');
 if name:(T/(name+'.png')).write_bytes(raw)
 return np.array(Image.open(io.BytesIO(raw)).convert('RGB'))
Xs=[16,32,48,64,96,112,128,144]
def masks(im,m,s):
 assert im.shape==(614,820,3),im.shape
 v=im[np.ix_(np.floor(17+(np.arange(192)+.5)*551/192).astype(int),np.floor((np.arange(160)+.5)*820/160).astype(int))]; tests=[]
 for role,cell,k in [('owl',s[0],'OwlMask'),('presence',s[1],'Shade'+'ESWN'[s[2]])]:
  row,col=divmod(cell,8); samples=[]
  for y,line in enumerate(A['sprites'][k]):
   for i,c in enumerate(line):
    if c=='#':samples.append(v[row*32+2+y,Xs[col]+5+i])
  q=np.array(samples,dtype=int);lo=q.min(1);hi=q.max(1);neutral=(hi-lo<=8)
  if role=='owl':match=neutral&(lo>=(245 if m['act']<3 else 230))
  else:target=227 if m['act']<3 else 184;match=neutral&(abs(lo-target)<=15)
  tests.append({'role':role,'cell':cell,'mask':k,'pixels':len(samples),'matching':int(match.sum()),'fraction':float(match.mean()),'median':float(np.median(lo))})
 return tests

def verify(name,m,ex,prior=None,button=None):
 last=None
 for i in range(22):
  try:
   a=shot(name);last=masks(a,m,ex)
   if all(x['fraction']>=.92 for x in last):rec(event='pixel_checkpoint',image=name,expected=ex,pass_=True,checks=last);return True
   if i==12 and prior is not None and button and all(x['fraction']>=.92 for x in masks(a,m,prior)):
    key(button,.25,.6);rec(event='retry',image=name)
  except Exception as e:last=str(e)
  time.sleep(.15)
 rec(event='pixel_checkpoint_failed',image=name,expected=ex,checks=last);return False
rec(event='start',rom_sha256=hashlib.sha256((ROOT/'work/r3.bin').read_bytes()).hexdigest(),preferences=(R/'config/gopher2600/preferences').read_text());env={**os.environ,'LD_PRELOAD':str(R/'sdlhost.so')};p=sp.Popen([str(K/'bin/gopher2600'),'RUN','-mapping','F6','-tv','NTSC','-left','STICK','-record','-video','-wav',str(ROOT/'work/r3.bin')],cwd=R,stdout=glog.open('w'),stderr=sp.STDOUT,env=env);(R/'gopher.pid').write_text(str(p.pid))
try:
 for _ in range(100):
  if p.poll() is not None:raise RuntimeError('emulator exited')
  try:w=cmd('xdotool','search','--onlyvisible','--pid',str(p.pid)).decode().split()[-1];break
  except Exception:time.sleep(.25)
 else:raise RuntimeError('no emulator window')
 time.sleep(.8);cmd('xdotool','windowfocus',w);cmd('xdotool','mousemove','400','300','click','1');time.sleep(.6);cmd('xdotool','key','Pause');time.sleep(.6);key('Left',.25,.4);shot('title-000');rec(event='title_code_visible');time.sleep(2);key('space',.25,.55)
 for i in range(1,16):
  mid=f'{i:02}';m=M[mid];o=O[mid];s=[m['owl'],m['hunter'],m['heading']]
  if not verify(mid+'-start',m,s):raise RuntimeError('start mismatch '+mid)
  rec(event='room_start',map=mid);time.sleep(.6 if i>1 else 1.7)
  for j,d in enumerate(o['optimal']):
   prior=s;s=o['states'][o['edges'][o['states'].index(s)]['ESWN'.index(d)]];key(keys[d]);
   # Last move win palette changes Presence? chosen P1 same as normal, owl same; so valid.
   if not verify(mid+'-'+str(j),m,s,prior,keys[d]):raise RuntimeError('move mismatch '+mid+' '+str(j))
  rec(event='room_win_position',map=mid);time.sleep(1.7)
  for _ in range(35):
   a=shot(mid+'-score');bright=(a.min(2)>160).sum()
   if bright>3500 and (a.max(2)<25).mean()>.45:break
   time.sleep(.2)
  else:raise RuntimeError('score not observed '+mid)
  rec(event='score_visible',map=mid,bright=int(bright));time.sleep(.6);key('space',.25,.4)
 for i in range(4):time.sleep(3.2);shot('coda-'+str(i));rec(event='coda',stage_sample=i)
 for _ in range(60):
  a=shot('result');bright=(a.min(2)>160).sum()
  if bright>3500 and (a.max(2)<25).mean()>.45:break
  time.sleep(.3)
 else:raise RuntimeError('result not observed')
 rec(event='result_visible');time.sleep(2);key('space',.25,.4);shot('return');rec(event='GUI_ROUTE_PASS',rooms=15);time.sleep(2)
finally:
 p.send_signal(signal.SIGINT)
 try:p.wait(timeout=45)
 except sp.TimeoutExpired:p.terminate();p.wait(timeout=5)
 rec(event='emulator_exit',exit=p.returncode);log.close()
