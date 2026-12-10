"""Actual Gopher register trace. Historical full 6400-frame continuous debug trace timed out; bounded cases include HF-Q01 wrap and all new cue types."""
from pathlib import Path
from gopher_harness import *
import concurrent.futures
spec=json.loads((R/'MUSIC_B_TABLES.json').read_text());T=spec['tonal_724_bytes'];names=['glide_start','blocked','presence_step','presence_turn','land_normal','land_stone_win','reset','advance'];m=M[0]
def parse(s):
 seq={};fr=None
 for l in s.splitlines():
  q=re.search(r'FR=(\d+) SL=',l)
  if q:fr=int(q[1]);continue
  q=re.search(r'write 0x([0-9a-f]+) to 0x00([0-9a-f]+) \((AUD\w+)\)',l)
  if q:seq.setdefault(fr,[]).append((q[3],int(q[1],16)))
 return seq
trace=[f'TRACE STRICT ${j:02x}' for j in range(0x15,0x1b)]+['ONTRACE TV']
def bass(t,slot=0,mode=1):
 b,r=divmod(t%3200,50);n=T['BassNotes'][b];v=T['BassVolume'][b]+int(12<=r<40)
 if mode==0:
  if 5<=slot<10:v+=r<6
  if slot>=10:v=T['BassVolume'][b]-((t//256)&1)
 return [('AUDV0',v),('AUDC0',T['NoteControl'][n]),('AUDF0',T['NoteDivisor'][n])]
def titlecase(name,init,t0,n):
 s=go(['STEP FRAME']*4+poke(init)+trace+[f'BREAK FR {4+n}','RUN','TV','TV FRAME','RAM'],name);seq=parse(s);bad=[]
 for fr in range(4,4+n):
  ex=bass(t0+fr-4)+[('AUDV1',0)];got=seq.get(fr,[])
  if ex!=got:bad.append([fr,ex,got])
 return {'case':name,'frames':n,'observed':len(seq),'bad':len(bad),'first_bad':bad[:3],'errors':[l for l in s.splitlines() if l.startswith('*')]}
# natural title startup then injected phase to exercise wrap; two distinct proof scopes.
r=[titlecase('trace_title_180',{},4,180),titlecase('trace_wrap_96',{0x8e:224,0xb8:24,0xb9:0},6369,96)]
def cue(i):
 name=names[i];q=[(c,d,v) for n,c,d,v in spec['events_PROPOSED'][name] for _ in range(n)];d={0xa6:0,0x85:0,0x87:0,0x88:0,0x8b:0xf0,0xa5:len(q),0xbb:i,0x8e:20,0xb8:0,0xb9:0};s=go(['STEP FRAME']*4+poke(d)+trace+[f'BREAK FR {5+len(q)}','RUN','TV','TV FRAME'],'trace_cue_'+name);seq=parse(s);bad=[]
 for j in range(len(q)+1):
  ex=bass(21+j,0,0);ex+=([('AUDC1',q[j][0]),('AUDF1',q[j][1]),('AUDV1',q[j][2])] if j<len(q) else [('AUDV1',0)]);got=seq.get(4+j,[])
  if ex!=got:bad.append([4+j,ex,got])
 return {'case':name,'frames':len(q)+1,'observed':len(seq),'bad':len(bad),'first_bad':bad[:3],'errors':[l for l in s.splitlines() if l.startswith('*')]}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:r+=list(pool.map(cue,range(8)))
res={'rom_sha256':hashlib.sha256((R/'r3.bin').read_bytes()).hexdigest(),'cases':r,'frames':sum(x['frames'] for x in r),'mismatches':sum(x['bad'] for x in r),'scope':'Gopher strict actual TIA writes, continuous 180-frame title; injected near 6400 wrap and cue starts; full actual continuous 6400 trace NOT_RUN in Track B'};(R/'actual_audio_bounded.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2),flush=True)
