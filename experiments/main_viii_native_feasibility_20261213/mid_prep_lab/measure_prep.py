from gopher_harness import *
import sys
W=json.loads((R.parent/'oracle/results/witnesses.json').read_text());result=[]
# Use a single trace run per map for both wait sites, endpoint reads at distinct PC addresses.
for i in map(int,sys.argv[1:]):
 m=M[i];mid=m['id'];cases=[('initial',[m['owl'],m['hunter'],m['heading']])]+[('overlap',e['state']) for e in W['overlap'] if e['room']==mid];cmd=['STEP FRAME']*4
 for name,s in cases:
  for ph in range(4):
   d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0x8e:ph*8+2,0xab:0,0xad:0,0xae:0,**{x:0xa5 for x in range(0xf6,0xfc)}}
   cmd+=poke(d)
   for label in ('BlankWait','TopPrepWait'):
    cmd += [f'BREAK PC ${S[label]:04x} & BANK 3','RUN','RIOT TIMER','CPU','CLEAR BREAKS']
   cmd+=['STEP FRAME','TV FRAME','RAM']
 s=go(cmd,'prep_margin_'+mid);timers=[(int(a,16),int(b,16),c=='true') for a,b,c in re.findall(r'INTIM=0x([\da-f]+) remn=0x([\da-f]+) intv=TIM64T TIMINT=(true|false)',s)];raster=list(map(int,re.findall(r'total: (\d+)',s)));rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',s,re.M);assert len(raster)==len(cases)*4 and len(timers)==len(raster)*2 and len(rr)==len(raster)*8,(mid,len(raster),len(timers),len(rr));
 for j,((kind,pose),ph) in enumerate(zip([c for c in cases for _ in range(4)],list(range(4))*len(cases))):
  b=bytes.fromhex(' '.join(rr[j*8:j*8+8])); result.append({'room':mid,'kind':kind,'pose':pose,'phase':ph,'vblank':timers[j*2],'top_prep':timers[j*2+1],'raster':raster[j],'guard':b[0x76:0x7c]==bytes([0xa5]*6)})
 print(mid,len(raster),collections.Counter(raster),'timint',sum(x[2] for x in timers),'min',min(timers),flush=True);(R/f'prep_margin_results_{sys.argv[1]}.json').write_text(json.dumps(result,indent=2))
