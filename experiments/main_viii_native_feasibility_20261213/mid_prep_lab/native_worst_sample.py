from gopher_harness import *
# Actual worst observed launch and worst editor/room entry separately; no global WCET claim.
cases=[('launch',1,[7,13,2], 'LEFT'),('room13',12,[12,23,3], 'RIGHT'),('room06',5,[15,7,1], 'DOWN')]
for name,i,s,dir in cases:
 m=M[i];d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0}
 c=['STEP FRAME']*4+poke(d)+['STEP FRAME']*2+[f'STICK LEFT {dir}',f'BREAK PC ${S["WaitTimer"]:04x} & BANK 3','RUN','TV','CPU','RIOT TIMER','RAM','RUN','TV','CPU','RIOT TIMER','RAM'];s=go(c,'worst_'+name);print(name,s[-2500:],flush=True)
