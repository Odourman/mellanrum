from pathlib import Path
R=Path(__file__).resolve().parent
exec((R/'test_oracle.py').read_text().split('for m in M:\n mid=')[0])
W=json.loads((R.parent/'oracle/results/witnesses.json').read_text());codes=json.loads((R.parent/'control/design/password_table.json').read_text())['codes'];code={tuple(x['packed_bcd']):x['room']-1 for x in codes};valid=0
for v in range(65536):
 c=CPU();c.r[0x33]=v>>8;c.r[0x36]=v&255;c.push(0xfe);c.push(0xff);c.run(S['LookupCode'],0xff00);assert c.x==code.get((v>>8,v&255),255);valid+=c.x!=255
print('lookup',valid,flush=True)
def neutral(c):return tick(c)
def tap(c,a=None):neutral(c);tick(c,a,fire=a is None);neutral(c)
def enter(c,s):
 tap(c);assert c.r[0x26]==3;tap(c,1);tap(c);assert c.r[0x26]==4
 for i,d in enumerate(map(int,s)):
  for _ in range(min(d,10-d)):tap(c,3 if d<=5 else 1)
  if i<3:tap(c,0)
 assert list(c.r[0x2b:0x2f])==list(map(int,s));tap(c)
def move(c,mid,a):
 s=list(c.r[:3]);e=next(z for z in O[mid] if z['state']==s)['edges'][a];assert e['kind']=='safe';neutral(c);tick(c,a);n=0
 while c.r[8]:neutral(c);n+=1;assert n<80
 assert list(c.r[:3])==e['to'];return e
wins=shows=idle=0
for dest in range(15):
 c=CPU();c.r[0x26]=1;neutral(c)
 if dest:enter(c,codes[dest-1]['code'])
 else:tap(c);tap(c)
 assert c.r[0x26]==0 and c.r[5]==dest
 for i in range(dest,15):
  mid=M[i]['id'];route=W['initial'][i]['optimal'];assert list(c.r[:3])==W['initial'][i]['state']
  for a in route:
   while c.r[0x2e]&2:neutral(c)
   move(c,mid,'ESWN'.index(a))
  assert c.r[7]==1 and c.r[0x26]==(2 if i==14 else 5),(mid,list(c.r[:])[:55]);wins+=1
  if i<14:
   while c.r[0x26]==5:neutral(c)
   assert c.r[0x26]==6;shows+=1;tap(c)
 assert c.r[0x26]==2 and c.r[0x34]+256*c.r[0x35]==1200
 for j in range(1199):tick(c,j%4,fire=True);assert c.r[0x26]==2 and c.r[0x34]+256*c.r[0x35]==1199-j
 tick(c,fire=True);assert c.r[0x26]==1
 print('suffix',dest+1,'PASS',flush=True)
events=[]
for w in W['events']:
 i=idx[w['room']];m=M[i];c=setup(m,[m['owl'],m['hunter'],m['heading']]);mid=m['id'];d=C['rooms'][i]['intrusion']
 for a in w['prefix']:move(c,mid,'ESWN'.index(a))
 assert list(c.r[:3])==w['pose'];assert c.r[0x2e]&1;assert c.r[0x2d]==d['frames'];assert bool(c.r[0x2e]&2)==d['blocking']
 for _ in range(d['frames']-1):neutral(c)
 assert c.r[0x2d]==1;neutral(c);assert c.r[0x2d]==0 and c.r[0x2e]==1
 if d['blocking']:assert not c.r[0x31]
 neutral(c);assert c.r[0x31];tap(c);assert c.r[0x2e]==1 and c.r[0x2d]==0 and list(c.r[:3])==[m['owl'],m['hunter'],m['heading']]
 events.append({'map':mid,'prefix':w['prefix'],'duration':d['frames'],'blocking':d['blocking'],'latch_preserved':True});print('event',mid,flush=True)
# Actual opcode tail convention: from each natural trigger witness, all four directions at every hint age.
tails=json.loads((R.parent/'oracle/results/tail_results.json').read_text())['tails'];tailtests=0;tailstarts=0;fatalclears=0;resetclears=0
for z in tails:
 i=idx[z['room']];m=M[i];mid=m['id'];H=z['hint'];T=z['tail']
 for wit in z['witnesses']:
  for age in range(H+1):
   for a in range(4):
    c=setup(m,wit['state']);c.r[0x2e]=1;c.r[0x2d]=H-age if age<H else 0;e=next(x for x in O[mid] if x['state']==wit['state'])['edges'][a]
    tick(c,a);want=age<H-1 and e['kind'] not in ['terminal','blocked'];assert bool(c.r[0x2e]&4)==want,(mid,age,a,e['kind'],c.r[0x2e]);tailtests+=1
    if want:
     assert c.r[0x2d]==T;tailstarts+=1
     if e['kind'] in ['passage','landing']:
      for j in range(e['contact_frame']):neutral(c)
      assert c.r[0x2b]==36 and c.r[0x2d]==0 and not c.r[0x2e]&4;fatalclears+=1
     else:
      for j in range(T):neutral(c)
      assert c.r[0x2d]==0 and not c.r[0x2e]&4
   c=setup(m,wit['state']);c.r[0x2e]=1;c.r[0x2d]=max(0,H-age);tick(c,fire=True,reset=True);assert c.r[0x26]==1 and not c.r[0x2d];resetclears+=1
print('tail',tailtests,tailstarts,fatalclears,resetclears,flush=True)
# Idle settled starting poses, 1200 actual bank1 ticks/map. Not full long native stress.
for m in M:
 c=setup(m,[m['owl'],m['hunter'],m['heading']]);s=bytes(c.r[:3]);
 for j in range(1200):neutral(c);assert bytes(c.r[:3])==s and not c.r[7] and not c.r[8]
 idle+=1200
out={'sha256':hashlib.sha256(rom).hexdigest(),'lookup_values':65536,'valid_codes':valid,'suffixes':15,'wins':wins,'code_screens':shows,'coda_countdowns':15,'events':events,'tail_age_direction_tests':tailtests,'tail_starts':tailstarts,'fatal_tail_clear_tests':fatalclears,'hint_reset_tests':resetclears,'idle_opcode_frames':idle,'worst_logic_cycles':worst,'min_sp':stack};(R/'mode_opcode_results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out),flush=True)
