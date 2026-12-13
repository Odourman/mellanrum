from pathlib import Path
import sys
B=Path(sys.argv[1]).resolve();sys.path.insert(0,str(B));from gopher_harness import *
m=M[1];s=[47,22,1];d={0xa6:0,0x85:1,0x84:1,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0xab:0,0xac:0,0xad:0,0xae:1,0xaf:0,0xb0:0,0x8a:0,**{x:0xa5 for x in range(0xf6,0xfc)}}
# First case only, reset stick explicitly separate commands (no unrecognised multi-argument reset).
cmd=['STEP FRAME']*4+poke(d)+['STEP FRAME']*2+['STICK LEFT LEFT','STEP FRAME','STICK LEFT NOLEFT','RAM','TRACE STRICT $00','ONTRACE TV']; labels=['BlankWait']+(['TopPrepWait'] if 'TopPrepWait' in S else [])+['WaitTimer']
for j in range(8):
 for l in labels:cmd += [f'BREAK PC ${S[l]:04x} & BANK 3','RUN','RIOT TIMER','CPU','RAM','CLEAR BREAKS']
 cmd+=['STEP FRAME','TV FRAME']
z=go(cmd,'dynamic_timer_witness'); print(B.name);print('\n'.join(l for l in z.splitlines() if l.startswith(('INTIM','PC=','FR=','top:','break on','* '))))
