from pathlib import Path
import json,hashlib,time,collections
R=Path(__file__).resolve().parent
rom=(R/'r3.bin').read_bytes();bank=rom[4096:8192]
# Inherited opcode-level interpreter, adapted for added SEC/SBC. No TIA/RIOT emulation.
s=(R/'native_logic_test.py').read_text();s=s[s.index('class CPU:'):s.index('\nimport re')];s=s.replace('0x3d,0x2d):','0x3d,0x2d,0xfd):').replace('0x7d,0x3d);','0x7d,0x3d,0xfd);').replace('0x3d,0x2d,0xfd):','0x3d,0x2d,0xfd,0xe9):').replace('0xe0,0x69);','0xe0,0x69,0xe9);').replace('    else:\n     v=self.a+v+self.c;', '    elif op in (0xfd,0xe9):\n     v=self.a-v-(1-self.c);self.c=int(v>=0);self.a=self.nz(v)\n    else:\n     v=self.a+v+self.c;');s=s.replace('elif op in (0x29,0x25,0x3d,0x2d,0xfd,0xe9):','elif op in (0x29,0x25,0x3d,0x2d):');exec(s)
M=json.loads((R/'locked_maps.json').read_text()); O=json.loads((R/'oracle_data.json').read_text()); idx={m['id']:i for i,m in enumerate(M)}
keys=[0x70,0xd0,0xb0,0xe0];bits=[6,7,9,10,11,12,14,15];
def schedule(code):return [str(i).zfill(2)+('B' if i in bits and code&(1<<bits.index(i)) else '') for i in range(1,16)]
def setup(m,s):
 c=CPU();r=c.r;i=idx[m['id']];r[:3]=bytes(s);r[3]=m['stone'];r[4]=i;r[5]=int(m['id'][:2])-1;r[6]=255 if m['id'].endswith('B') else 0;r[7]=int(s[0]==m['stone']);r[11]=0xf0;r[19]=i*6;r[23:26]=bytes(s);r[0x2c]=m['L']+20;return c
worst=(0,None);stack=255;t=time.time();counts={};total_edges=0
for m in M:
 mid=m['id'];o=O[mid];n=0
 for k,s in enumerate(o['states']):
  for a,j in enumerate(o['edges'][k]):
   z=o['states'][j];c=setup(m,s);c.io[0x280]=keys[a];cy=c.run();stack=min(stack,c.minsp)
   if cy>worst[0]:worst=(cy,[mid,s,a,z]);
   assert list(c.r[:3])==z,(mid,s,a,z,list(c.r[:3]));assert bool(c.r[8])==(s!=z);assert c.r[0x2b]==int(s!=z)
   n+=1
 counts[mid]=n;total_edges+=n;print(mid,n,'PASS',flush=True)
assert total_edges==86104
print('edges',total_edges,'max cycles',worst,'SP',stack,flush=True)
def fire(c):
 c.io[0xc]=0;c.run();c.io[0xc]=128;c.io[0x280]=240;c.run()
def move(c,a):
 c.io[0x280]=keys[a];c.run();c.io[0x280]=240;c.run();f=0
 while c.r[8]:
  c.run();f+=1;assert f<65
 return f
# Execute each exact code via native title input and native engine. All moves through opcodes.
for code in range(256):
 c=CPU();c.r[0x26]=1;c.r[0x2f]=0;c.r[0x32]=code;c.r[0x33]=1;c.r[11]=240;fire(c)
 for slot,mid in enumerate(schedule(code)):
  m=M[idx[mid]];assert c.r[4]==idx[mid];assert list(c.r[:3])==[m['owl'],m['hunter'],m['heading']]
  for a in O[mid]['optimal']:move(c,'ESWN'.index(a))
  assert c.r[7]==1,(code,mid,list(c.r[:9]));assert c.r[0x2b]==m['L'];assert int.from_bytes(c.r[0x2d:0x2f],'little')==(slot+1)*1000
  fire(c)
 assert c.r[0x26]==2;assert int.from_bytes(c.r[0x2f:0x31],'little')==15000;assert c.r[0x31]==code
 for f in range(720):c.run()
 assert c.r[0x26]==3;fire(c);assert c.r[0x26]==1
 if code%32==31:print('codes',code+1,'PASS',flush=True)
# Score actual Award subroutine via trampoline: use the bank's real Award bytes and return sentinel.
# Directly execute all 5888 arithmetic inputs with saturated spent as specified by runtime.
sym={l.split()[0]:int(l.split()[1],16) for l in (R/'r3.sym').read_text().splitlines() if len(l.split())>=2 and all(x in '0123456789abcdefABCDEF' for x in l.split()[1])}
# CPU.run starts F000, so test Award by settling pending move on last phase.
for m in M:
 for n in range(256):
  c=setup(m,[m['stone'],m['hunter'],m['heading']]);c.r[7]=0;c.r[8]=2;c.r[9]=1;c.r[0x2b]=min(n,m['L']+20);c.run();expect=1000-25*min(20,max(0,n-m['L']));assert int.from_bytes(c.r[0x36:0x38],'little')==expect,(m['id'],n,expect,c.r[0x36:0x38]);assert c.r[7]==1
out={'rom_sha256':hashlib.sha256(rom).hexdigest(),'edges':total_edges,'maps':counts,'max_observed_logic_cycles':worst,'minimum_SP':stack,'codes':256,'room_wins':3840,'score_cases':5888,'elapsed_sec':time.time()-t,'scope':'actual bank1 NMOS subset opcode tests, not TIA or independent verification'}
(R/'native_results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out),flush=True)
