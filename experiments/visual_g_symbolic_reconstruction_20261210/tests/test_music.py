"""Actual bank0 NMOS subset execution. No waveform/TIA timing emulation."""
from pathlib import Path
import hashlib,json,time,csv
P=Path(__file__).parent
ROM=(P/'r3.bin').read_bytes(); BANK=ROM[:4096]; spec=json.loads((P/'MUSIC_B_TABLES.json').read_text()); T=spec['tonal_724_bytes']
# independent PR69 composition readback (16 exact bars and 15 control/divisor pairs)
bars=[[5,5,0,2],[0,0,4,0],[3,3,0,0],[4,4,1,4],[5,5,5,0],[0,0,0,4],[3,3,3,0],[4,4,4,4],[5,5,2,5],[0,0,4,0],[3,3,0,3],[4,4,1,4],[5,5,0,5],[0,0,0,0],[3,3,0,0],[4,4,4,4]]
notes=[(1,23),(12,26),(1,18),(1,17),(1,15),(6,6),(12,31),(12,29),(12,23),(1,8),(12,19),(12,17),(12,15),(12,14),(4,19)]
assert T['BassNotes']==sum(bars,[]) and list(zip(T['NoteControl'],T['NoteDivisor']))==notes
class CPU:
 def __init__(self):self.r=bytearray(256);self.reg={i:0 for i in range(0x15,0x1b)};self.maxcy=0
 def run(self):
  a=x=y=c=z=n=0; pc=0xf000;cy=0;w=[];r=self.r;reg=self.reg;bank=BANK
  while pc!=0xffd0:
   op=bank[pc-0xf000];pc+=1
   if op in (0x4c,0xbd,0x79,0x7d,0xad):
    p=bank[pc-0xf000]|bank[pc+1-0xf000]<<8;pc+=2
    if op==0x4c:pc=p;cy+=3;continue
    d=p+(x if op in (0xbd,0x7d) else y if op==0x79 else 0);v=bank[d-0xf000];cy+=4+int((p^d)&0xff00!=0)
   elif op in (0xa5,0xa6,0xa4,0x85,0x86,0xc6,0x45):
    p=bank[pc-0xf000];pc+=1;v=r[p];cy+=3
    if op==0x85:
     if p in reg:reg[p]=a;w.append((p,a))
     else:r[p]=a
     continue
    if op==0x86:r[p]=x;continue
    if op==0xc6:r[p]=(v-1)&255;v=r[p];cy+=2;z=v==0;n=v&128;continue
   elif op in (0xa9,0xa2,0xa0,0xc9,0xe0,0xc0,0x69,0xe9,0x29,0x49):v=bank[pc-0xf000];pc+=1;cy+=2
   elif op in (0xd0,0xf0,0x90,0xb0):
    d=bank[pc-0xf000];pc+=1;cy+=2
    if {0xd0:not z,0xf0:z,0x90:not c,0xb0:c}[op]:
     dest=pc+(d if d<128 else d-256);cy+=1+int((pc^dest)&0xff00!=0);pc=dest
    continue
   elif op in (0x18,0x38,0xe8,0xaa,0x0a):
    cy+=2
    if op==0x18:c=0;continue
    if op==0x38:c=1;continue
    if op==0xe8:x=(x+1)&255;v=x
    elif op==0xaa:x=a;v=x
    else:c=(a>>7)&1;a=(a<<1)&255;v=a
    z=v==0;n=v&128;continue
   else:raise AssertionError((hex(pc-1),hex(op)))
   if op in (0xa5,0xa9,0xbd,0xad):a=v
   elif op in (0xa6,0xa2):x=v
   elif op in (0xa4,0xa0):y=v
   elif op in (0xc9,0xe0,0xc0):
    u=a if op==0xc9 else x if op==0xe0 else y;c=int(u>=v);v=(u-v)&255
   elif op in (0x79,0x7d,0x69,0xe9):
    vv=a+v+c if op!=0xe9 else a-v-(1-c);c=int(vv>255) if op!=0xe9 else int(vv>=0);a=vv&255;v=a
   elif op==0x29:a&=v;v=a
   elif op in (0x49,0x45):a^=v;v=a
   else:raise AssertionError(hex(op))
   z=v==0;n=v&128
  self.maxcy=max(self.maxcy,cy);return w,cy

def expected(t,slot=0,title=0,won=0,codahi=0):
 b,r=divmod(t%3200,50); vol=(3 if b%4==0 else 2)+(12<=r<40); note=sum(bars,[])[b]
 if title==2:return (*notes[0],2*codahi+1)
 if not title and not won:
  if 5<=slot<10:vol+=r<6
  if slot>=10:vol=(3 if b%4==0 else 2)-((t//256)&1)
 return (*notes[note],vol)

def check(cpu,t,slot=0,title=0,won=0,codahi=0):
 r=cpu.r;r[0x8e]=t%256;r[0x85]=slot;r[0xa6]=title;r[0x87]=won;r[0xb5]=codahi
 w,cy=cpu.run();g=tuple(cpu.reg[x] for x in (0x15,0x17,0x19));assert g==expected(t,slot,title,won,codahi),(t,slot,title,won,g,expected(t,slot,title,won,codahi),list(r[0xb8:0xbb]));assert r[0xb8]==(t//256)%25 and r[0xb9]==(t//256)%2;assert [p for p,v in w[:3]]==[0x19,0x15,0x17];return g,cy
start=time.time();counts={};maxcy=0
for title,slot,won in [(1,0,0),(0,0,0),(0,5,0),(0,10,0),(0,10,1),(3,14,0)]:
 c=CPU()
 with (P/f'music_trace_{title}_{slot}_{won}.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['frame','AUDC0','AUDF0','AUDV0','cycles'])
  for t in range(1,6401):g,cy=check(c,t,slot,title,won);w.writerow([t,*g,cy])
 counts[f'{title}/{slot}/{won}']=6400;maxcy=max(maxcy,c.maxcy)
c=CPU()
for t in range(1,432001):
 slot=(t//5000)%15;title=2 if t%10001<720 else 0;codahi=(720-t%10001)//256 if title==2 else 0
 check(c,t,slot,title,0,codahi)
maxcy=max(maxcy,c.maxcy)
# Actual R2 cue mappings both channels (note: old S event mapping incompatible with R3, documented as adaptation)
cue_names=['glide_start','blocked','presence_step','presence_turn','land_normal','land_stone_win','reset','advance'];cue_count=0
for i,name in enumerate(cue_names):
 q=[(co,di,vo) for dur,co,di,vo in spec['events_PROPOSED'][name] for _ in range(dur)];c=CPU();c.r[0xbb]=i;c.r[0xa5]=len(q)
 for t,ex in enumerate(q,1):
  g,cy=check(c,t);obs=tuple(c.reg[x] for x in (0x16,0x18,0x1a));assert obs==ex,(name,t,obs,ex);cue_count+=1;maxcy=max(maxcy,cy)
 check(c,len(q)+1);assert c.reg[0x1a]==0
print(json.dumps({'rom_sha256':hashlib.sha256(ROM).hexdigest(),'clock_cases':counts,'continuous_opcode_frames':432000,'cue_register_frames':cue_count,'max_music_observed_cycles_excluding_gateway':maxcy,'scope':'actual bank0 NMOS opcode subset, not TIA PCM parity or complete bank/stack/WCET','seconds':time.time()-start},indent=2))
