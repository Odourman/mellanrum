from gopher_harness import *
W=json.loads((R.parent/'oracle/results/witnesses.json').read_text());result=[]
for i,m in enumerate(M):
 mid=m['id'];cases=[('initial',[m['owl'],m['hunter'],m['heading']])]+[('overlap',e['state']) for e in W['overlap'] if e['room']==mid];cmd=['STEP FRAME']*4
 for name,s in cases:
  for ph in range(4):
   d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0x8e:ph*8+2,0xab:0,0xad:0,0xae:0};cmd+=poke(d)+['STEP FRAME']*2+['TV FRAME','CPU','RIOT TIMER']
 s=go(cmd,'matrix_'+mid);raster=list(map(int,re.findall(r'total: (\d+)',s)));assert len(raster)==len(cases)*4,(mid,len(raster),len(cases));r=[]
 for (name,pose),ph,k in zip([c for c in cases for _ in range(4)],list(range(4))*len(cases),raster):r.append({'room':mid,'kind':name,'state':pose,'phase':ph,'lines':k});
 result+=r;print(mid,len(r),collections.Counter(x['lines'] for x in r),flush=True);(R/'native_matrix_results.json').write_text(json.dumps(result,indent=2))
