#!/usr/bin/env python3
"""Reduce native emulator results and compare FRI/P2/fire/reset; all inputs are outside the ROM."""
import collections as C,hashlib,json,pathlib,struct,sys,wave
import numpy as np
P=pathlib.Path
rev=P(sys.argv[1]); load=lambda p:json.loads(p.read_text()); sha=hashlib.sha256((rev/'build1/candidate.bin').read_bytes()).hexdigest()
camp=load(rev/'stella/campaign.json')
assert camp['rom_sha256']==sha
def gopher(p):
 rows=[]
 for line in p.read_text().splitlines():
  n,f,scan,u,b=line.split()
  assert int(n)==len(rows)
  rows.append((int(scan),int(u,16),bytes.fromhex(b)))
 assert rows and set(x[0] for x in rows[1:])=={262}
 return rows
gg=gopher(rev/'gopher-qual.tsv')
assert len(gg)==camp['frames'] and bytes(x[1] for x in gg)==(rev/'stella/campaign.tape').read_bytes()
for room in camp['rooms']:
 for i,title,won in [(room['start_frame'],0,0),(room['win_frame'],6 if room['room']<15 else 2,1)]:
  assert (gg[i][2][5],gg[i][2][0x26],gg[i][2][7])==(room['room']-1,title,won),(room,i)
assert gg[-1][2][0x26]==1
assert len([a for _,_,a in gg if a[0x26]==2])==1200
p2={};cases={}
for typ in ('fatal','blocked','budget','password'):
 cases[typ]=[]
 for k in range(1,16):
  d=rev/f'cases/{typ}-{k}';a=load(d/'case.json')
  assert a['rom_sha']==sha and a['room']==k;cases[typ].append(a)
  if typ=='budget':
   raw=np.fromfile(d/'case.raw',dtype='u1').reshape(-1,132);b=raw[:,0x35]
   count=[int(np.count_nonzero(((b&128)!=0)&((b&127)==i))) for i in range(4)]
   assert count==[32]*4 and a['collapse_frames']==48
   p2[k]=count
fri=[]
for j in range(4):
 so,sn=[rev/f'fri/{a}-{j}' for a in ('old','new')]
 old,new=[load(d/'frames.json') for d in (so,sn)]
 assert len(old)==len(new); assert [[x[0],x[1],x[3],x[4],x[5]] for x in old]==[[x[0],x[1],x[3],x[4],x[5]] for x in new]
 assert (so/'audio.wav').read_bytes()==(sn/'audio.wav').read_bytes()
 seeds={bytes.fromhex(x[2])[0x39] for x in new}&set(range(10,14)); assert len(seeds)==1
 for n in (140+j,240+j,270+j):
  a,b=[(d/f'bus-{n}.bin').read_bytes() for d in (so,sn)]
  assert a and a==b
 fri.append({'environment':seeds.pop(),'cold_frames':len(old),'actual_pcm_pairs':new[-1][4],'bus_windows':3})
assert {x['environment'] for x in fri}==set(range(10,14))
fire_limit=[]
def pcm(d):
 with wave.open(str(d/'audio.wav'),'rb') as w:assert w.getnchannels()==2;return np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').reshape(-1,2)
for i in [3,5,11]:
 f,d=map(int,(rev/f'fire/hold-{i}.txt').read_text().split())
 old,new=[load(rev/f'fire/{v}-{i}/frames.json') for v in ('neutral','held')]
 a,b=[pcm(rev/f'fire/{v}-{i}') for v in ('neutral','held')]
 begin,end=new[f+1][4],new[f+d-1][4]
 assert new[f+d-1][4]==old[f+d-1][4]
 assert not np.count_nonzero(b[begin:end]) and np.count_nonzero(a[begin:end])
 # Ignore input scratch and deliberately paused score state; all protected puzzle coordinates and timers match.
 protect=list(range(0,9))+[0x17,0x18,0x19,0x26,0x2b,0x2c,0x2d,0x2e,0x33,0x34,0x35,0x36]
 for j in range(f,f+d):
  x=bytes.fromhex(old[j][2]);y=bytes.fromhex(new[j][2])
  assert all(x[k]==y[k] for k in protect),(i,j)
  assert old[j][5]==new[j][5],(i,j,'pixel')
 fire_limit.append({'room':i,'start':f,'hold_frames':d,'interior_zero_pairs':end-begin})
reset_cases={}
for tape in sorted((rev/'reset').glob('*.tape')):
 name=tape.stem;rows=gopher(rev/f'proofs/{name}.tsv'); data=tape.read_bytes();x=data.index(4)
 assert bytes(a[1] for a in rows)==data
 assert rows[x+6][2][0x26]==1 and rows[x+6][2][5]==0,(name,x)
 if name.startswith('room'):assert (rows[-1][2][0x26],rows[-1][2][5])==(0,0),name
 reset_cases[name]={'frame':x,'result':'title then new room 01' if name.startswith('room') else 'title out of FRI'}
r={'rom_sha256':sha,'stella':camp,'gopher_matching':{'whole_frames':len(gg)-1,'coda_frames':1200},'passwords':14,'cold_cases':{k:len(v) for k,v in cases.items()},'P2_visible_frames_each_threshold':p2,'fri':fri,'FIRE':fire_limit,'RESET':reset_cases}
(rev/'proofs/native-index.json').write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:v for k,v in r.items() if k not in ('stella','P2_visible_frames_each_threshold')},indent=2))
