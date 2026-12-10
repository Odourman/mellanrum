from gopher_harness import *
d={0x80:31,0x81:32,0x82:1,0x83:30,0x84:2,0x85:2,0x87:0,0x88:0,0x89:0,0x8b:0xf0,0x93:12,0x97:31,0x98:32,0x99:1,0xa6:0,0xac:24};cmds=['STEP FRAME']*4+poke(d)+['STEP FRAME']*2+['STICK LEFT LEFT',f'BREAK PC ${S["WaitTimer"]:04x} & BANK 3','RUN','TV','CPU','RIOT TIMER','RAM','RUN','TV','CPU','TV FRAME','RIOT TIMER','RAM'];s=go(cmds,'worst_g1');print(s)
