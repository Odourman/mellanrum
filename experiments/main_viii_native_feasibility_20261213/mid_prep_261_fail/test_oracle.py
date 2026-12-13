from pathlib import Path
import json,hashlib,time,collections,re
R=Path(__file__).resolve().parent;rom=(R/'r3.bin').read_bytes();bank=rom[4096:8192]
# Inherited actual opcode executor, not TIA. Read exact local source from protected input.
s=(R.parent/'control/final_test/logic_fixed.py').read_text();s=s[s.index('s=(R/'):s.index('\nM=json.loads')];s=s.replace("(R/'native_logic_test.py')","(R.parent/'control/final_test/native_logic_test.py')");exec(s)
M=json.loads((R/'locked_maps.json').read_text());O=json.loads((R.parent/'oracle/results/oracle_states.json').read_text()); C=json.loads((R.parent/'oracle/inputs/FINAL_CAMPAIGN_DESIGN.json').read_text());S={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(R/'r3.sym').read_text(),re.M)};keys=[0x70,0xd0,0xb0,0xe0];idx={m['id']:i for i,m in enumerate(M)}
worst=(0,None);stack=255;t=time.time();counts=collections.Counter(); bymap={}
def setup(m,s,terminal=False):
 c=CPU();r=c.r;i=idx[m['id']];r[:3]=bytes(s);r[3]=m['stone'];r[4]=r[5]=i;r[7]=int(terminal);r[0x26]=6 if terminal else 0;r[11]=240;r[19]=i*6;r[23:26]=bytes(s);r[0x31]=1;return c
witness=None
def tick(c,dir=None,fire=False,reset=False):
 global worst,stack
 c.io[0x280]=240 if dir is None else keys[dir];c.io[0xc]=0 if fire else 128;c.io[0x282]=254 if reset else 255
 cy=c.run();stack=min(stack,c.minsp)
 if cy>worst[0]:worst=(cy,witness)
 return c.r
for m in M:
 mid=m['id'];n=0
 for row in O[mid]:
  s=row['state']
  for a,e in enumerate(row['edges']):
   witness=[mid,s,a,'launch'];c=setup(m,s,row['terminal']);r=tick(c,a);k=e['kind'];n+=1;counts[k]+=1
   if k=='terminal':assert list(r[:3])==s and not r[8];continue
   if k=='blocked':assert list(r[:3])==s and not r[8];continue
   if k=='safe':
    z=e['to'];assert r[0]==z[0] and r[1:3]==bytes(s[1:]) and r[8]==1,(witness,list(r[:3]),z)
    witness=[mid,s,a,'settle'];f=0
    while r[8]:tick(c,a);f+=1;assert f<65
    assert list(r[:3])==z and list(r[23:26])==z and bool(r[7])==e['win'] and f==e['safe_settle_frames'],(witness,list(r[:3]),z,f,e['safe_settle_frames'])
    assert bool(r[0x30])==e['deflection'],(witness,r[0x30],e['deflection']);counts['deflection_match']+=1
   else:
    f=e['contact_frame'];assert r[0x2c]==f and r[8]==1 and r[1:3]==bytes(s[1:]),(witness,r[0x2c],f)
    witness=[mid,s,a,'death'];
    for _ in range(f-1):tick(c);assert r[0x2b]==0 and r[1:3]==bytes(s[1:])
    tick(c,fire=True);assert r[0x2b]==36 and not r[7] and r[1:3]==bytes(s[1:]),(witness,list(r[:3]),r[0x2b])
    for i in range(35):tick(c,fire=True);assert r[0x2b]==35-i
    tick(c,fire=True);assert r[0x2b]==0 and list(r[:3])==[m['owl'],m['hunter'],m['heading']] and not r[0x31]
    counts['fatal_priority_reload']+=1
    c=setup(m,s);tick(c,a);tick(c,fire=True);assert list(c.r[:3])==[m['owl'],m['hunter'],m['heading']] and not c.r[0x2b];counts['precontact_fire']+=1
    c=setup(m,s);tick(c,a)
    for _ in range(f-1):tick(c)
    tick(c,fire=True,reset=True);assert c.r[0x26]==1 and not c.r[0x2b] and not c.r[0x2e];counts['reset_contact']+=1
 bymap[mid]=n;print(mid,n,dict(counts),flush=True)
assert sum(bymap.values())==47144
out={'sha256':hashlib.sha256(rom).hexdigest(),'counts':dict(counts),'by_map':bymap,'worst_logic_cycles':worst,'min_sp':stack,'seconds':time.time()-t};(R/'oracle_opcode_results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out),flush=True)
