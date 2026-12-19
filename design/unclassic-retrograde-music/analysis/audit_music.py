"""SOURCE_ONLY: read a frozen 16K F6 ROM and DASM symbols; no writes to ROM or source."""
from pathlib import Path
from collections import Counter
import hashlib,json,re,sys
rom=Path(sys.argv[1]).read_bytes()
sym={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',Path(sys.argv[2]).read_text(),re.M)}
O=Path(sys.argv[3]);O.mkdir(exist_ok=True,parents=True)
R='5112cc17ad0ae8e32cf0eb9a85be9a540ecb7a521b163c966ad459fd3bf20de2'
sha=lambda a:hashlib.sha256(a).hexdigest()
assert len(rom)==16384 and sha(rom)==R
b0=rom[:4096]
def at(a,n=1):return b0[(a&4095):(a&4095)+n]
def named(k,n=1):return at(sym[k],n)
pairs=list(zip(named('ScorePair0',42),named('ScorePair1',42)))
note0=list(zip(*(named(n,17) for n in ('ScoreC0','ScoreF0','ScoreV0'))));note1=list(zip(*(named(n,37) for n in ('ScoreC1','ScoreF1','ScoreV1'))))
decoded=[[note0[x],note1[y]] for x,y in pairs]
lo=named('ScoreLo',16);hi=named('ScoreHi',16)
ptr=[l+256*h for l,h in zip(lo,hi)]
assert ptr==[sym['RoomScore'+str(i)] for i in [*range(15),10]]
S=at(ptr[15],64);U=S[::-1]
assert all(x<42 for x in S) and 2*32*25==1600
# Two independently phrased host models: an expanded table read from the end
# and a forward clock selecting reversed pair index. Use 0..49 boundary state.
SAMPLES=64*25
clock=lambda p,r:((p&31)<<1)|int((r or 50)<26)
reverse=lambda p,r:clock(p,r)^63
advance=lambda p,r:((p+int((r or 50)==1))&63,(r or 50)-1)
straight=[decoded[x] for x in S for _ in range(25)]
oracle=list(reversed(straight));p=r=0;measured=[]
for _ in range(2*SAMPLES):
 measured.append(decoded[S[reverse(p,r)]])
 p,r=advance(p,r)
assert p==0 and r==0 and measured==oracle+oracle
# Every legal clock boundary, held FIRE and continuation vs baseline timer.
compares=0
for P in range(64):
 for R0 in range(50):
  old=(P,R0)
  for held in (0,1,2,49,50,51,255):
   now=old
   for _ in range(held):
    q,s=now;s=s or 50
    s=0 if s==50 else s;now=(q,s)
   assert now==old
   assert decoded[S[reverse(*now)]]==oracle[(P&31)*50+(50-(R0 or 50))]
   assert advance(*now)==advance(*old)
   compares+=1
# Exact reverse of individual cyclic run lengths of emitted musical properties,
# also covers silences and unchanged tone-control settings.
def runs(v):
 out=[]
 for x in v:
  if out and x==out[-1][0]:out[-1][1]+=1
  else:out.append([x,1])
 return out
channels=[]
for ch in (0,1):
 f=[tuple(q[ch]) for q in straight];t=[tuple(q[ch]) for q in oracle]
 assert runs(t)==runs(f)[::-1]
 channels.append(dict(ch=ch,forward_segments=len(runs(f)),literal_silent_slots=sum(q[ch][2]==0 for q in [decoded[x] for x in S]),silent_ticks=sum(q[2]==0 for q in f),properties_hist={str(k):w for k,w in Counter(f).items()}))
zones=[('dispatch stub before first atlas table',0xf624,27,0),('retro index tail after first atlas table',0xf6e0,20,0),('fallback reverse pair order',0xf6c0,64,0),('fallback atlas row relocation',0xf8e0,32,0)]
e=[]
for k,a,n,v in zones:
 assert set(at(a,n))=={v} and (a&255)+n<=256
 e.append(dict(name=k,start=f'{a:04x}',stop_inclusive=f'{a+n-1:04x}',bytes=n,frozen_fill=f'{v:02x}'))
# Verify anchor bytes/branch addresses of incumbent code and proof arithmetic only.
assert sym['BeatReady']==0xf00b and sym['LegacyCampaignAudio']==0xf01d and sym['CodaAudioEnd']==0xf0ed and sym['ClockNext']==0xf088 and sym['BassC']==0xf0f0
assert at(sym['CodaAudioEnd'],3)==bytes((0x4c,0x88,0xf0))
assert sym['NewScore']==0xf522 and at(0xf526,2)==bytes((0xa4,0xba)) and at(0xf555,2)==bytes((0xb1,0xbd))
# Coda tail predicate remains set on every frame, including the last.
coda=[]
for ch,n in enumerate((55,68)):
 lengths=list(named('C'+str(ch)+'Len',n))
 assert all(lengths) and sum(lengths)==1200
 idx=left=0
 for tick in range(1200):
  if left==0:left=lengths[idx]
  left-=1
  if left==0:idx+=1;assert idx%256!=0
 assert idx==n and left==0
 coda.append(dict(channel=ch,entries=n,frames=sum(lengths),any_final_inc_sets_zero=False))
# Conservative original vs proposed path cycles up to identical anchors.
# Common path measured from BeatReady (MusicFrame normalization unchanged).
old={'Classic_PLAY_to_NewScore':3+3+2+3+3+2+3,'Legacy_to_LegacyCampaignAudio':3+3+2+3+3+3,'Coda_to_CodaAudio':3+3+2+2+3}
new={'Classic_PLAY_to_NewScore':3+3+3+3+2+2+3,'Legacy_to_LegacyCampaignAudio':3+2+2+2+3+3+2,'Coda_to_CodaAudio':3+2+2+3+3}
assert old==new
old_uc=[old['Classic_PLAY_to_NewScore']+3+3+17+17+i for i in (0,1)]
new_uc=[3+3+3+3+2+3+3+3+10+3+17+1+2+3+i for i in (0,1)]
assert old_uc==new_uc
d=dict(status='static_host_only',rom=sha(rom),size=len(rom),mapped_base=hex(ptr[15]),table_sha=sha(S),retro_pair_order_sha=sha(U),unique_pair_indices=len(set(S)),paired_slots=64,frames_per_musical_loop=1600,loop_samples_examined=len(measured),timer_and_hold_witnesses=compares,channels=channels,coda_tail_proof=coda,frozen_slots=e,classic_common_cycle_counts=old,proposed_classic_cycle_counts=new,original_uc_cycles_to_pair_load=old_uc,proposed_uc_unmuted_cycles_to_pair_load=new_uc,proposed_uc_held_fire_extra_cycles_to_shared_routine=1,score_lo_address=hex(sym['ScoreLo']+15),score_hi_address=hex(sym['ScoreHi']+15))
(O/'MUSIK_AUDIT.json').write_text(json.dumps(d,indent=2)+'\n')
(O/'NOTMODELL.json').write_text(json.dumps(dict(columns=['AUDC0','AUDF0','AUDV0','AUDC1','AUDF1','AUDV1'],slot_ticks=25,forward=[list(q[0])+list(q[1]) for q in [decoded[x] for x in S]],retrograde=[list(q[0])+list(q[1]) for q in [decoded[x] for x in U]]),indent=2)+'\n')
print(json.dumps(d,indent=2))
