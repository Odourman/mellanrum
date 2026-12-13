from gopher_harness import *
import sys
out=[]
for i in map(int,sys.argv[1:]):
 m=M[i];s=[m['owl'],m['hunter'],m['heading']];d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0xab:0,0xad:0,0xae:0,**{x:0xa5 for x in range(0xf6,0xfc)}};cmd=['STEP FRAME']*4+poke(d)+['STEP FRAME']*2+['RAM','BREAK FR 1806','RUN','TV FRAME','CPU','RIOT TIMER','RAM'];z=go(cmd,'idle_'+m['id']);rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);assert len(rr)==16;before=bytes.fromhex(' '.join(rr[:8]));after=bytes.fromhex(' '.join(rr[8:]));assert before[:8]==after[:8] and after[0x26]==0 and after[0x76:0x7c]==bytes([0xa5]*6) and re.findall(r'total: (\d+)',z)[-1]=='262';rec={'room':m['id'],'frames':1800,'raster_endpoint':262,'guard_six_bytes':True,'state':list(after[:3])};out.append(rec);print(json.dumps(rec),flush=True);(R/f'idle_results_{sys.argv[1]}.json').write_text(json.dumps(out,indent=2))
