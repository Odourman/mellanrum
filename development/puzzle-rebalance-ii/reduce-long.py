"""Re-read raw long-lane files; enforce exact candidate SHA and known gate results."""
from pathlib import Path
import collections as C,sys,hashlib,json,gzip
import numpy as np
W=Path(sys.argv[1]);J=lambda p:json.loads(p.read_text());H=lambda x:hashlib.sha256(x).hexdigest()
sha=H((W/'build1/candidate.bin').read_bytes());k=W/'evidence/native-index.json';n=J(k);assert n['rom_sha256']==sha
idle=J(W/'idle/idle-index.json')
assert [(x['room'],x['idle'],x['raster'],x['rom']) for x in idle]==[(i,360000,262,sha) for i in range(1,16)]
for x in idle:
 d=W/'idle'/f"{x['room']:02}"
 assert H((d/'idle.tape').read_bytes())==x['tape_sha']
 assert H((a:=gzip.decompress((d/'frames.raw.gz').read_bytes())))==x['raw_sha']
 a=np.frombuffer(a,dtype='u1').reshape(-1,136)[x['cold_prefix_frames']:]
 assert len(a)==360000 and all(np.all(a[:,int(u)]==v) for u,v in x['fields'].items())
n['long_idle']={'all':sum(x['idle'] for x in idle),'room_counts':[x['idle'] for x in idle],'raw_record_bytes':136}
d=W/'stress';period=(d/'periodic.tape').read_bytes();g=J(d/'periodic-gopher.json')
assert g['frames']==len(period) and g['maximum_stack_bytes']<=6
a=[]
for i,x in enumerate((d/'periodic.tsv').read_text().splitlines()):
 j,f,s,u,m=x.split()
 assert i==int(j) and int(u,16)==period[i] and (i==0 or int(s)==262),(i,x)
 a.append(bytes.fromhex(m))
assert len(a)==len(period)
words=J(d/'periodic.json');assert len(words)==len({tuple(x['word']) for x in words})==340
win_by_room=C.Counter();death=0;bad=[]
for x in words:
 rays=a[x['start']:x['end']]
 initial=rays[0]
 if (initial[5],initial[0x26])!=(x['room']-1,0):bad.append((x,initial[5],initial[0x26]))
 if any(z[7] for z in rays):win_by_room[x['room']]+=1
 death+=sum(z[0x2b]==36 for z in rays)
assert not bad,(len(bad),bad[:8])
n['periodic_stress']={'actual_patterns':len(words),'same_room_restarts':None,'observed_death_starts':death,'wins_by_room':win_by_room,'hardware':g}
rando=[]
for i in range(1,16):
 t=d/f'random-{i:02}.tape';b=(d/f'random-{i:02}.raw').read_bytes();a=np.frombuffer(b,dtype='u1').reshape(-1,136)
 nframes=t.stat().st_size
 assert len(a)==nframes and f'tape={nframes} bad=0' in (d/f'random-{i:02}.log').read_text()
 assert np.all(a[1:,128:130]==np.array([6,1])) and np.all(a[:,134:136]==np.array([1,1]))
 rando.append({'room':i,'frames':nframes,'sha256_raw':H(b),'sha256_tape':H(t.read_bytes()),'mode_counts':dict(C.Counter(map(int,a[:,0x26])))})
n['chaotic_stress']={'actual_frames':sum(x['frames'] for x in rando),'rooms':rando}
n['p2_natural']={};n['p2_zero']={}
for i in (6,8,10,11,12,13,14,15):
 z=J(W/'cases'/f'{i:02}-p2'/'case.json');assert z['rom_sha']==sha and z['timer_peak']>0 and z['collapse']==0
 n['p2_natural'][i]=z
 z=J(W/'cases'/f'{i:02}-p2_zero{"_diagnostic" if i==12 else ""}'/'case.json')
 assert z['rom_sha']==sha and z['collapse']==48 and z['terminal_witness_budget']==0
 assert ('diagnostic_ram_deposit' in z)==(i==12)
 n['p2_zero'][i]=z
(W/'evidence/final-index.json').write_text(json.dumps(n,indent=2)+'\n')
print(f"{n['long_idle']['all']} idle; {len(period)} periodic; {n['chaotic_stress']['actual_frames']} random; P2 8/8, overlap 7 natural + 1 diagnostic.")
