from gopher_harness import *
# Actual worst observed launch and worst editor/room entry separately; no global WCET claim.
cases=[('launch',1,[7,13,2], 'LEFT'),('room13',12,[12,23,3], 'RIGHT'),('room06',5,[15,7,1], 'DOWN')]
for name,i,s,dir in cases:
 m=M[i];d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0}
 c=['STEP FRAME']*4+poke(d)+['STEP FRAME']*2+[f'STICK LEFT {dir}',f'BREAK PC ${S["WaitTimer"]:04x} & BANK 3','RUN','TV','CPU','RIOT TIMER','RAM','RUN','TV','CPU','RIOT TIMER','RAM'];s=go(c,'worst_'+name);print(name,s[-2500:],flush=True)
# Sample VBLANK timer margins across 15*4 start states and 153*4 overlaps in a fresh run.
W=json.loads((R.parent/'oracle/results/witnesses.json').read_text());result=[]
for i,m in enumerate(M):
 mid=m['id'];cases=[('initial',[m['owl'],m['hunter'],m['heading']])]+[('overlap',e['state']) for e in W['overlap'] if e['room']==mid];cmd=['STEP FRAME']*4
 for name,s in cases:
  for ph in range(4):
   d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0x8e:ph*8+2,0xab:0,0xad:0,0xae:0};cmd+=poke(d)+[f'BREAK PC ${S["BlankWait"]:04x} & BANK 3','RUN','RIOT TIMER','CPU','CLEAR BREAKPOINTS','STEP FRAME']
 s=go(cmd,'vblank_'+mid);timers=[(int(a,16),int(b,16),c=='true') for a,b,c in re.findall(r'INTIM=0x([\da-f]+) remn=0x([\da-f]+) intv=TIM64T TIMINT=(true|false)',s)];print(mid,len(timers),min(timers,default=None),sum(z[2] for z in timers),flush=True);result.extend({'room':mid,'timer':t} for t in timers);(R/'native_vblank_margins.json').write_text(json.dumps(result,indent=2))
