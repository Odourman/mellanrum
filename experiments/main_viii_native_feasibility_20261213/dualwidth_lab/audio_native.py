from gopher_harness import *
mode=__import__('sys').argv[1];cmd=['STEP FRAME']*4
if mode=='coda':
 i=14;m=M[i];d={0xa6:2,0x85:i,0x84:i,0x80:m['stone'],0x81:m['hunter'],0x82:m['heading'],0x83:m['stone'],0x97:m['stone'],0x98:m['hunter'],0x99:m['heading'],0x93:i*6,0x87:1,0xb4:0xb1,0xb5:4,0xab:0,0xac:0,0xad:0,0xae:0,0x88:0,0x89:0};cmd+=poke(d);frames=1201
else:frames=3201
cmd+=['TRACE STRICT $%02x'%x for x in (0,15,0x15,0x16,0x17,0x18,0x19,0x1a)] if False else ['TRACE STRICT $%02x'%x for x in (0,0x15,0x16,0x17,0x18,0x19,0x1a)]
cmd+=['ONTRACE TV',f'BREAK FR {frames+4}','RUN','TV FRAME','RAM']
s=go(cmd,'audio_native_'+mode);events=[(int(f),int(y),int(x),int(v,16),r) for f,y,x,v,r in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',s)];print(mode,len(events),collections.Counter(x[-1] for x in events),s[-1200:],flush=True);(R/('audio_native_'+mode+'.json')).write_text(json.dumps(events,separators=(',',':')))
