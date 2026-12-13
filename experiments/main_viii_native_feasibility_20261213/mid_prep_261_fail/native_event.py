from gopher_harness import *
W=json.loads((R.parent/'oracle/results/witnesses.json').read_text());D=json.loads((R.parent/'oracle/inputs/FINAL_CAMPAIGN_DESIGN.json').read_text());out=[]
for e in W['events']:
 i=next(i for i,m in enumerate(M) if m['id']==e['room']);m=M[i];s=e['pose'];H=D['rooms'][i]['intrusion']['frames'];flag=3 if D['rooms'][i]['intrusion']['blocking'] else 1
 d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0xab:0,0xac:0,0xad:H+1,0xae:flag,0x8a:0,0xa5:0,**{x:0xa5 for x in range(0xf6,0xfc)}}
 cmd=['STEP FRAME']*4+poke(d)+['TRACE STRICT $%02x'%x for x in (0,0x15,0x16,0x17,0x18,0x19,0x1a)]+['ONTRACE TV',f'BREAK FR {H+5}','RUN','TV FRAME','RAM'];z=go(cmd,'event_'+m['id']);ev=[(int(f),int(y),int(x),int(v,16),r) for f,y,x,v,r in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z)];sync=[y+1 for f,y,x,v,r in ev if r=='VSYNC' and v==0];rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);ram=bytes.fromhex(' '.join(rr));g=collections.defaultdict(dict)
 for f,y,x,v,r in ev:
  if r.startswith('AUD'):g[f][r]=v
 rec={'room':m['id'],'frames':H,'raster_samples':len(sync),'raster_counts':dict(collections.Counter(sync)),'guard':ram[0x76:0x7c]==bytes([0xa5]*6),'end_pose':list(ram[:3]),'end_timer':ram[0x2d],'end_flags':ram[0x2e],'audio_writes':sum(len(v) for v in g.values()),'ch1_nonzero_frames':sum(v.get('AUDV1',0)>0 for v in g.values())};out.append(rec);print(json.dumps(rec),flush=True)
(R/'native_event_results.json').write_text(json.dumps(out,indent=2))
