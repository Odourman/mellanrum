"""Independent narrow NMOS 6502 instruction execution for the actual bank-1 ROM.
Not a TIA emulator. Only opcodes reached by the logic code are supported.
"""
import json,pathlib,collections,hashlib,time
R=pathlib.Path(__file__).parent; rom=(R/'shadows.bin').read_bytes();bank=rom[4096:8192]; cases=json.loads((R/'cases.json').read_text());maps=json.loads((R/'model-results.json').read_text());ids=[m['id'] for m in maps]
class CPU:
 def __init__(self):self.r=bytearray(128);self.sp=255;self.minsp=255;self.a=self.x=self.y=0;self.c=self.z=self.n=0;self.pc=0xf000;self.cy=0;self.io={0x280:0xf0,0x282:0xff,0xc:0x80}
 def rd(self,p):
  if p>=0xf000:return bank[p-0xf000]
  if 0x80<=p<=0xff or 0x180<=p<=0x1ff:return self.r[p&127]
  if p in self.io:return self.io[p]
  raise AssertionError(('read',hex(p)))
 def wr(self,p,v):
  assert 0x80<=p<=0xff or 0x180<=p<=0x1ff,('write',hex(p));self.r[p&127]=v&255
 def f(self):v=self.rd(self.pc);self.pc+=1;return v
 def word(self):a=self.f();return a|self.f()<<8
 def nz(self,v):v&=255;self.z=int(v==0);self.n=v>>7;return v
 def cmp(self,a,b):self.c=int(a>=b);self.nz(a-b)
 def push(self,v):self.wr(0x100+self.sp,v);self.sp-=1;self.minsp=min(self.minsp,self.sp)
 def pop(self):self.sp+=1;return self.rd(0x100+self.sp)
 def run(self):
  self.pc=0xf000;self.cy=0;self.minsp=self.sp
  for i in range(5000):
   if self.pc==0xffc0:assert self.sp==255;return self.cy
   op=self.f()
   if op in (0xa9,0xa5,0xad,0xbd,0xb5,0xa2,0xa6,0xae,0x29,0x25,0x09,0x05,0xc9,0xc5,0xdd,0xe0,0xe4,0x69,0x65,0x7d,0x3d,0x2d):
    imm=op in (0xa9,0xa2,0x29,0x09,0xc9,0xe0,0x69);zp=op in (0xa5,0xa6,0x25,0x05,0xc5,0xe4,0x65);idx=op in (0xbd,0xdd,0x7d,0x3d);p=self.f() if imm or zp or op==0xb5 else self.word();addr=p
    if idx:addr=(p+self.x)&65535
    if op==0xb5:addr=(p+self.x)&255
    v=p if imm else self.rd(addr);self.cy+=2 if imm else 3 if zp else 4+int(idx and (p^addr)&0xff00!=0)
    if op in (0xa9,0xa5,0xad,0xbd,0xb5):self.a=self.nz(v)
    elif op in (0xa2,0xa6,0xae):self.x=self.nz(v)
    elif op in (0x29,0x25,0x3d,0x2d):self.a=self.nz(self.a&v)
    elif op in (0x09,0x05):self.a=self.nz(self.a|v)
    elif op in (0xc9,0xc5,0xdd):self.cmp(self.a,v)
    elif op in (0xe0,0xe4):self.cmp(self.x,v)
    else:
     v=self.a+v+self.c;self.c=int(v>255);self.a=self.nz(v)
   elif op in (0x85,0x86,0x8d):p=self.f() if op!=0x8d else self.word();self.wr(p,self.x if op==0x86 else self.a);self.cy+=3 if op!=0x8d else 4
   elif op in (0xe6,0xc6):p=self.f();self.wr(p,self.nz(self.rd(p)+(1 if op==0xe6 else -1)));self.cy+=5
   elif op in (0xd0,0xf0,0x10,0x30,0x90,0xb0):
    d=self.f();cond={0xd0:not self.z,0xf0:self.z,0x10:not self.n,0x30:self.n,0x90:not self.c,0xb0:self.c}[op];self.cy+=2
    if cond:
     p=self.pc;self.pc+=(d if d<128 else d-256);self.cy+=1+int((p^self.pc)&0xff00!=0)
   elif op==0x4c:self.pc=self.word();self.cy+=3
   elif op==0x20:p=self.word();ret=self.pc-1;self.push(ret>>8);self.push(ret&255);self.pc=p;self.cy+=6
   elif op==0x60:lo=self.pop();hi=self.pop();self.pc=(lo|hi<<8)+1;self.cy+=6
   elif op==0xaa:self.x=self.nz(self.a);self.cy+=2
   elif op==0xca:self.x=self.nz(self.x-1);self.cy+=2
   elif op==0xe8:self.x=self.nz(self.x+1);self.cy+=2
   elif op==0x18:self.c=0;self.cy+=2
   elif op==0x38:self.c=1;self.cy+=2
   elif op==0x4a:self.c=self.a&1;self.a=self.nz(self.a>>1);self.cy+=2
   else:raise AssertionError(('opcode',hex(op),hex(self.pc-1)))
  raise RuntimeError('runaway')
import re
original=json.loads(re.search(r'const MAPS=(\[.*?\]);',(R/'original/SPELA.html').read_text()).group(1));meta={m['id']:m for m in original}
def setup(mid,s):
 m=meta[mid];c=CPU();r=c.r;r[0:3]=bytes(s);r[3]=m['stone'];r[4]=ids.index(mid);r[5]=min(ids.index(mid),3) if mid.startswith(('T','A')) else 4;r[6]=(1 if mid=='A1' else 2 if mid=='B1' else 0);r[7]=int(s[0]==m['stone']);r[11]=0xf0;r[19]=6*ids.index(mid);r[23:26]=bytes(s);return c
worst=(0,None);stack=255;settles=collections.Counter();actions=collections.Counter();maxframes=0;hold_max=0;errors=[];t0=time.time();restart_count=0
for mid,s,a,z in cases:
 c=setup(mid,s);c.io[0x280]=[0x70,0xd0,0xb0,0xe0][a];cy=c.run();stack=min(stack,c.minsp);actions[mid]+=1
 if cy>worst[0]:worst=(cy,[mid,s,a,z])
 assert list(c.r[:3])==z,(mid,s,a,z,list(c.r[:3]));assert list(c.r[23:26])==s;assert bool(c.r[8])==(s!=z)
 # Keep direction held for entire animation and afterwards: must not cause another transition.
 f=0;observed_shade=False
 while c.r[8]:
  f+=1;assert f<60;cy2=c.run();stack=min(stack,c.minsp);assert list(c.r[:3])==z
  if c.r[24]!=s[1] or c.r[25]!=s[2]:assert c.r[23]==z[0];observed_shade=True
  if cy2>worst[0]:worst=(cy2,[mid,s,a,z,'animation'])
 maxframes=max(maxframes,f);assert list(c.r[23:26])==z;assert bool(c.r[7])==(z[0]==meta[mid]['stone'])
 for i in range(2):c.run();assert list(c.r[:3])==z and not c.r[8]
 settles[mid]+=1
 # verify FIRE from every non-terminal settled state returns exact map start; winner progression separate below
 if not c.r[7]:
  c.io[0xc]=0;c.run();assert list(c.r[:3])==[meta[mid]['owl'],meta[mid]['hunter'],meta[mid]['heading']];assert c.r[4]==ids.index(mid);restart_count+=1
out=dict(rom_sha256=hashlib.sha256(rom).hexdigest(),cases=len(cases),by_map=dict(actions),settled=dict(settles),restart_checks=restart_count,max_logic_cycles=worst[0],worst_case=worst[1],min_sp=stack,max_settling_frames=maxframes,elapsed_sec=time.time()-t0,scope='actual bank1 NMOS subset instruction diagnostic; not TIA, timers, or independent verification')
print(json.dumps(out,indent=2));(R/'native-logic-results.json').write_text(json.dumps(out,indent=2))
